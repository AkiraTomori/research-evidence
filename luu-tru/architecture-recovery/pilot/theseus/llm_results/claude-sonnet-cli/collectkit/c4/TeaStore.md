# System Context

The TeaStore is a microservice reference and benchmarking application that emulates a web store for tea and tea supplies. Its architectural purpose is to give performance engineers, researchers, and autoscaling/observability tool authors a realistic, replicable, instrumentable distributed workload. Beyond store functionality, it deliberately exposes test-oriented capabilities: database (re)generation, service reset, and cache/recommender retraining controls.

**Actors**
- **Shopper (Web User):** browses categories and products, manages a cart, logs in, places orders, and views recommendations through a browser.
- **Test Operator / Benchmark Engineer:** deploys the system (Docker, Docker Compose, Kubernetes, Helm), triggers database generation and service resets, and varies replica counts.
- **Load Generator (LIMBO, JMeter, Cypress E2E):** drives HTTP traffic against the WebUI to emulate user populations and validate end-to-end behavior.
- **Observability Analyst:** consumes monitoring records and traces to model and analyze system behavior.

**External systems**
- **Relational Database (JPA/SQL):** durable store for catalog, user, and order data.
- **Kieker Monitoring Infrastructure / RabbitMQ:** collects operation-execution records emitted by instrumented services.
- **Container Platform (Docker / Kubernetes / Istio):** hosts replicas of each service and optionally supplies OpenTracing.

```mermaid
C4Context
    title System Context diagram for TeaStore

    Person(shopper, "Shopper", "Browses products, manages cart, logs in and places orders")
    Person(operator, "Test Operator", "Deploys, scales, resets and populates the system")
    Person(analyst, "Observability Analyst", "Analyzes monitoring records and traces")
    System_Ext(loadgen, "Load Generator / E2E Tests", "LIMBO, JMeter, Cypress drive HTTP workloads")

    System(teastore, "TeaStore", "Microservice reference web store for benchmarking, modeling and resource management research")

    SystemDb_Ext(rdbms, "Relational Database", "Stores categories, products, users, orders")
    SystemQueue_Ext(kieker, "Kieker Monitoring Backend (RabbitMQ)", "Receives operation-execution records")
    System_Ext(platform, "Container Platform", "Docker, Kubernetes, Istio hosting service replicas")

    Rel(shopper, teastore, "Shops using", "HTTPS")
    Rel(operator, teastore, "Deploys, populates, resets", "HTTP/Containers")
    Rel(loadgen, teastore, "Generates load against", "HTTP")
    Rel(teastore, rdbms, "Persists data in", "JDBC/JPA")
    Rel(teastore, kieker, "Publishes monitoring records to", "AMQP")
    Rel(analyst, kieker, "Analyzes records from")
    Rel(platform, teastore, "Hosts and scales")
```

# Containers

The system is decomposed into six independently deployable services, each packaged as a WAR on a shared Tomcat base image (`teastore-base`), plus shared libraries embedded into each service at build time. Services find one another through a registry and call each other via REST with client-side load balancing, so each can be replicated without limit.

| Container | Responsibility | Technology |
|---|---|---|
| **WebUI** | Server-rendered storefront and test controls; orchestrates calls to all other services | Java Servlets/JSP, Tomcat |
| **Auth** | Session validation, cart/session blob handling, password hashing, user actions | Java, JAX-RS, BCrypt/SHA |
| **Persistence** | Sole owner of the database; CRUD REST API, entity caching, data generation | Java, JAX-RS, JPA (EclipseLink-style EMF), Tomcat |
| **Recommender** | Product recommendation via pluggable algorithms; periodic training | Java, JAX-RS, Slope One / popularity / order-based |
| **Image Provider** | Serves scaled product images with pluggable cache and storage policies | Java, JAX-RS, in-memory caches, disk storage |
| **Registry** | Service discovery and heartbeat tracking | Java, JAX-RS |
| **Shared Libraries** (build-time) | Entities (DTO contracts), Registry Client (discovery, load balancing, REST facades, tracing), Kieker probes/RabbitMQ log collection, Docker memory configurator | Java, Ribbon-style balancing, Kieker, AMQP |

