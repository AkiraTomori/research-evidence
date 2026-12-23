# TeaStore: Consolidated Repository Report

## 1. Overview

TeaStore (Descartes Research Group, University of Würzburg) is a micro-service reference application emulating a tea web store. It is intended for benchmarking, performance modelling, autoscaling and energy-efficiency research. Version `1.4.2`, Apache 2.0 licensed. The stack is Java 11, Maven multi-module, Tomcat 10 (Jakarta EE 9), Jersey/JAX-RS REST, JPA/EclipseLink on MariaDB, and Netflix Ribbon for client-side load balancing.

### Repository layout
| Directory | Contents |
|---|---|
| `pom.xml` (root) | Parent POM and module list. Checkstyle config `limbo_checkstyle.xml` (120 columns, Javadoc required). |
| `interfaces/tools.descartes.teastore.entities` | Shared DTOs and session model |
| `services/` | Six services: registry, persistence, auth, image, recommender, webui |
| `utilities/` | `registryclient`, `kieker.probes`, `kieker.rabbitmq`, `dockerbase`, `dockermemoryconfigurator`, `docker.all`, `database` |
| `examples/` | Docker Compose, Kubernetes, Helm, and load generators (LIMBO HTTP, JMeter, Locust) |
| `e2e-tests/` | Cypress specs (auth, categories, navigation, cart) |
| `tools/` | `build_docker.sh`, `test_webui.sh`, `test_kieker.sh` |
| `.github/workflows` | CI (`development.yml`, `prepareRelease.yml`, `codeql-analysis.yml`) |

## 2. Architecture

- **Services:** WebUI, Auth, Recommender, Persistence, Image, plus a Registry.
- **Discovery:** each service registers with the registry on startup, sends heartbeats every 2.5 s, and unregisters on shutdown. The registry treats an instance as alive if its last heartbeat was under 10 s ago, and it cleans up every 2.5 s.
- **Communication:** REST, with client-side load balancing (unicast and multicast) through the shared `registryclient` library. The WebUI itself has no front-end load balancer (`PROXY_NAME`/`PROXY_PORT` are supported).
- **Startup choreography:** every service has a `@WebListener` that initializes the OpenTracing tracer, waits for its dependencies (`runAfterServiceIsAvailable`, or `waitForPersistence()` polling `/generatedb/finished` with backoff), then registers. Startup order therefore does not matter.
- **Configuration:** JNDI env-entries in the Tomcat context, injected by the base image's `start.sh` from environment variables (twelve-factor style).
- **Layering:** entity DTOs are the REST wire format. Persistence entities extend them, and endpoints convert back via copy constructors.
- **Statelessness:** WebUI and Auth hold no server-side sessions. State travels in a signed `SessionBlob`.

## 3. Components

### 3.1 `registryclient` (shared library)
- `RegistryClient`: singleton that reads JNDI (`hostName`, `useHostIP`, `servicePort`, `registryURL`), registers, and runs the heartbeat and load-balancer refresh schedulers.
- `Service` enum: PERSISTENCE, RECOMMENDER, AUTH, WEBUI, IMAGE.
- `ServiceLoadBalancer`: one Ribbon `BaseLoadBalancer` per service, with a read/write lock, a retry handler, and `loadBalanceRESTOperation` and `multicastRESTOperation`. `EndpointClientCollection` holds a `RESTClient` per server and endpoint.
- Operation facades: `LoadBalancedCRUDOperations` (over `NonBalancedCRUDOperations`), `LoadBalancedImageOperations`, `LoadBalancedRecommenderOperations`, `LoadBalancedStoreOperations`.
- `RESTClient`: Grizzly connector, with optional trust-all HTTPS (`USE_HTTPS`).
- `AbstractCRUDEndpoint<T>`: template-method base for REST endpoints.
- Tracing: `TrackingFilter` (with `HttpWrapper`, `ResponseWrapper`, `CharResponseWrapper`) propagates the Kieker `KiekerTracingInfo` header (traceId, sessionId, eoi, ess) across services. `Tracing` provides OpenTracing/Jaeger with B3 propagation for Istio.