**Architectural style:** microservices with a service registry (client-side discovery), a thin-gateway-like UI tier, database-per-owner (only Persistence touches storage), and shared-kernel libraries for contracts and cross-cutting concerns.

```mermaid
C4Container
    title Container diagram for TeaStore

    Person(shopper, "Shopper", "Uses the web store")
    Person(operator, "Test Operator", "Populates, resets, scales")
    System_Ext(loadgen, "Load Generator / E2E Tests", "LIMBO, JMeter, Cypress")
    SystemDb_Ext(rdbms, "Relational Database", "SQL database")
    SystemQueue_Ext(kieker, "Kieker Monitoring Backend", "RabbitMQ log transport")

    Container_Boundary(ts, "TeaStore") {
        Container(webui, "WebUI Service", "Java, Servlets/JSP, Tomcat", "Storefront, cart, login, profile, order, database/reset controls")
        Container(auth, "Auth Service", "Java, JAX-RS", "Session and cart handling, login verification, password hashing")
        Container(persistence, "Persistence Service", "Java, JAX-RS, JPA", "CRUD REST API over categories, products, users, orders; cache; data generation")
        Container(recommender, "Recommender Service", "Java, JAX-RS", "Recommendation algorithms and training")
        Container(image, "Image Provider Service", "Java, JAX-RS", "Scaled images with pluggable caching and storage")
        Container(registry, "Registry Service", "Java, JAX-RS", "Service discovery and heartbeat tracking")
        Container(shared, "Shared Libraries", "Java JARs", "Entities, Registry Client, Kieker probes/log collector, memory configurator")
    }

    Rel(shopper, webui, "Uses", "HTTPS")
    Rel(operator, webui, "Controls", "HTTP")
    Rel(loadgen, webui, "Drives", "HTTP")

    Rel(webui, auth, "Validates sessions, manages cart", "REST/JSON via load balancer")
    Rel(webui, persistence, "Reads/writes catalog and orders", "REST/JSON")
    Rel(webui, recommender, "Requests recommendations", "REST/JSON")
    Rel(webui, image, "Fetches product images", "REST/JSON")
    Rel(auth, persistence, "Loads/updates users and orders", "REST/JSON")
    Rel(recommender, persistence, "Pulls training data", "REST/JSON")
    Rel(image, persistence, "Reads product data for image set-up", "REST/JSON")

    Rel(webui, registry, "Registers, discovers", "REST")
    Rel(auth, registry, "Registers, discovers", "REST")
    Rel(persistence, registry, "Registers, discovers", "REST")
    Rel(recommender, registry, "Registers, discovers", "REST")
    Rel(image, registry, "Registers, discovers", "REST")

    Rel(persistence, rdbms, "Reads and writes", "JDBC/JPA")
    Rel(shared, kieker, "Publishes records", "AMQP")
    Rel(webui, shared, "Embeds")
    Rel(auth, shared, "Embeds")
    Rel(persistence, shared, "Embeds")
    Rel(recommender, shared, "Embeds")
    Rel(image, shared, "Embeds")
```

# Components

## WebUI Service

Presentation tier. A family of servlets handles page requests, and each servlet delegates to load-balanced REST facades rather than owning business logic. It is the system's entry point and orchestrator.

| Component | Responsibility |
|---|---|
| **WebuiStartup** | Registers the service with the registry and waits for dependencies |
| **AbstractUIServlet** | Template for all pages: shared layout, session handling, data access helpers |
| **Page Servlets** (Index, Category, Product, Cart, Order, Profile, Login, AboutUs, Error) | One servlet per page, MVC controller style |
| **Action Servlets** (CartAction, LoginAction, DataBaseAction) | Command-style endpoints that handle form submissions and redirect |
| **DataBaseServlet / StatusServlet** | Test-oriented controls for database generation, service status and reset |
| **ELHelperUtils** | View helper for JSP expression-language rendering |
| **ReadyRest** | Readiness endpoint for orchestrators |

```mermaid
C4Component
    title Component diagram for WebUI Service

    Container(registryclient, "Registry Client Library", "Java", "Discovery, load balancing, REST facades")
    Container(entities, "Entities Library", "Java", "Shared DTOs")
    Container(registry, "Registry Service", "REST", "Discovery")
    Container(backends, "Auth, Persistence, Recommender, Image", "REST", "Backend services")
    Person(user, "Shopper", "Browser")

    Container_Boundary(webui, "WebUI Service") {
        Component(startup, "WebuiStartup", "ServletContextListener", "Registers service, readiness wait")
        Component(abs, "AbstractUIServlet", "Template Method", "Common page and session behavior")
        Component(pages, "Page Servlets", "MVC Controllers", "Index, Category, Product, Cart, Order, Profile, Login, About, Error")
        Component(actions, "Action Servlets", "Command Controllers", "CartAction, LoginAction, DataBaseAction")
        Component(ctrl, "DataBase / Status Servlets", "Test Controls", "Data generation, status, reset")
        Component(el, "ELHelperUtils", "View Helper", "Rendering helpers for JSP")
        Component(ready, "ReadyRest", "JAX-RS", "Readiness probe")
    }

    Rel(user, pages, "Requests pages", "HTTPS")
    Rel(user, actions, "Submits forms", "HTTPS")
    Rel(pages, abs, "Extends")
    Rel(actions, abs, "Extends")
    Rel(ctrl, abs, "Extends")
    Rel(pages, el, "Uses")
    Rel(pages, registryclient, "Calls backends via")
    Rel(actions, registryclient, "Calls backends via")
    Rel(ctrl, registryclient, "Calls backends via")
    Rel(pages, entities, "Uses")
    Rel(startup, registryclient, "Registers with")
    Rel(registryclient, registry, "Heartbeat, lookup", "REST")
    Rel(registryclient, backends, "Load-balanced calls", "REST/JSON")
```

## Auth Service

Security boundary that keeps credential and session logic outside the UI and persistence tiers.

| Component | Responsibility |
|---|---|
| **AuthStartup** | Service registration and lifecycle |
| **AuthUserActionsRest** | Login, logout, and user-session verification endpoints |
| **AuthCartRest** | Cart operations bound to a session |
| **ReadyRest** | Readiness endpoint |
| **ISecurityProvider** with BCrypt/SHA implementations | Strategy for password hashing and verification |
| **IKeyProvider / ConstantKeyProvider** | Key supply for session signing/encryption |
| **ISessionIdGenerator / RandomSessionIdGenerator** | Session identifier generation |

```mermaid
C4Component
    title Component diagram for Auth Service

    Container(registryclient, "Registry Client Library", "Java", "Discovery and REST facades")
    Container(entities, "Entities Library", "Java", "User, Order, SessionBlob")
    Container(persistence, "Persistence Service", "REST", "User and order data")
    Container(webui, "WebUI Service", "REST client", "Caller")

    Container_Boundary(auth, "Auth Service") {
        Component(startup, "AuthStartup", "ServletContextListener", "Registers with registry")
        Component(userrest, "AuthUserActionsRest", "JAX-RS Resource", "Login, logout, session checks")
        Component(cartrest, "AuthCartRest", "JAX-RS Resource", "Cart manipulation")
        Component(ready, "ReadyRest", "JAX-RS Resource", "Readiness")
        Component(secif, "ISecurityProvider", "Strategy Port", "Hash and verify passwords")
        Component(secimpl, "BCryptProvider / ShaSecurityProvider", "Strategy Adapters", "Concrete hashing")
        Component(key, "IKeyProvider / ConstantKeyProvider", "Strategy", "Session blob key supply")
        Component(sid, "ISessionIdGenerator / RandomSessionIdGenerator", "Strategy", "Session ids")
    }

    Rel(webui, userrest, "Calls", "REST/JSON")
    Rel(webui, cartrest, "Calls", "REST/JSON")
    Rel(userrest, secif, "Uses")
    Rel(cartrest, secif, "Uses")
    Rel(secimpl, secif, "Implements")
    Rel(secif, key, "Uses")
    Rel(secif, sid, "Uses")
    Rel(userrest, registryclient, "Fetches users via")
    Rel(cartrest, registryclient, "Fetches products via")
    Rel(registryclient, persistence, "Load-balanced calls", "REST")
    Rel(userrest, entities, "Uses")
    Rel(startup, registryclient, "Registers with")
```

## Persistence Service

The only container that touches the database. It exposes entity-oriented REST endpoints over a repository layer with a second-level cache and test data generation.