### 3.2 Entities module
- DTOs: `Category`, `Product`, `Order`, `OrderItem`, `User`, each with a copy constructor and ID-based `equals`/`hashCode`.
- `ImageSize` (validated, parsed from `"WxH"`) and `ImageSizePreset` (ICON, PORTRAIT, LOGO, MAIN_IMAGE, PREVIEW, RECOMMENDATION, FULL, ERROR, INDEX). The standard size is FULL, 300x300.
- `SessionBlob`: UID, SID, token, pending `Order`, `List<OrderItem>`, and a message.

### 3.3 Persistence service
- JPA/EclipseLink entities `Persistence{Category,Product,OrderItem,Order,User}` on MariaDB (`teadb`). Date converters handle `LocalDate` and `LocalDateTime`.
- Generic `AbstractPersistenceRepository<E,P>` with singleton repositories for create, update and custom queries.
- REST endpoints extending `AbstractCRUDEndpoint`: category, product (including `/count/{category}`), user (including `/name/{name}`), order, and order item.
- `DataGenerator`: deterministic (seed 5) generation of categories, products, users (BCrypt, password "password") and orders.
- `DatabaseGenerationEndpoint` (`/generatedb`): regenerates the DB under a global maintenance mode that returns 503.
- `CacheManager` broadcasts JPA L2 cache eviction to sibling instances.
- `EMFManager` builds the EntityManagerFactory from JNDI (`databaseHost`, `databasePort`, `inMemoryDB`).
- `InitialDataGenerationDaemon` waits for the DB and generates data if empty.
- Tests use in-memory HSQLDB.

### 3.4 Auth service
- `AuthUserActionsRest` (`/useractions`):
  - `login` checks the BCrypt password and sets UID and a random SID.
  - `logout` clears them.
  - `isloggedin` validates the blob.
  - `placeorder` validates the blob, persists the order and items via Persistence, then clears the cart.
- `AuthCartRest` (`/cart`): add, remove and update quantity, then re-sign the blob.
- `ReadyRest`: readiness probe.
- Security: `ISecurityProvider`, `IKeyProvider`, `ISessionIdGenerator`. `ShaSecurityProvider` signs with SHA-512 over `salt + URLEncoded(JSON(blob))`. `ConstantKeyProvider` supplies the salt. `RandomSessionIdGenerator` uses `java.util.Random`. `BCryptProvider` wraps jBCrypt.
- `AuthStartup` sets a REST read timeout of 1750 ms and pre-initializes the Persistence load balancer.

### 3.5 Recommender service
- `IRecommender` (`train`, `recommendProducts`) and `AbstractRecommender`, which builds the user×product matrix, filters out cart items and caps results at 10.
- Algorithms: `PopularityBasedRecommender` (also the fallback), `SlopeOneRecommender`, `PreprocessedSlopeOneRecommender`, `OrderBasedRecommender`, `DummyRecommender`.
- `RecommenderSelector`: strategy singleton that picks the algorithm via JNDI `recommenderAlgorithm` (default SlopeOne) and falls back to popularity on error.
- `TrainingSynchronizer`: waits for Persistence, fetches order data, and reconciles the max timestamp across instances so all train on identical data.
- `RetrainDaemon`: periodic retraining if `recommenderLoopTime` is set.
- REST: `/recommend`, a single-recommendation endpoint, and `/train` (with `/train/timestamp` and `/train/isready`).
- Tests check each algorithm against hard-coded expected matrices and rankings.

### 3.6 Image service
- `ImageProvider` (enum singleton): resolves an `ImageDBKey` plus an `ImageSize` to a base64 data URI. On a size miss it scales the standard image, registers and saves the result, and falls back to a "notFound" image on failure.
- `ImageDB` maps keys to {imageId → size}. `ImageScaler` does bicubic scaling.
- Cache framework (`AbstractCache<S,T,F>`): read/write lock, size budget (default 3 MiB), caching predicate, optional backing `IDataStorage`. Policies: FIFO, LIFO, Random, LRU, MRU, LFU (default). Rule: `CacheAll`.
- Storage: `IDataStorage`, `DriveStorage` (per-ID locks), `NoStorage` (null object), rules `StoreAll` and `StoreLargeImages`. The `CachingMode`, `StorageMode` and `StorageRule` enums parse config with defaults.
- `SetupController` (singleton): waits for Persistence, fetches categories and products, detects existing web UI and category images, generates product images in a thread pool, then configures the storage and cache for `ImageProvider`. It supports `reconfiguration()`.
- Image generation: `CreatorFactory` flattens the category→product map into runnables, `CreatorRunner` seeds `Random` with the product ID (deterministic images), and `ImageCreator` draws a random background and shapes with an optional category overlay. `ImageIDFactory` supplies unique IDs.
- `ImageProviderEndpoint` (`/image`): `getProductImages`, `getWebImages`, `regenerateImages`, `finished`, `state`, `setCacheSize`.
- Extensive Mockito unit tests cover caches, scaler, DB and rules.