| Component | Responsibility |
|---|---|
| **REST Endpoints** (Category, Product, User, Order, OrderItem) | CRUD resources extending a generic CRUD endpoint contract |
| **DatabaseGenerationEndpoint** | Triggers database regeneration for tests |
| **CacheManagerEndpoint** | Cache control and reset |
| **Repositories** (Category, Product, User, Order, OrderItem) | Repository pattern; translate between entities and JPA models |
| **AbstractPersistenceRepository** | Generic CRUD template |
| **Persistence Entities** (PersistenceProduct, etc.) | JPA domain models, separated from shared DTO entities |
| **Attribute Converters** | Map `LocalDate`/`LocalDateTime` to SQL types |
| **EMFManager / EMFManagerInitializer** | EntityManagerFactory lifecycle |
| **CacheManager** | Cache lifecycle and invalidation |
| **DataGenerator / InitialDataGenerationDaemon** | Seeds data on startup |
| **RegistrationDaemon** | Registers with the registry |
| **DatabaseManagementEntity** | Database state/metadata |
| **IndexServlet** | Landing/health page |

```mermaid
C4Component
    title Component diagram for Persistence Service

    Container(registryclient, "Registry Client Library", "Java", "Registration and utilities")
    Container(entities, "Entities Library", "Java", "DTO contracts")
    ContainerDb(db, "Relational Database", "SQL", "Catalog, users, orders")
    Container(callers, "WebUI, Auth, Recommender, Image", "REST clients", "Callers")

    Container_Boundary(p, "Persistence Service") {
        Component(rest, "REST Endpoints", "JAX-RS", "Category, Product, User, Order, OrderItem")
        Component(gen, "DatabaseGenerationEndpoint", "JAX-RS", "Regenerates data")
        Component(cacheep, "CacheManagerEndpoint", "JAX-RS", "Cache control")
        Component(repo, "Repositories", "Repository Pattern", "Per-aggregate data access")
        Component(absrepo, "AbstractPersistenceRepository", "Generic Base", "CRUD template")
        Component(domain, "Persistence Domain Models", "JPA Entities", "Persistence* classes")
        Component(conv, "Attribute Converters", "JPA Converters", "Date mapping")
        Component(emf, "EMFManager / Initializer", "Factory", "EntityManagerFactory lifecycle")
        Component(cache, "CacheManager", "Cache", "Query/entity cache")
        Component(dg, "DataGenerator / InitialDataGenerationDaemon", "Daemon", "Seed data")
        Component(reg, "RegistrationDaemon", "Daemon", "Registry registration")
        Component(idx, "IndexServlet", "Servlet", "Landing page")
    }

    Rel(callers, rest, "CRUD calls", "REST/JSON")
    Rel(rest, repo, "Delegates to")
    Rel(gen, dg, "Invokes")
    Rel(cacheep, cache, "Controls")
    Rel(repo, absrepo, "Extends")
    Rel(repo, domain, "Maps")
    Rel(domain, conv, "Uses")
    Rel(absrepo, emf, "Obtains EntityManager from")
    Rel(repo, cache, "Uses")
    Rel(emf, db, "Connects", "JDBC/JPA")
    Rel(dg, repo, "Writes via")
    Rel(reg, registryclient, "Registers using")
    Rel(rest, registryclient, "Extends AbstractCRUDEndpoint from")
    Rel(rest, entities, "Exchanges")
```

## Recommender Service

Strategy-based recommendation engine with scheduled retraining.

| Component | Responsibility |
|---|---|
| **RecommenderStartup** | Registration and initial training |
| **TrainEndpoint / RecommendEndpoint / RecommendSingleEndpoint** | REST API for training and recommendations |
| **RecommenderSelector** | Chooses algorithm, with fallback on failure |
| **IRecommender / AbstractRecommender** | Algorithm contract and shared training scaffolding |
| **PopularityBasedRecommender** | Popularity baseline |
| **OrderBasedRecommender** | Order-history-driven recommendations |
| **SlopeOne / PreprocessedSlopeOne (cf)** | Collaborative filtering |
| **DummyRecommender / UseFallBackException** | Fallback and signaling |
| **OrderItemSet** | Training data structure |
| **RetrainDaemon / TrainingSynchronizer** | Periodic retraining and cross-replica synchronization |
| **IndexServlet** | Landing page |