### 3.7 Registry service
- `Registry` singleton: name→locations map, read/write lock, heartbeat map (`HeartbeatInfo`).
- `RegistryREST` (`/services/{name}/{location}`): PUT registers, DELETE unregisters, GET lists.
- `RegistryStartup` schedules the cleanup.

### 3.8 WebUI service
- A server-rendered JSP application (Bootstrap 3.3.7 and jQuery 3.2.1 vendored, not an SPA). It contains no business logic: servlets call the other services through `LoadBalanced*Operations` and forward to JSPs under `WEB-INF/pages`.
- `AbstractUIServlet` is the template base. It provides `doGet`/`doPost`, delegates to `handleGETRequest`/`handlePOSTRequest`, has the session-blob and cookie helpers and `redirect`, and centralizes error handling (408 for timeout, 404 for not found, 500 otherwise, forwarding to `error.jsp`).
- Servlets: Index, Category (pagination), Product, Cart, CartAction (add, remove, update, checkout, confirm), Login, LoginAction, Profile, Order, DataBase, DataBaseAction, Status, AboutUs, Error.
  - `DataBaseActionServlet` regenerates the DB, then regenerates images on every Image instance and multicasts `train` to all Recommenders.
  - `StatusServlet` reports registry instances and the readiness of the DB, Image and Recommender services.
- Session model: a `sessionBlob` cookie (Jackson JSON, URL-encoded) holds user ID and cart. Flash messages use `teastoreMessageCookie` and `teastoreErrorMessageCookie`, and are consumed once. Post/Redirect/Get is used for actions.
- JSPs use JSTL/EL with `session="false"`. Layout fragments (`head`, `header`, `footer`) are included, along with partials (`categorylist`, `recommender`, `product_item`). `ELHelperUtils` formats prices and dates.
- `WebuiStartup` pre-initializes load balancers for AUTH, IMAGE, PERSISTENCE and RECOMMENDER, then registers. `ReadyRest` is the readiness endpoint.
- `web.xml` maps Jersey to `/rest/*` and installs `TrackingFilter` on `/*`. The context path is `/tools.descartes.teastore.webui/`.

## 4. Observability and Instrumentation
- **Kieker** is woven via load-time AspectJ (`aop.xml`, with a large exclude list). It is a no-op unless `LOG_TO_FILE` or `RABBITMQ_HOST` is set. `LOG_PARAMETERS=true` also records parameters and return values (`AbstractOperationExecutionWithParameterAspect`).
- `kieker.rabbitmq` is a WAR bundled in a RabbitMQ+Tomcat image. `LogReaderDaemon` consumes the `kieker` AMQP queue, `MemoryLogStorage` buffers, `FileWriterDaemon` flushes every 5 s, and servlets expose `/logs/`.
- OpenTracing/Jaeger is registered at each service startup.

## 5. Build, Deployment and Testing
- **Docker base image** (`dockerbase`): `tomcat:10.0.7-jdk11`, with `start.sh` (rewrites `context.xml`, `server.xml` and Kieker config from env vars), `baseContext.xml`, `server.xml` (HTTP 8080, AJP 8009, optional HTTPS 8443), and self-signed certs. `dockermemoryconfigurator` sets `-Xmx` as a percentage of the cgroup limit. Each service Dockerfile is `FROM descartesresearch/teastore-base` plus its WAR. `docker.all` bundles all WARs in one image. The `database` image is MariaDB 10.4.12 (`max_connections=2048`).
- `tools/build_docker.sh` builds all images (`-p` push, `-r` registry prefix).
- **Deployments:**
  - Docker Compose: default, HTTPS, Kieker, RabbitMQ.
  - Kubernetes: Ribbon variants (pod IP as hostname, recommended) and ClusterIP variants, plus Kieker, RabbitMQ and all-in-one variants and legacy `_v16` copies. WebUI is on NodePort 30080 and RabbitMQ logs on 30081.
  - Helm: a `clientside_loadbalancer` toggle selects StatefulSets with a headless service, or a ClusterIP service.
- **Load generation:** LIMBO HTTP Load Generator (Lua browse/buy profiles, CSV intensity profiles), JMeter (GUI, nogui, rps), and Locust.
- **CI:** `development.yml` runs default, HTTPS, Kieker and Cypress tests and publishes branch-tagged images. `prepareRelease.yml` is milestone-triggered (version bump, merge, release, publish). CodeQL is enabled, and `.gitpod.yml` is provided.
- **Tests:** unit tests per service, Cypress e2e (custom `cy.login()`), and shell smoke tests.

## 6. Design Patterns
- **Singleton:** `RegistryClient`, `Registry`, repositories, `ImageProvider`, `SetupController`, `DataGenerator`, `CacheManager`, `RecommenderSelector`, `TrainingSynchronizer`.
- **Strategy:** recommenders, cache policies, storage rules, security and key providers.
- **Template Method:** `AbstractCRUDEndpoint`, `AbstractRecommender`, `AbstractCache`, `AbstractPersistenceRepository`, `AbstractUIServlet`.
- **Facade, Decorator and wrapper:** `LoadBalanced*Operations`, the HTTP wrappers, and the cache wrapping storage behind the same interface.
- **Null Object and graceful degradation:** `NoStorage`, popularity fallback, "notFound" image.
- **Others:** Repository, Factory (`CreatorFactory`), Observer (servlet lifecycle listeners), Front Controller/MVC, Post/Redirect/Get.
- **Distributed consistency helpers:** broadcast cache eviction, global maintenance mode, and a shared recommender training timestamp.

## 7. Notable Issues and Caveats

**Security** (largely deliberate benchmark simplifications, unsuitable for production)
- `dockerbase/ssl/key.pem` is a committed private key, and the RabbitMQ credentials `admin:nimda` are hard-coded.
- In HTTPS mode, `RESTClient` disables certificate and hostname verification globally.
- Auth:
  - The signing salt is hard-coded (`"thebestsecretkey"`), and the signature is salted SHA-512 rather than an HMAC.
  - Session IDs come from non-secure `Random`.
  - `login` takes the password as a query parameter.
  - Cart endpoints re-sign any blob they receive without validating it, and only `placeorder` validates.
  - Credit card numbers pass through the blob and are persisted as-is.
- WebUI error pages show full stack traces (information disclosure), and the 404 and 500 pages reuse the title "TeaStore Timeout".

**Bugs and robustness**
- `UserRepository.getUserByName` never closes its `EntityManager`, so it leaks.
- `ImageDB.unmap` ignores its `db` parameter and always operates on `webui`, so product-key unmapping is a no-op.
- `CreatorFactory` throws an NPE in `newRunnable()` if `categoryImages` is null, and `remove(0)` on a list is O(n) and not thread-safe.
- `ImageCreator` throws if the category image is as large as or larger than the target.
- `DriveStorage`: `lockedIDs` grows without bound, and the `exists()` check in `saveData` happens outside the write lock.
- `ImageProviderEndpoint` returns 500 instead of 400 for a malformed size string.
- `RecommenderSelector` swallows reflection exceptions with `printStackTrace`, so `recommender` may be null on some failure paths.
- `CartActionServlet.confirmOrder` throws on a malformed `MM/yyyy` expiry.
- `InitialDataGenerationDaemon` has a leftover `System.out.println("TEST")`, and the persistence test dir contains an unusual `RegistrationDaemon` `@WebListener`.

**Housekeeping**
- Version drift: Helm `appVersion` is 1.4.0 against POM 1.4.2. Kieker is 1.15 in `registryclient`, `entities` and the base-image docs, but 1.14 in `kieker.rabbitmq`.
- The Helm `values.yaml` lacks a `serviceAccount` block that `_helpers.tpl` references.
- Some README/GET_STARTED anchors are broken.
- Checked-in Eclipse metadata references Tomcat 8.5/Java 1.8 and is stale.
- `about.jsp` has mojibake ("Andr Bauer").
- The vendored Bootstrap CSS, source maps and jQuery should be excluded from code metrics.