```mermaid
C4Component
    title Component diagram for Recommender Service

    Container(registryclient, "Registry Client Library", "Java", "Discovery and REST facades")
    Container(entities, "Entities Library", "Java", "DTOs")
    Container(persistence, "Persistence Service", "REST", "Training data")
    Container(webui, "WebUI Service", "REST client", "Caller")

    Container_Boundary(r, "Recommender Service") {
        Component(startup, "RecommenderStartup", "ServletContextListener", "Registration, initial training")
        Component(rec, "RecommendEndpoint / RecommendSingleEndpoint", "JAX-RS", "Recommendation API")
        Component(train, "TrainEndpoint", "JAX-RS", "Manual training trigger")
        Component(sel, "RecommenderSelector", "Strategy Selector", "Selects algorithm, falls back")
        Component(iface, "IRecommender / AbstractRecommender", "Strategy Port", "Algorithm contract")
        Component(pop, "PopularityBasedRecommender", "Strategy", "Popular items")
        Component(ord, "OrderBasedRecommender", "Strategy", "Order-driven")
        Component(cf, "SlopeOne / PreprocessedSlopeOne", "Strategy", "Collaborative filtering")
        Component(dummy, "DummyRecommender / UseFallBackException", "Fallback", "Safe default")
        Component(set, "OrderItemSet", "Model", "Training data structure")
        Component(daemon, "RetrainDaemon", "Scheduler", "Periodic retraining")
        Component(sync, "TrainingSynchronizer", "Synchronizer", "Coordinates training state")
    }

    Rel(webui, rec, "Requests recommendations", "REST/JSON")
    Rel(rec, sel, "Uses")
    Rel(train, sel, "Triggers training via")
    Rel(sel, iface, "Selects")
    Rel(pop, iface, "Implements")
    Rel(ord, iface, "Implements")
    Rel(cf, iface, "Implements")
    Rel(dummy, iface, "Implements")
    Rel(iface, set, "Trains on")
    Rel(startup, daemon, "Starts")
    Rel(daemon, sync, "Uses")
    Rel(sync, registryclient, "Loads data via")
    Rel(registryclient, persistence, "REST", "JSON")
    Rel(startup, registryclient, "Registers with")
    Rel(sel, entities, "Uses")
```

## Image Provider Service

Image delivery pipeline with policy-driven caching and storage, optimized for experimentation with cache behavior.

| Component | Responsibility |
|---|---|
| **ImageProviderEndpoint** | REST endpoint for images |
| **ImageProvider** | Facade coordinating DB, scaling, and storage |
| **ImageDB / ImageDBKey** | Image index/lookup |
| **ImageScaler** | Resizing to size presets |
| **StoreImage** | Image payload representation |
| **Cache Strategies** (LRU, LFU, MRU, FIFO, LIFO, Random; AbstractCache) | Replacement policies behind `IDataCache` |
| **Cache Entries** (Simple, Counted, Timed) | Entry types supporting policies |
| **Cache Rules** (CacheAll) | Admission policy |
| **Storage** (`IDataStorage`, DriveStorage, NoStorage) | Persistence of images |
| **Storage Rules** (StoreAll, StoreLargeImages) | Storage admission policies |
| **Setup** (SetupController, ImageCreator, CreatorRunner, factories, CachingMode, StorageMode) | Initial image generation and configuration |
| **ImageProviderStartup** | Registration and configuration |

```mermaid
C4Component
    title Component diagram for Image Provider Service

    Container(registryclient, "Registry Client Library", "Java", "Discovery and REST facades")
    Container(entities, "Entities Library", "Java", "DTOs, ImageSize")
    Container(persistence, "Persistence Service", "REST", "Product data")
    Container(webui, "WebUI Service", "REST client", "Caller")
    ContainerDb(disk, "Image Storage", "Filesystem", "Persisted images")

    Container_Boundary(i, "Image Provider Service") {
        Component(ep, "ImageProviderEndpoint", "JAX-RS", "Serves images")
        Component(prov, "ImageProvider", "Facade", "Coordinates lookup, scale, cache, store")
        Component(idb, "ImageDB / ImageDBKey", "Index", "Image metadata")
        Component(scaler, "ImageScaler", "Transformer", "Resize")
        Component(cacheif, "IDataCache + Policies", "Strategy", "LRU, LFU, MRU, FIFO, LIFO, Random")
        Component(entry, "Cache Entries", "Decorator", "Simple, Counted, Timed")
        Component(crule, "Cache Rules", "Policy", "CacheAll")
        Component(storeif, "IDataStorage", "Strategy Port", "Storage contract")
        Component(drive, "DriveStorage / NoStorage", "Adapters", "Disk or no-op")
        Component(srule, "Storage Rules", "Policy", "StoreAll, StoreLargeImages")
        Component(setup, "Setup (SetupController, ImageCreator, Factories)", "Factory/Builder", "Generates images, configures modes")
        Component(startup, "ImageProviderStartup", "ServletContextListener", "Registers, bootstraps")
    }

    Rel(webui, ep, "Requests images", "REST")
    Rel(ep, prov, "Delegates to")
    Rel(prov, idb, "Uses")
    Rel(prov, scaler, "Uses")
    Rel(prov, cacheif, "Reads/writes")
    Rel(cacheif, entry, "Stores")
    Rel(cacheif, crule, "Admission check")
    Rel(prov, storeif, "Reads/writes")
    Rel(drive, storeif, "Implements")
    Rel(storeif, srule, "Admission check")
    Rel(drive, disk, "Reads/writes")
    Rel(startup, setup, "Invokes")
    Rel(setup, cacheif, "Configures")
    Rel(setup, storeif, "Configures")
    Rel(setup, registryclient, "Fetches products via")
    Rel(registryclient, persistence, "REST", "JSON")
    Rel(ep, entities, "Uses")
```

## Registry Service

Minimal discovery server; stateful but lightweight and deliberately simple.

| Component | Responsibility |
|---|---|
| **RegistryStartup** | Lifecycle initialization |
| **RegistryREST** | Registration, deregistration, and lookup endpoints |
| **Registry** | In-memory service instance store |
| **HeartbeatInfo** | Liveness metadata for expiry |
| **IndexServlet** | Landing page |

```mermaid
C4Component
    title Component diagram for Registry Service

    Container(clients, "All Services (Registry Client)", "REST clients", "Register, heartbeat, look up")

    Container_Boundary(reg, "Registry Service") {
        Component(startup, "RegistryStartup", "ServletContextListener", "Initializes registry")
        Component(rest, "RegistryREST", "JAX-RS Resource", "Register, unregister, list services")
        Component(store, "Registry", "In-memory Store", "Service name to instance list")
        Component(hb, "HeartbeatInfo", "Value Object", "Liveness timestamps")
        Component(idx, "IndexServlet", "Servlet", "Landing page")
    }

    Rel(clients, rest, "Register/heartbeat/lookup", "REST/JSON")
    Rel(rest, store, "Reads/updates")
    Rel(store, hb, "Tracks")
    Rel(startup, store, "Initializes")
```

## Shared Libraries

Four build-time modules serve as a shared kernel and cross-cutting infrastructure.

### Registry Client Library

Hides discovery, load balancing, and inter-service REST from every service.

| Component | Responsibility |
|---|---|
| **RegistryClient** | Registration, deregistration, and lookup API |
| **RegistryClientHeartbeatDaemon** | Periodic heartbeat |
| **StartupCallback / StartupCallbackTask** | Deferred startup hooks once dependencies are available |
| **Service** | Service identity enumeration |
| **ServiceLoadBalancer / EndpointClientCollection / ServiceLoadBalancerResult / LoadBalancerUpdaterDaemon / LoadBalancerTimeoutException** | Client-side load balancing and instance list refresh |
| **LoadBalanced Operations** (CRUD, Store, Image, Recommender) | Typed REST facades for each backend |
| **NonBalancedCRUDOperations** | Direct targeted CRUD calls |
| **RESTClient / AbstractCRUDEndpoint / Exceptions** | REST client and CRUD base |
| **RestUtil / HttpWrapper / ResponseWrapper / CharResponseWrapper** | HTTP and response helpers |
| **TrackingFilter / Tracing** | Request correlation and trace propagation |

### Entities Library

Shared DTOs (Category, Product, User, Order, OrderItem, ImageSize, ImageSizePreset) and `SessionBlob`, which form the inter-service contract.

### Kieker Library

AspectJ probes (`AbstractOperationExecutionWithParameterAspect`, records), a RabbitMQ log consumer (`LogReaderDaemon`, `LogConsumer`, `MemoryLogStorage`, `FileWriterDaemon`), and display/reset servlets for monitoring.

### Docker Memory Configurator

Adjusts JVM heap based on container memory limits at start-up.

```mermaid
C4Component
    title Component diagram for Shared Libraries

    Container(services, "All Services", "Java WARs", "Consumers")
    Container(registry, "Registry Service", "REST", "Discovery")
    Container(backends, "Backend Services", "REST", "Targets")
    System_Ext(rabbit, "RabbitMQ / Kieker Backend", "Monitoring transport")

    Container_Boundary(shared, "Shared Libraries") {
        Component(rc, "RegistryClient + HeartbeatDaemon", "Client", "Registration and lookup")
        Component(cb, "StartupCallback / Task", "Callback", "Deferred startup hooks")
        Component(lb, "ServiceLoadBalancer + Updater Daemon", "Client-side Load Balancer", "Instance selection and refresh")
        Component(ops, "LoadBalanced Operations", "Facade", "Typed CRUD, Store, Image, Recommender calls")
        Component(nb, "NonBalancedCRUDOperations", "Facade", "Direct CRUD")
        Component(util, "RESTClient / AbstractCRUDEndpoint / Exceptions", "Utilities", "Base REST abstractions")
        Component(http, "RestUtil / HttpWrapper / ResponseWrappers", "Utilities", "HTTP helpers")
        Component(trace, "TrackingFilter / Tracing", "Filter", "Correlation and trace headers")
        Component(ent, "Entities + SessionBlob", "Shared Kernel", "Inter-service DTO contract")
        Component(probes, "Kieker Probes + Records", "AspectJ Aspects", "Operation execution monitoring")
        Component(logger, "LogReaderDaemon / LogConsumer / FileWriter / MemoryLogStorage", "Consumer", "Collects and stores records")
        Component(mem, "Docker Memory Configurator", "Bootstrap Utility", "Heap tuning")
    }

    Rel(services, ops, "Call backends through")
    Rel(services, rc, "Register with")
    Rel(services, ent, "Exchange")
    Rel(rc, registry, "Registers and heartbeats", "REST")
    Rel(rc, cb, "Triggers")
    Rel(ops, lb, "Selects instances via")
    Rel(lb, rc, "Reads service list from")
    Rel(ops, util, "Uses")
    Rel(ops, http, "Uses")
    Rel(ops, ent, "Marshals")
    Rel(nb, util, "Uses")
    Rel(util, http, "Uses")
    Rel(trace, http, "Wraps")
    Rel(ops, backends, "Calls", "REST/JSON")
    Rel(probes, ent, "Uses")
    Rel(probes, rabbit, "Publishes records", "AMQP")
    Rel(logger, rabbit, "Consumes records", "AMQP")
    Rel(services, mem, "Tunes heap at startup")
```

## Architectural Patterns and Rationale

- **Microservices with registry-based client-side discovery:** replication without limit and a realistic distributed workload for benchmarking.
- **Shared kernel:** the Entities library gives compatible contracts with low per-service duplication, trading some build-time coupling for simplicity.
- **Facade and Gateway:** typed load-balanced operations isolate services from transport and discovery detail (the Registry Client has the highest fan-in).
- **Repository and Aggregate boundaries:** persistence isolates JPA models from DTOs and funnels all database access through one service.
- **Strategy, Policy, and Template Method:** used for recommenders, cache replacement, storage rules, security providers, and servlets, so alternatives can be swapped and compared in experiments.
- **Daemon and background worker:** heartbeats, load balancer refresh, retraining, data generation, and log collection run outside request paths.
- **Cross-cutting aspect-oriented monitoring:** Kieker probes and tracing filters add observability without touching business logic.
- **Layering:** presentation (WebUI), orchestration and security (Auth), domain services (Recommender, Image), data (Persistence), and infrastructure (Registry, shared libraries), with dependencies flowing downward.