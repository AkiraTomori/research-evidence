% 3.1 — Architecture Overview – Component Diagram
# 3.1 Architecture Overview – Component Diagram

## 3.1.1 Purpose and Scope

This section gives the component view of the TeaStore system as it is implemented in the repository. It shows the deployable services, the shared libraries they depend on, the external systems they talk to, and the main internal components of each module. Every element is taken from the supplied source files. The system-level diagram (Figure 3.1-1) is for all stakeholders. Figures 3.1-2 to 3.1-9 zoom into each module for developers and integrators, who can check them against the packages and classes in the codebase.

Three limits apply to the evidence. The JSP pages referenced by the WebUI (`WEB-INF/pages/*.jsp`) were not supplied. Deployment descriptors (`web.xml`, `persistence.xml`, AspectJ `aop.xml`) and the JAX-RS `Application` subclasses were not supplied either. Where a statement depends on one of these, the text says it is inferred from client-side code, for example the REST application path `rest` in `RESTClient.DEFAULT_REST_APPLICATION`.

## 3.1.2 System Context in Brief

TeaStore is an online tea shop built as a set of cooperating web services. A browser user only talks to the WebUI. The WebUI calls the Auth, Persistence, Image and Recommender services over REST with JSON payloads. The Auth, Image and Recommender services call the Persistence service in turn. The Persistence service is the only component that talks to the relational database.

The Registry service connects the services. Each service announces itself to it, sends heartbeats and looks up peers through it. Peer lookup goes through client-side load balancers in the shared `registryclient` library. Because the Registry is the lookup point for every service, it is a central point of coordination.

The Cypress end-to-end tests and the Locust load script act as external clients of the WebUI.

## 3.1.3 Figure 3.1-1: System-Level Component Diagram

File: `fig_3_1_1_system_components.puml`

```plantuml
@startuml fig_3_1_1_system_components
skinparam componentStyle rectangle
skinparam shadowing false
title Figure 3.1-1 TeaStore System-Level Component Diagram

actor "Browser user" as user
component "Cypress e2e tests\n(e2e-tests)" as cypress
component "Locust load script\n(examples/locust)" as locust

package "TeaStore services (web applications)" {
  component "WebUI\n(tools.descartes.teastore.webui)" as webui
  component "Auth\n(tools.descartes.teastore.auth)" as auth
  component "Image Provider\n(tools.descartes.teastore.image)" as image
  component "Recommender\n(tools.descartes.teastore.recommender)" as reco
  component "Persistence\n(tools.descartes.teastore.persistence)" as pers
  component "Registry\n(tools.descartes.teastore.registry)" as registry
}

package "Shared libraries" {
  component "Entities\n(DTOs, ImageSize, SessionBlob)" as entities
  component "Registry Client\n(load balancing, REST clients, tracing)" as rc
  component "Kieker probes\n(AspectJ probe, records)" as probes
}

package "Operations utilities" {
  component "Kieker RabbitMQ log service\n(separate web application)" as klog
  component "Docker memory configurator\n(command line tool)" as memcfg
}

database "MariaDB / MySQL\nor in-memory HSQLDB" as db
component "Jaeger tracing backend" as jaeger
queue "RabbitMQ queue 'kieker'" as rabbit
file "Tomcat setenv.sh" as setenv

user --> webui : HTTP (servlets)
cypress --> webui : HTTP
locust --> webui : HTTP

webui --> auth : REST useractions, cart
webui --> pers : REST CRUD, generatedb
webui --> image : REST image, regenerate
webui --> reco : REST recommend, train

auth --> pers : REST products, users, orders, orderitems
image --> pers : REST categories, products, generatedb
reco --> pers : REST orderitems, orders, generatedb
reco --> reco : REST train/timestamp (multicast)
pers --> pers : REST cache, emf, maintenance (multicast)

pers --> db : JPA (EclipseLink)

webui --> registry : register, heartbeat, lookup
auth --> registry : register, heartbeat, lookup
image --> registry : register, heartbeat, lookup
reco --> registry : register, heartbeat, lookup
pers --> registry : register, heartbeat, lookup

webui ..> jaeger : spans
auth ..> jaeger : spans
image ..> jaeger : spans
reco ..> jaeger : spans
pers ..> jaeger : spans

webui ..> rc : uses
auth ..> rc : uses
image ..> rc : uses
reco ..> rc : uses
pers ..> rc : uses
rc ..> entities : uses
webui ..> entities : uses
auth ..> entities : uses
image ..> entities : uses
reco ..> entities : uses
pers ..> entities : uses
probes ..> entities : uses

klog --> rabbit : consumes Kieker records
memcfg --> setenv : writes -Xmx
@enduml
```

The solid arrows between services show logical REST calls. They are physically made by the `registryclient` library, which resolves target instances through the Registry and balances requests across them. The dotted arrows show compile-time or runtime library use. The Registry does not register itself. The Kieker probes produce monitoring records. The connection from those records to RabbitMQ is configured in files that were not supplied, so it is not drawn.

## 3.1.4 Component Inventory

Table 3.1-1 lists every module in the repository.

| Component | Repository path | Kind | Responsibility |
|---|---|---|---|
| Registry | `services/tools.descartes.teastore.registry` | Web service | Keeps a map of service name to instance locations. Accepts register and unregister calls. Removes instances whose heartbeat is older than 10 s (cleanup every 2.5 s). |
| WebUI | `services/tools.descartes.teastore.webui` | Web application (servlets plus static assets) | Renders the shop. Handles sessions through a cookie holding a `SessionBlob`. Orchestrates calls to all backend services. |
| Auth | `services/tools.descartes.teastore.auth` | Web service | Login, logout and session validation. Cart manipulation. Order placement. |
| Image Provider | `services/tools.descartes.teastore.image` | Web service | Generates, stores, caches, scales and serves product and web images as base64 data strings. |
| Persistence | `services/tools.descartes.teastore.persistence` | Web service | JPA persistence of categories, products, users, orders and order items. Database generation. Cache and EMF coordination across instances. |
| Recommender | `services/tools.descartes.teastore.recommender` | Web service | Trains on order history and returns product recommendations. Selectable algorithm with fallback. |
| Entities | `interfaces/tools.descartes.teastore.entities` | Library | Shared data transfer objects: `Category`, `Product`, `User`, `Order`, `OrderItem`, `ImageSize`, `ImageSizePreset`, `message.SessionBlob`. |
| Registry Client | `utilities/tools.descartes.teastore.registryclient` | Library | Registration, heartbeat, client-side load balancing, REST client helpers, tracing, Kieker header propagation. |
| Kieker probes | `utilities/tools.descartes.teastore.kieker.probes` | Library | AspectJ probe `AbstractOperationExecutionWithParameterAspect` and the records `OperationExecutionWithParametersRecord` and `IPayloadCharacterization`. |
| Kieker RabbitMQ log service | `utilities/tools.descartes.teastore.kieker.rabbitmq` | Separate web application | Reads Kieker records from RabbitMQ, holds them in memory and writes them to files. Exposes `/index`, `/displaylogs` and `/reset`. Uses `javax.servlet`, while the TeaStore services use `jakarta.servlet`. |
| Docker memory configurator | `utilities/tools.descartes.teastore.dockermemoryconfigurator` | Command-line program | Reads the host and cgroup memory limits and writes `-Xmx` into `/usr/local/tomcat/bin/setenv.sh`. Default is 80 % of the cgroup limit. |
| Cypress tests | `e2e-tests/cypress` | Test suite | Browser tests: `auth`, `categories`, `navigation`, `shopping_cart`. |
| Locust script | `examples/locust/locustfile.py` | Load generator | Simulates a user session against the WebUI: login, browse, optional buy, profile, logout. |

All services and the log service are web applications. They use servlet listeners, servlets and JAX-RS resources. The configurator targets a Tomcat installation, so Tomcat is the inferred runtime.

## 3.1.5 External Systems and Configuration Points

Table 3.1-2 lists the external systems and the configuration inputs found in the code.

| External element | Accessed by | Mechanism and configuration found in code |
|---|---|---|
| Relational database | Persistence (`EMFManager`) | JPA persistence unit `tools.descartes.teastore.persistence`. JNDI entries `inMemoryDB`, `databaseHost`, `databasePort`. The default is a MySQL/MariaDB JDBC URL ending in `/teadb` (host `localhost`, port `3306`). With `inMemoryDB=true` it uses HSQLDB (`jdbc:hsqldb:mem:test`). |
| Jaeger tracing backend | All five services (`Tracing.init`) | `JaegerTracer` with a constant sampler and B3 header propagation. `GlobalTracer.register` is called in each startup listener. |
| RabbitMQ | Kieker RabbitMQ log service (`LogReaderDaemon`) | AMQP URI `amqp://admin:nimda@127.0.0.1`, queue `kieker`. |
| Registry URL and instance identity | Registry Client | JNDI entries `registryURL`, `servicePort` (fallback 8080), `hostName`, `useHostIP`. The default registry URL is `http://localhost:<port>/tools.descartes.teastore.registry/rest/services/`. |
| Recommender settings | Recommender | JNDI entries `recommenderAlgorithm` (`Popularity`, `SlopeOne`, `PreprocessedSlopeOne`, `OrderBased`; default `SlopeOne`) and `recommenderLoopTime` (periodic retraining). |
| Transport security | Registry Client (`RESTClient`) | The environment variable `USE_HTTPS=true` switches to HTTPS with a trust-all certificate and host-name verifier. |
| Monitoring switches | Kieker probes | The environment variable `LOG_PARAMETERS=true` records parameter and return values. |

## 3.1.6 Figure 3.1-2: Registry Client Library

File: `fig_3_1_2_registryclient_components.puml`

This library is the integration backbone. Every service uses it.

```plantuml
@startuml fig_3_1_2_registryclient_components
skinparam componentStyle rectangle
skinparam shadowing false
title Figure 3.1-2 Registry Client Library Components

package "registryclient" {
  component "RegistryClient" as RegistryClient
  component "RegistryClientHeartbeatDaemon" as Heartbeat
  component "StartupCallbackTask" as CbTask
  component "StartupCallback" as Cb
  component "Service (enum)" as Service
}
package "registryclient.loadbalancers" {
  component "ServiceLoadBalancer" as SLB
  component "EndpointClientCollection" as ECC
  component "ServiceLoadBalancerResult" as SLBR
  component "LoadBalancerUpdaterDaemon" as LBUD
  component "LoadBalancerTimeoutException" as LBTE
}
package "registryclient.rest" {
  component "LoadBalancedCRUDOperations" as LBCrud
  component "LoadBalancedImageOperations" as LBImg
  component "LoadBalancedRecommenderOperations" as LBReco
  component "LoadBalancedStoreOperations" as LBStore
  component "NonBalancedCRUDOperations" as NBCrud
  component "HttpWrapper" as HttpW
  component "ResponseWrapper" as RespW
  component "RestUtil" as RestUtil
  component "TrackingFilter" as TFilter
  component "CharResponseWrapper" as CharW
}
package "registryclient.tracing" {
  component "Tracing" as Tracing
}
package "registryclient.util" {
  component "RESTClient" as RESTClient
  component "AbstractCRUDEndpoint" as AbsCrud
  component "NotFoundException" as NFE
  component "TimeoutException" as TOE
}
component "Registry service (REST)" as RegSvc
component "Entities" as Ent

RegistryClient --> Heartbeat : schedules every 2.5 s
RegistryClient --> LBUD : schedules every 2.5 s
RegistryClient --> CbTask : runAfterServiceIsAvailable
CbTask --> Cb : invokes
CbTask --> RegistryClient : polls servers
Heartbeat --> RegistryClient : registerOnce
RegistryClient --> RegSvc : PUT, DELETE, GET services
RegistryClient --> Service : maps context path

LBUD --> SLB : refresh known services
SLB --> RegistryClient : getServersForService
SLB --> ECC : per-endpoint clients
SLB --> SLBR : wraps result
SLB --> LBTE : throws
ECC --> RESTClient : one per server
SLBR --> NFE
SLBR --> TOE

LBCrud --> SLB
LBCrud --> NBCrud
LBImg --> SLB
LBImg --> HttpW
LBImg --> RespW
LBReco --> SLB
LBReco --> HttpW
LBReco --> RespW
LBStore --> SLB
LBStore --> HttpW
LBStore --> RespW
LBStore --> RestUtil
NBCrud --> HttpW
NBCrud --> RespW
NBCrud --> RESTClient
HttpW --> Tracing : inject span
TFilter --> Tracing : extract span
TFilter --> CharW
AbsCrud ..> Ent : generic over entity
LBImg ..> Ent
LBStore ..> Ent
@enduml
```

## 3.1.7 Figure 3.1-3: WebUI Service

File: `fig_3_1_3_webui_components.puml`

```plantuml
@startuml fig_3_1_3_webui_components
skinparam componentStyle rectangle
skinparam shadowing false
title Figure 3.1-3 WebUI Components

package "webui.servlet" {
  component "AbstractUIServlet" as Abs
  component "IndexServlet /index" as S1
  component "AboutUsServlet /about" as S2
  component "CartServlet /cart" as S3
  component "CartActionServlet /cartAction" as S4
  component "CategoryServlet /category" as S5
  component "DataBaseServlet /database" as S6
  component "DataBaseActionServlet /dataBaseAction" as S7
  component "ErrorServlet /error" as S8
  component "LoginServlet /login" as S9
  component "LoginActionServlet /loginAction" as S10
  component "OrderServlet /order" as S11
  component "ProductServlet /product" as S12
  component "ProfileServlet /profile" as S13
  component "StatusServlet /status" as S14
}
package "webui.servlet.elhelper" {
  component "ELHelperUtils" as EL
}
package "webui.rest" {
  component "ReadyRest ready/isready" as Ready
}
package "webui.startup" {
  component "WebuiStartup" as Startup
}
component "Static assets\nbootstrap, teastore.css,\nautoRefreshScript.js, resizingscript.js" as Static
component "JSP pages\nWEB-INF/pages (not supplied)" as Jsp
component "Registry Client\nLoadBalanced*Operations,\nServiceLoadBalancer, RegistryClient" as RC
component "Entities\nSessionBlob, Category, Product,\nOrderItem, Order, User" as Ent

S1 --|> Abs
S2 --|> Abs
S3 --|> Abs
S4 --|> Abs
S5 --|> Abs
S6 --|> Abs
S7 --|> Abs
S8 --|> Abs
S9 --|> Abs
S10 --|> Abs
S11 --|> Abs
S12 --|> Abs
S13 --|> Abs
S14 --|> Abs

Abs --> Jsp : forward
Abs ..> Ent : cookie sessionBlob (JSON)
S12 --> EL
S13 --> EL
S1 --> RC : backend calls
S3 --> RC
S4 --> RC
S5 --> RC
S7 --> RC
S12 --> RC
S14 --> RC
Startup --> RC : register, preinitialize\nAUTH IMAGE PERSISTENCE RECOMMENDER
Jsp ..> Static : references
@enduml
```

`AbstractUIServlet` provides cookie-based session handling. The cookie `sessionBlob` holds the URL-encoded JSON of a `SessionBlob`. It also provides message cookies, redirects, and uniform error pages for 408, 404 and 500. Table 3.1-3 lists which backend each servlet calls, taken from the imports and method bodies.

| Servlet (URL) | Persistence | Auth | Image | Recommender | Other |
|---|---|---|---|---|---|
| IndexServlet (`/index`) | categories | isLoggedIn | web image | – | – |
| AboutUsServlet (`/about`) | – | isLoggedIn | web images | – | – |
| CartServlet (`/cart`) | products, categories | isLoggedIn | web and product images | recommend | – |
| CartActionServlet (`/cartAction`) | – | add, remove, updateQuantity, placeOrder, isLoggedIn | – | – | – |
| CategoryServlet (`/category`) | categories, products, product count | isLoggedIn | web and product images | – | – |
| DataBaseServlet (`/database`) | – | – | web image | – | – |
| DataBaseActionServlet (`/dataBaseAction`) | `generatedb` | – | `regenerateImages` | `train` (multicast) | – |
| ErrorServlet (`/error`) | categories | isLoggedIn | web images | – | – |
| LoginServlet (`/login`) | categories | isLoggedIn | web image | – | – |
| LoginActionServlet (`/loginAction`) | – | login, logout | – | – | – |
| OrderServlet (`/order`) | categories | isLoggedIn | web image | – | – |
| ProductServlet (`/product`) | categories, products | isLoggedIn | web and product images | recommend | `ELHelperUtils` |
| ProfileServlet (`/profile`) | categories, users, orders | isLoggedIn | web image | – | `ELHelperUtils` |
| StatusServlet (`/status`) | `generatedb/finished` | – | `image/finished` (multicast), web image | `train/isready` (multicast) | `RegistryClient.getServersForService` |

The `DataBaseActionServlet` multicasts a GET to the path `train/async` on the Recommender. The supplied `TrainEndpoint` exposes `train`, `train/timestamp` and `train/isready` but no `async` sub-path. This should be checked by the development team, since it could mean the call receives a non-200 response, which the servlet only logs.

## 3.1.8 Figure 3.1-4: Auth Service

File: `fig_3_1_4_auth_components.puml`

```plantuml
@startuml fig_3_1_4_auth_components
skinparam componentStyle rectangle
skinparam shadowing false
title Figure 3.1-4 Auth Service Components

package "auth.rest" {
  component "AuthCartRest\n/cart add, remove, PUT quantity" as Cart
  component "AuthUserActionsRest\n/useractions placeorder, login,\nlogout, isloggedin" as UA
  component "ReadyRest\n/ready/isready" as Ready
}
package "auth.security" {
  interface ISecurityProvider
  interface IKeyProvider
  interface ISessionIdGenerator
  component "ShaSecurityProvider\nSHA-512 token over blob" as Sha
  component "ConstantKeyProvider" as Key
  component "RandomSessionIdGenerator" as Rnd
  component "BCryptProvider" as Bc
}
package "auth.startup" {
  component "AuthStartup" as Startup
}
component "Registry Client" as RC
component "Persistence service" as Pers
component "Entities (SessionBlob, OrderItem, Order, User, Product)" as Ent

Sha ..|> ISecurityProvider
Key ..|> IKeyProvider
Rnd ..|> ISessionIdGenerator
Sha --> Key : salt
Cart --> Sha : secure
UA --> Sha : secure, validate
UA --> Bc : checkPassword
UA --> Rnd : new session id
Cart --> RC : LoadBalancedCRUDOperations
UA --> RC : LoadBalancedCRUDOperations
RC --> Pers : products, users,\norders, orderitems
Startup --> RC : register, tracing,\npreinitialize PERSISTENCE,\nREST read timeout 1750 ms
Cart ..> Ent
UA ..> Ent
@enduml
```

Auth keeps no server-side session state. It validates a `SessionBlob` by recomputing a SHA-512 token over the serialized blob, salted with the key from `ConstantKeyProvider`. Passwords are checked with BCrypt against the hash stored by Persistence.

## 3.1.9 Figure 3.1-5: Persistence Service

File: `fig_3_1_5_persistence_components.puml`

```plantuml
@startuml fig_3_1_5_persistence_components
skinparam componentStyle rectangle
skinparam shadowing false
title Figure 3.1-5 Persistence Service Components

package "persistence.rest" {
  component "CategoryEndpoint /categories" as EC
  component "ProductEndpoint /products" as EP
  component "UserEndpoint /users" as EU
  component "OrderEndpoint /orders" as EO
  component "OrderItemEndpoint /orderitems" as EOI
  component "DatabaseGenerationEndpoint /generatedb" as EG
  component "CacheManagerEndpoint /cache" as ECM
}
package "persistence.domain" {
  component "CategoryRepository" as RC
  component "ProductRepository" as RP
  component "UserRepository" as RU
  component "OrderRepository" as RO
  component "OrderItemRepository" as ROI
  component "PersistenceCategory" as XC
  component "PersistenceProduct" as XP
  component "PersistenceUser" as XU
  component "PersistenceOrder" as XO
  component "PersistenceOrderItem" as XOI
  component "LocalDateAttributeConverter" as CD
  component "LocalDateTimeAttributeConverter" as CDT
}
package "persistence.repository" {
  component "AbstractPersistenceRepository" as APR
  component "EMFManager" as EMF
  component "CacheManager" as CM
  component "DataGenerator" as DG
  component "DatabaseManagementEntity" as DME
}
package "persistence.daemons and servlet" {
  component "InitialDataGenerationDaemon" as Init
  component "IndexServlet /index" as Idx
}
database "Database" as db
component "AbstractCRUDEndpoint\n(Registry Client)" as ACE
component "Registry Client\nServiceLoadBalancer, RegistryClient" as RCL
component "Entities (base classes)" as Ent

EC --|> ACE
EP --|> ACE
EU --|> ACE
EO --|> ACE
EOI --|> ACE

EC --> RC
EP --> RP
EU --> RU
EO --> RO
EOI --> ROI
EC --> DG : maintenance check
EP --> DG
EU --> DG
EO --> DG
EOI --> DG

RC --|> APR
RP --|> APR
RU --|> APR
RO --|> APR
ROI --|> APR
APR --> EMF
EMF --> db : JPA
XC --|> Ent
XP --|> Ent
XU --|> Ent
XO --|> Ent
XOI --|> Ent
XC ..> CM : PostRemove
XP ..> CM
XU ..> CM
XO ..> CM
XOI ..> CM
XO ..> CD
XO ..> CDT

CM --> EMF : evict, reset
CM --> RCL : multicast to other instances
ECM --> CM
EG --> DG
EG --> CM
EG --> RCL : registry info
DG --> RC
DG --> RP
DG --> RU
DG --> RO
DG --> ROI
DG --> CM
DG --> DME
DG --> RCL : maintenance multicast
Init --> DG
Init --> RCL : register, tracing
@enduml
```

Persistence is the only component with write access to the database. Each JPA entity subclasses the matching DTO from the entities library, so one object serves as both the persistence entity and the REST payload type. When an entity is removed, a `@PostRemove` hook clears related local caches and asks the other Persistence instances to do the same. `DataGenerator` supports a global maintenance mode in which create and delete calls are rejected. During this mode the `generatedb/finished` endpoint reports not finished.

## 3.1.10 Figure 3.1-6: Image Provider Service

File: `fig_3_1_6_image_components.puml`

```plantuml
@startuml fig_3_1_6_image_components
skinparam componentStyle rectangle
skinparam shadowing false
title Figure 3.1-6 Image Provider Components

package "image.rest" {
  component "ImageProviderEndpoint /image" as EP
}
package "image" {
  component "ImageProvider (singleton IP)" as IP
  component "ImageDB" as DB
  component "ImageDBKey" as Key
  component "ImageScaler" as Scaler
  component "StoreImage" as SI
}
package "image.setup" {
  component "SetupController (singleton SETUP)" as SC
  component "ImageProviderStartup" as Startup
  component "CreatorFactory" as CF
  component "CreatorRunner" as CR
  component "ImageCreator" as IC
  component "ImageIDFactory (singleton ID)" as IdF
  component "CachingMode, CachingRule,\nStorageMode, StorageRule (enums)" as Cfg
}
package "image.storage" {
  interface IDataStorage
  component "DriveStorage" as Drive
  component "NoStorage" as NoSt
  component "StoreAll, StoreLargeImages\n(storage rules)" as SRules
}
package "image.cache" {
  interface IDataCache
  component "AbstractCache" as AC
  component "AbstractQueueCache" as AQ
  component "AbstractTreeCache" as AT
  component "FirstInFirstOut, LastInFirstOut,\nRandomReplacement" as Qc
  component "LeastFrequentlyUsed, LeastRecentlyUsed,\nMostRecentlyUsed" as Tc
  component "CacheAll (cache rule)" as CRule
}
package "image.cache.entry" {
  interface ICachable
  interface ICacheEntry
  component "AbstractEntry, SimpleEntry,\nCountedEntry, TimedEntry" as Ent
}
component "Registry Client" as RC
component "Persistence service" as Pers

EP --> IP : getProductImages, getWebImages
EP --> SC : regenerate, finished, state,\nsetCacheSize
IP --> DB
IP --> IDataStorage
IP --> Scaler
IP --> SI
IP --> IdF
IP ..> Key
DB ..> Key

Startup --> SC : startup, teardown
Startup --> RC : runAfterServiceIsAvailable(PERSISTENCE),\nregister
SC --> RC : load balanced REST
RC --> Pers : categories, products,\ngeneratedb/finished
SC --> CF
CF --> CR
CR --> IC
CR --> DB
CR --> IdF
CR --> SI
SC --> DB
SC --> IP : configureImageProvider
SC --> Drive
SC --> Qc
SC --> Tc
SC --> Cfg
SC --> SRules
SC --> CRule

IDataCache --|> IDataStorage
AC ..|> IDataCache
AQ --|> AC
AT --|> AC
Qc --|> AQ
Tc --|> AT
Drive ..|> IDataStorage
NoSt ..|> IDataStorage
AC --> NoSt : default when no storage
AC --> ICacheEntry
AC ..> CRule : Predicate
Drive ..> SRules : Predicate
Drive --> DB : image size lookup
Ent ..|> ICacheEntry
ICacheEntry --|> ICachable
SI ..|> ICachable
@enduml
```

The `StoreImage` PNG data is held as base64 bytes. The cache implementations are interchangeable and are chosen in `SetupController.setupStorage()` through `CachingMode` (`FIFO`, `LIFO`, `RR`, `LFU`, `LRU`, `MRU`, `NONE`). The default is `LFU`, with a cache size of 3 MiB. Images are persisted in the working directory `images` through `DriveStorage`.

## 3.1.11 Figure 3.1-7: Recommender Service

File: `fig_3_1_7_recommender_components.puml`

```plantuml
@startuml fig_3_1_7_recommender_components
skinparam componentStyle rectangle
skinparam shadowing false
title Figure 3.1-7 Recommender Components

package "recommender.rest" {
  component "RecommendEndpoint /recommend" as ER
  component "RecommendSingleEndpoint /recommendsingle" as ERS
  component "TrainEndpoint /train" as ET
}
package "recommender.servlet" {
  component "RecommenderStartup" as Startup
  component "RetrainDaemon" as Retrain
  component "TrainingSynchronizer (singleton)" as TS
  component "IndexServlet /index" as Idx
}
package "recommender.algorithm" {
  interface IRecommender
  component "RecommenderSelector (singleton)" as Sel
  component "AbstractRecommender" as AR
  component "OrderItemSet" as OIS
}
package "recommender.algorithm.impl" {
  component "SlopeOneRecommender" as SO
  component "PreprocessedSlopeOneRecommender" as PSO
  component "OrderBasedRecommender" as OB
  component "PopularityBasedRecommender\n(fallback)" as Pop
  component "DummyRecommender" as Dummy
  component "UseFallBackException" as UFB
}
component "Registry Client" as RC
component "Persistence service" as Pers
component "Other Recommender instances" as Peers

ER --> Sel
ERS --> Sel
ET --> TS
Sel ..|> IRecommender
AR ..|> IRecommender
Sel --> Pop : fallback instance
Sel --> SO : selectable via JNDI
Sel --> PSO
Sel --> OB
Sel --> UFB : catches
SO --|> AR
PSO --|> SO
OB --|> AR
Pop --|> AR
Dummy --|> AR
AR --> OIS
OB --> OIS
SO ..> UFB : throws
OB ..> UFB : throws

Startup --> RC : register after PERSISTENCE available
Startup --> TS : initial train
Startup --> Retrain : if recommenderLoopTime > 0
Retrain --> TS
TS --> Sel : train
TS --> RC : LoadBalancedCRUDOperations
RC --> Pers : orderitems, orders,\ngeneratedb/finished
RC --> Peers : multicast train/timestamp
@enduml
```

`RecommenderSelector` always trains the chosen algorithm and the popularity fallback together. If the chosen algorithm throws `UseFallBackException` or any other unexpected exception, it answers from the popularity recommender. It does not do this for `UnsupportedOperationException`, which signals an untrained model and is rethrown. `DummyRecommender` is not in the selector's algorithm map, so it is only used directly, for example in unit tests.

## 3.1.12 Figure 3.1-8: Registry Service

File: `fig_3_1_8_registry_components.puml`

```plantuml
@startuml fig_3_1_8_registry_components
skinparam componentStyle rectangle
skinparam shadowing false
title Figure 3.1-8 Registry Components

component "RegistryREST\n/services/{name}/{location} PUT, DELETE\n/services/{name} GET" as REST
component "Registry (singleton)\nserviceLocationMap, heartbeatMap" as Reg
component "HeartbeatInfo\nalive if last beat under 10 s" as HB
component "RegistryStartup\nscheduler 2.5 s" as Startup
component "IndexServlet /index" as Idx
component "Registry Client of each service" as Clients

Clients --> REST : register, unregister, lookup
REST --> Reg
Reg --> HB
Startup --> Reg : heartBeatCleanup
@enduml
```

## 3.1.13 Figure 3.1-9: Monitoring and Operations Utilities

File: `fig_3_1_9_utilities_components.puml`

```plantuml
@startuml fig_3_1_9_utilities_components
skinparam componentStyle rectangle
skinparam shadowing false
title Figure 3.1-9 Monitoring and Operations Utilities

package "kieker.probes" {
  component "AbstractOperationExecutionWithParameterAspect" as Aspect
  component "OperationExecutionWithParametersRecord" as Rec
  interface IPayloadCharacterization
}
package "kieker.rabbitmq (separate web application)" {
  component "LogReaderStartup" as LRS
  component "LogReaderDaemon" as LRD
  component "LogConsumer" as LC
  component "MemoryLogStorage" as Mem
  component "FileWriterDaemon" as FWD
  component "DisplayLogs /displaylogs" as DL
  component "Reset /reset" as Rst
  component "IndexServlet /index" as Idx
}
package "dockermemoryconfigurator" {
  component "Configurator" as Cfg
}
component "Kieker monitoring controller" as Kieker
queue "RabbitMQ queue kieker" as Q
component "Entities (ImageSize, SessionBlob)" as Ent
file "Log files in webapps/logs" as Files
file "/proc/meminfo and cgroup limit" as Proc
file "setenv.sh" as Setenv

Aspect --> Kieker : newMonitoringRecord
Aspect --> Rec
Aspect ..> Ent : parameter summaries
Rec ..|> IPayloadCharacterization
LRS --> LRD : schedule after 10 s
LRS --> FWD : schedule after 10 s
LRD --> Q : AMQP read
LRD --> LC
LC --> Mem
FWD --> Mem
FWD --> Files
DL --> Mem
Rst --> Mem
Rst --> FWD : stop and restart
Rst --> Files : delete
Cfg --> Proc : read
Cfg --> Setenv : write
@enduml
```

## 3.1.14 Service Interface Summary

All service endpoints are JSON REST resources under the context path equal to the service name. Clients append the application path `rest` (`RESTClient.DEFAULT_REST_APPLICATION`). The WebUI servlets are served directly under its context path.

| Service | Resource path | Operations |
|---|---|---|
| Registry | `services/{name}/{location}` | PUT register (201 if new, else 200), DELETE unregister |
| Registry | `services/{name}` | GET locations |
| Auth | `cart/add/{pid}`, `cart/remove/{pid}` | POST |
| Auth | `cart/{pid}?quantity=` | PUT |
| Auth | `useractions/placeorder`, `login`, `logout`, `isloggedin` | POST |
| Auth, WebUI | `ready/isready` | GET |
| Image | `image/getProductImages`, `image/getWebImages`, `image/setCacheSize` | POST |
| Image | `image/regenerateImages`, `image/finished`, `image/state` | GET |
| Persistence | `categories`, `products`, `users`, `orders`, `orderitems` | Inherited CRUD: POST, GET (one and list), PUT, DELETE |
| Persistence | `products/category/{id}`, `products/count/{id}` | GET |
| Persistence | `orders/user/{id}` | GET |
| Persistence | `orderitems/product/{id}`, `orderitems/order/{id}` | GET |
| Persistence | `users/name/{name}` | GET |
| Persistence | `generatedb` (query: categories, products, users, orders) | GET start generation |
| Persistence | `generatedb/finished`, `generatedb/maintenance` | GET; POST for maintenance |
| Persistence | `cache/class/{class}`, `cache/cache`, `cache/emf` | DELETE |
| Recommender | `recommend?uid=`, `recommendsingle?uid=` | POST |
| Recommender | `train`, `train/timestamp`, `train/isready` | GET |

The Persistence maintenance mode (503 on `generatedb` while active) and the Recommender timestamp synchronization are inter-instance coordination mechanisms. Both use `ServiceLoadBalancer.multicastRESTToOtherServiceInstances` or `multicastRESTOperation` and need peer instances to be registered in the Registry.

## 3.1.15 Startup Dependencies Visible in the Diagrams

The startup sequence matters for operations and is the same in each service listener. First the Jaeger tracer is registered. Then the load balancers are pre-initialised for the services the module calls. After that the service registers with the Registry, which starts its heartbeat and load balancer refresh. Three services delay registration:

- **Persistence** waits until the database accepts connections. It generates sample data if the database is empty (5 categories, 100 products per category, 100 users, up to 5 orders per user), and only then registers.
- **Image Provider** waits until Persistence is registered. It then builds its image store and registers.
- **Recommender** waits until Persistence is registered. It then runs an initial training and registers.

The WebUI and Auth register immediately. The Image and Recommender services also poll `generatedb/finished` with back-off waits until the database is populated.

## 3.1.16 Validation Notes for the Development Team

The following points are worth checking against the running system:

1. Confirm the `rest` application path and the servlet-filter registration of `TrackingFilter` in the `web.xml` or `Application` classes, which were not supplied.
2. Confirm that the `train/async` call in `DataBaseActionServlet` matches an existing endpoint, as noted in 3.1.7.
3. Confirm how the Kieker probes are woven and how their records reach RabbitMQ, since the aspect is abstract and the writer configuration is not part of the supplied code.
4. Confirm that the `javax.servlet` usage in the Kieker RabbitMQ module is intentional, since the other modules use `jakarta.servlet`.
5. Review the hard-coded session-signing key in `ConstantKeyProvider`, the non-cryptographic `java.util.Random` in `RandomSessionIdGenerator`, and the trust-all TLS settings in `RESTClient` when `USE_HTTPS=true`. These are implementation facts that bear on security assessment, and they are recorded here only as observations of the code.

% 4 — Components
## 4. Components

This section decomposes each container of the TeaStore system into its internal components, using the packages and classes found in the source code. The containers are the six runtime services (Registry, Persistence, Auth, Image, Recommender and WebUI), two shared libraries (Entities and Registry Client), and the supporting utilities (Kieker probes, the Kieker RabbitMQ log collector, the Docker memory configurator). The Cypress end-to-end tests and the Locust load generator are also covered.

Each table lists a component, its responsibility, and its interactions. In the Interactions column, entries are separated by semicolons and name the classes that a component calls, extends, implements or is called by, as evident from imports and method calls. No diagram is included in this section.

Two conventions apply. Test classes are summarised in a final row of each service table, except where a test class is itself a deployable listener. The WebUI forwards to JSP pages under `WEB-INF/pages` (for example `index.jsp` and `cart.jsp`). These pages were not part of the analysed source and are therefore not listed as components.

### 4.1 Entities Library (tools.descartes.teastore.entities)

This library holds the data transfer objects shared by all services. They are plain classes with copy constructors, and equality is based on identifiers. The persistence service subclasses them for JPA.

| Component | Responsibility | Interactions |
|---|---|---|
| Category | Product category with id, name and description. | Extended by PersistenceCategory; used by CategoryEndpoint, WebUI servlets and SetupController of the Image service |
| Product | Product with id, category id, name, description and list price in cents. | Extended by PersistenceProduct; used by ProductEndpoint, AuthCartRest, CartServlet, ProductServlet and LoadBalancedImageOperations |
| User | User with id, user name, password hash, real name and email. | Extended by PersistenceUser; used by UserEndpoint, AuthUserActionsRest and ProfileServlet |
| Order | Order with user id, ISO time string, total price, address fields and credit card data. | Extended by PersistenceOrder; used by OrderEndpoint, AuthUserActionsRest, SessionBlob and AbstractRecommender |
| OrderItem | Order line with product id, order id, quantity and unit price. | Extended by PersistenceOrderItem; used by OrderItemEndpoint, AuthCartRest, SessionBlob and the recommender algorithms |
| ImageSize | Width and height value object with validation and parsing of strings of the form "WxH". | Used by ImageSizePreset, ImageProvider, ImageScaler, StoreImage, ImageDB and LoadBalancedImageOperations |
| ImageSizePreset | Enumeration of named image sizes (ICON, PORTRAIT, LOGO, MAIN_IMAGE, PREVIEW, RECOMMENDATION, FULL, ERROR, INDEX) and the standard size FULL. | Used by WebUI servlets, ImageProvider, CreatorFactory, StoreLargeImages and LoadBalancedImageOperations |
| SessionBlob | Session transfer object carrying user id, session id, token, current order, cart items and message. | Created and secured by ShaSecurityProvider; handled by AuthCartRest, AuthUserActionsRest and LoadBalancedStoreOperations; serialised into a cookie by AbstractUIServlet |
| InterfaceTests | Empty test placeholder. | None |

### 4.2 Registry Client Library (tools.descartes.teastore.registryclient)

This library gives every service registration, heartbeat, client-side load balancing, REST access, and Kieker and OpenTracing propagation. Auth, Image, Persistence, Recommender and WebUI depend on it.

| Component | Responsibility | Interactions |
|---|---|---|
| Service | Enumeration of the five service names (PERSISTENCE, RECOMMENDER, AUTH, WEBUI, IMAGE). | Used by RegistryClient, ServiceLoadBalancer, the startup listeners and all load-balanced operations |
| RegistryClient | Singleton that reads JNDI settings (useHostIP, hostName, servicePort, registryURL), registers and unregisters the service, lists servers per service, and schedules heartbeat, load balancer update and availability tasks. | Schedules RegistryClientHeartbeatDaemon, LoadBalancerUpdaterDaemon and StartupCallbackTask; calls the Registry REST API; used by all startup listeners, ServiceLoadBalancer and StatusServlet |
| RegistryClientHeartbeatDaemon | Periodically re-registers the local service instance, which acts as the heartbeat. | Calls RegistryClient.registerOnce |
| StartupCallback | Callback interface for work to run once a required service is available. | Implemented by ImageProviderStartup, RetrainDaemon and lambdas in RecommenderStartup |
| StartupCallbackTask | Polls the registry every second until the requested service has instances, then runs the callback. | Calls RegistryClient.getServersForService and StartupCallback |
| ServiceLoadBalancer | Per-service client-side load balancer built on Netflix Ribbon. Provides load-balanced calls, multicast calls and multicast to other instances of the own service. | Uses RegistryClient, EndpointClientCollection, ServiceLoadBalancerResult, RESTClient and LoadBalancerTimeoutException; used by all load-balanced operations, CacheManager, DataGenerator, SetupController and TrainingSynchronizer |
| EndpointClientCollection | Maps each known server to a RESTClient for one endpoint. | Created and updated by ServiceLoadBalancer; creates RESTClient |
| ServiceLoadBalancerResult | Wraps a REST result with a status code, converting NotFoundException and TimeoutException into status codes. | Created by ServiceLoadBalancer |
| LoadBalancerUpdaterDaemon | Periodic task that refreshes load balancers from the registry. | Calls ServiceLoadBalancer.updateLoadBalancersForKnownServicesUsingRegistry; scheduled by RegistryClient |
| LoadBalancerTimeoutException | Runtime exception carrying the target service of a timeout. | Thrown by ServiceLoadBalancer and RestUtil; caught in AbstractUIServlet and the Auth REST classes |
| RESTClient | Jersey client wrapper with global connect and read timeouts, optional HTTPS with a trust-all context (USE_HTTPS), and typed list support. | Created by EndpointClientCollection; used by NonBalancedCRUDOperations; timeouts set by AuthStartup and RecommenderStartup |
| AbstractCRUDEndpoint | Generic JAX-RS base class offering create, find by id, list, update and delete. Subclasses supply the persistence calls. | Extended by CategoryEndpoint, OrderEndpoint, OrderItemEndpoint, ProductEndpoint and UserEndpoint |
| NotFoundException | Runtime exception for HTTP 404. | Thrown by NonBalancedCRUDOperations, ServiceLoadBalancer and RestUtil; handled by AbstractUIServlet |
| TimeoutException | Runtime exception for HTTP 408. | Thrown by NonBalancedCRUDOperations and ServiceLoadBalancerResult |
| HttpWrapper | Builds a JSON request and injects OpenTracing headers and the Kieker trace header (KiekerTracingInfo). | Calls Tracing.inject and the Kieker registries; used by all REST operation classes |
| ResponseWrapper | Reads the Kieker trace header from responses and restores the thread-local trace, EOI, ESS and session id. | Uses the Kieker registries; used with HttpWrapper |
| TrackingFilter | Servlet filter that extracts the OpenTracing span and Kieker trace context from incoming requests. It skips webui requests and adds the trace header to the response. | Uses Tracing, CharResponseWrapper and the Kieker registries |
| CharResponseWrapper | Response wrapper that buffers output so the filter can add headers. | Used by TrackingFilter |
| RestUtil | Helpers that read entities from responses and throw NotFoundException or LoadBalancerTimeoutException. | Used by LoadBalancedStoreOperations |
| LoadBalancedCRUDOperations | Load-balanced create, update, delete and get operations for entities. | Uses ServiceLoadBalancer and NonBalancedCRUDOperations; used by Auth and WebUI classes and TrainingSynchronizer |
| NonBalancedCRUDOperations | CRUD calls against a single RESTClient, with mapping of 404 and 408 to exceptions. | Uses HttpWrapper, ResponseWrapper and RESTClient |
| LoadBalancedImageOperations | Fetches product and web images from the Image service and triggers image regeneration. | Uses ServiceLoadBalancer, HttpWrapper and ResponseWrapper; used by WebUI servlets |
| LoadBalancedRecommenderOperations | Requests product recommendations for a cart and user. | Uses ServiceLoadBalancer; used by CartServlet and ProductServlet |
| LoadBalancedStoreOperations | Calls the Auth service for login, logout, login check, place order and the cart operations. | Uses ServiceLoadBalancer and RestUtil; used by WebUI servlets |
| Tracing | Creates the Jaeger tracer with B3 propagation, injects spans into outgoing requests and extracts spans from incoming ones. | Used by the startup listeners, HttpWrapper and TrackingFilter |

### 4.3 Registry Service (tools.descartes.teastore.registry)

The registry is the service directory. It stores service locations and removes instances whose heartbeat has expired.

| Component | Responsibility | Interactions |
|---|---|---|
| Registry | Singleton that stores service locations, registers and unregisters instances, and removes instances that fail the heartbeat. | Used by RegistryREST and RegistryStartup; uses HeartbeatInfo |
| HeartbeatInfo | Records the last heartbeat time; an instance is alive for 10 seconds after it. | Used by Registry |
| RegistryREST | REST endpoint "services": PUT register, DELETE unregister and GET instances by name. | Calls Registry; called by RegistryClient |
| RegistryStartup | Listener that runs the heartbeat cleanup every 2.5 seconds and stops it on shutdown. | Calls Registry.heartBeatCleanup |
| IndexServlet | Status page at /index. | None |

### 4.4 Persistence Service (tools.descartes.teastore.persistence)

This service owns the relational data and performs CRUD, cache invalidation and test-data generation. It uses JPA with EclipseLink and runs against MySQL/MariaDB or an in-memory HSQLDB.

| Component | Responsibility | Interactions |
|---|---|---|
| InitialDataGenerationDaemon | Startup listener that waits for the database, generates the small data set when empty, and registers the service. | Uses DataGenerator, Tracing and RegistryClient |
| LocalDateAttributeConverter | JPA converter between LocalDate and SQL Date. | Applied automatically by JPA |
| LocalDateTimeAttributeConverter | JPA converter between LocalDateTime and Timestamp. | Applied automatically by JPA |
| PersistenceCategory | JPA entity for categories; holds the list of products and clears caches after removal. | Extends Category; uses CacheManager; referenced by ProductRepository |
| PersistenceProduct | JPA entity for products with category link and order items. | Extends Product; uses CacheManager |
| PersistenceUser | JPA entity for users; deletes the user's orders and items before removal. | Extends User; uses UserRepository and CacheManager |
| PersistenceOrder | JPA entity for orders with ISO date conversion; deletes its items before removal. | Extends Order; uses OrderRepository and CacheManager |
| PersistenceOrderItem | JPA entity for order lines linked to product and order. | Extends OrderItem; uses CacheManager |
| CategoryRepository | Singleton repository for categories. | Extends AbstractPersistenceRepository; used by CategoryEndpoint, DataGenerator and CacheManager |
| ProductRepository | Repository with product listing and counting per category. | Extends AbstractPersistenceRepository; used by ProductEndpoint and DataGenerator |
| UserRepository | Repository that rejects duplicate user names and supports lookup by name. | Extends AbstractPersistenceRepository; used by UserEndpoint and DataGenerator |
| OrderRepository | Repository with listing of orders per user. | Extends AbstractPersistenceRepository; used by OrderEndpoint and DataGenerator |
| OrderItemRepository | Repository with listing of items per product and per order. | Extends AbstractPersistenceRepository; used by OrderItemEndpoint and DataGenerator |
| AbstractPersistenceRepository | Generic base class for entity manager handling, find, list with paging, and remove. | Uses EMFManager; extended by all repositories |
| EMFManager | Creates and resets the EntityManagerFactory from JNDI settings (inMemoryDB, databaseHost, databasePort). | Used by AbstractPersistenceRepository and CacheManager |
| CacheManager | Clears local JPA caches and entity manager factories, and propagates clears to other instances. | Uses ServiceLoadBalancer and the repositories; called by entities and DataGenerator |
| DatabaseManagementEntity | JPA entity holding the "generation finished" flag. | Used by DataGenerator |
| DataGenerator | Singleton that generates categories, products, users, orders and items, resets the schema, and manages maintenance mode and the finished flag. | Uses all repositories, CacheManager, ServiceLoadBalancer and BCrypt |
| CacheManagerEndpoint | REST endpoint "cache" to clear class caches, all caches or the entity manager factory. | Calls CacheManager |
| CategoryEndpoint | REST endpoint "categories". | Extends AbstractCRUDEndpoint; uses CategoryRepository and DataGenerator |
| ProductEndpoint | REST endpoint "products" with listing by category and counting. | Extends AbstractCRUDEndpoint; uses ProductRepository |
| UserEndpoint | REST endpoint "users" with lookup by name. | Extends AbstractCRUDEndpoint; uses UserRepository |
| OrderEndpoint | REST endpoint "orders" with listing by user. | Extends AbstractCRUDEndpoint; uses OrderRepository |
| OrderItemEndpoint | REST endpoint "orderitems" with listing by product and by order. | Extends AbstractCRUDEndpoint; uses OrderItemRepository |
| DatabaseGenerationEndpoint | REST endpoint "generatedb" to regenerate the database, report completion, and set or read maintenance mode. | Uses DataGenerator, CacheManager and RegistryClient |
| IndexServlet | Status page at /index. | None |
| Tests | EMFManagerInitializer, DataGeneratorTest, RepositoryTest and RegistrationDaemon (a test listener that registers the service). | Use the repositories, DataGenerator and RegistryClient |

### 4.5 Auth Service (tools.descartes.teastore.auth)

This service manages sessions and carts statelessly. State is carried in a signed SessionBlob rather than stored on the server.

| Component | Responsibility | Interactions |
|---|---|---|
| AuthUserActionsRest | REST endpoint "useractions" with login, logout, isloggedin and placeorder. | Uses BCryptProvider, RandomSessionIdGenerator, ShaSecurityProvider and LoadBalancedCRUDOperations toward Persistence |
| AuthCartRest | REST endpoint "cart" to add, remove and update cart items. | Uses ShaSecurityProvider and LoadBalancedCRUDOperations |
| ReadyRest | Readiness probe "ready/isready". | None |
| ISecurityProvider | Contract to secure and validate a SessionBlob. | Implemented by ShaSecurityProvider |
| ShaSecurityProvider | Signs a blob with a SHA-512 token over its JSON form, salted with the key provider, and validates it. | Implements ISecurityProvider; uses ConstantKeyProvider and Jackson |
| IKeyProvider | Contract for the signing key. | Implemented by ConstantKeyProvider |
| ConstantKeyProvider | Returns a fixed key. | Used by ShaSecurityProvider |
| ISessionIdGenerator | Contract for session id generation. | Implemented by RandomSessionIdGenerator |
| RandomSessionIdGenerator | Generates a session id from a random integer. | Used by AuthUserActionsRest |
| BCryptProvider | Password verification with jBCrypt. | Used by AuthUserActionsRest |
| AuthStartup | Startup listener that sets the tracer and timeout, pre-initialises the Persistence load balancer, and registers the service. | Uses Tracing, RESTClient, ServiceLoadBalancer and RegistryClient |
| Tests | ConstantKeyProviderTest and ShaSecurityProviderTest. | Use the security classes |

### 4.6 Image Service (tools.descartes.teastore.image)

This service provides product and web images. Images are generated at startup, scaled on demand, stored on disk and held in a configurable in-memory cache.

| Component | Responsibility | Interactions |
|---|---|---|
| ImageProviderEndpoint | REST endpoint "image" to get product and web images, regenerate images, report state and completion, and set the cache size. | Uses ImageProvider and SetupController |
| ImageProvider | Enumeration singleton that resolves an image for a key and size, scaling and registering a new variant when needed and falling back to the "notFound" image. | Uses ImageDB, IDataStorage, ImageScaler, StoreImage and ImageIDFactory |
| ImageDB | Thread-safe mapping from product id or web image name and size to image id. | Used by ImageProvider, SetupController, DriveStorage and CreatorRunner |
| ImageDBKey | Key that is either a product id or a web image name. | Used by ImageDB and ImageProvider |
| ImageScaler | Scales images with bicubic interpolation. | Used by ImageProvider |
| StoreImage | Cacheable PNG image kept as Base64, convertible to a data URI string. | Implements ICachable; used by ImageProvider, storage and cache classes |
| SetupController | Enumeration singleton that runs startup: working directory, detecting resource images, fetching categories and products from Persistence, parallel generation, cache and storage setup, and reconfiguration. | Uses ServiceLoadBalancer, ImageDB, ImageProvider, CreatorFactory, DriveStorage, the cache classes and RegistryClient |
| ImageProviderStartup | Startup listener that waits for Persistence, starts SetupController, registers the service, and tears down on shutdown. | Uses RegistryClient, SetupController and Tracing |
| CreatorFactory | Prepares the product and category lists and creates generation tasks. | Creates CreatorRunner |
| CreatorRunner | Task that generates one image and writes it to disk. | Uses ImageCreator, ImageIDFactory, ImageDB and StoreImage |
| ImageCreator | Draws random shapes and text, optionally with a category image. | Used by CreatorRunner |
| ImageIDFactory | Atomic image id generator. | Used by CreatorRunner, ImageProvider and SetupController |
| CachingMode | Enumeration of cache strategies (FIFO, LIFO, RR, LFU, LRU, MRU, NONE) with default LFU. | Used by SetupController |
| CachingRule | Enumeration of cache rules (ALL). | Used by SetupController |
| StorageMode | Enumeration of storage modes (DRIVE). | Used by SetupController |
| StorageRule | Enumeration of storage rules (ALL, FULL_SIZE_IMG). | Used by SetupController |
| IDataStorage | Storage contract: exists, load, save, storable, delete. | Implemented by DriveStorage, NoStorage and IDataCache |
| DriveStorage | File system storage with per-id read/write locks. | Implements IDataStorage; uses ImageDB and a storage rule |
| NoStorage | Storage that persists nothing. | Default when a cache has no backing storage |
| StoreAll | Storage rule that accepts everything. | Used by SetupController |
| StoreLargeImages | Storage rule that accepts only full-size images. | Uses ImageSizePreset |
| ICachable | Contract for objects with an id and byte size. | Implemented by StoreImage and ICacheEntry |
| ICacheEntry | Cache entry contract with usage notification and data access. | Extends ICachable; implemented by AbstractEntry |
| AbstractEntry | Base cache entry wrapping the data. | Extended by SimpleEntry, CountedEntry and TimedEntry |
| SimpleEntry | Entry without usage tracking. | Used by the queue caches |
| CountedEntry | Entry with a use counter. | Used by LeastFrequentlyUsed |
| TimedEntry | Entry with a last-use timestamp. | Used by LeastRecentlyUsed and MostRecentlyUsed |
| CacheAll | Cache rule that accepts everything. | Used by the cache constructors and SetupController |
| IDataCache | Cache contract, extending the storage contract with size management; default size 3 MiB. | Extends IDataStorage |
| AbstractCache | Size-bounded cache with read/write locking in front of a backing storage. | Implements IDataCache; uses IDataStorage and NoStorage |
| AbstractQueueCache | Cache based on a linked list. | Extends AbstractCache; extended by FirstInFirstOut, LastInFirstOut and RandomReplacement |
| AbstractTreeCache | Cache based on an ordered tree set. | Extends AbstractCache; extended by LeastFrequentlyUsed, LeastRecentlyUsed and MostRecentlyUsed |
| FirstInFirstOut | Evicts the oldest entry. | Extends AbstractQueueCache |
| LastInFirstOut | Evicts the newest entry. | Extends AbstractQueueCache |
| RandomReplacement | Evicts a random entry, with optional seed. | Extends AbstractQueueCache |
| LeastFrequentlyUsed | Evicts the least frequently used entry. | Extends AbstractTreeCache; uses CountedEntry |
| LeastRecentlyUsed | Evicts the least recently used entry. | Extends AbstractTreeCache; uses TimedEntry |
| MostRecentlyUsed | Evicts the most recently used entry. | Extends AbstractTreeCache; uses TimedEntry |
| Tests | Entry tests (TestAbstractEntry, TestCountedEntry, TestSimpleEntry, TestTimedEntry, AbstractEntryWrapper), TestCacheAll, the cache tests (AbstractCacheTestInit, AbstractCacheWrapper, DummyData, DummyEntry, TestAbstractCache and one test per strategy), TestStoreAll, TestStoreLargeImages, TestDriveStorage (empty), TestNoStorage, TestImageDB, TestImageDBKey, TestImageProvider (empty), TestImageScaler and TestStoreImage. | Use JUnit and Mockito against the classes above |

### 4.7 Recommender Service (tools.descartes.teastore.recommender)

This service computes product recommendations from historical orders and retrains periodically.

| Component | Responsibility | Interactions |
|---|---|---|
| RecommendEndpoint | REST endpoint "recommend" taking a cart and an optional user id. | Calls RecommenderSelector |
| RecommendSingleEndpoint | REST endpoint "recommendsingle" for a single item. | Calls RecommenderSelector |
| TrainEndpoint | REST endpoint "train" that retrains and exposes the data time stamp and readiness (paths timestamp and isready). | Uses TrainingSynchronizer |
| IRecommender | Contract with train and recommendProducts. | Implemented by AbstractRecommender and RecommenderSelector |
| RecommenderSelector | Singleton facade that picks the algorithm from JNDI (recommenderAlgorithm, default SlopeOne) and falls back to PopularityBasedRecommender on failure. | Implements IRecommender; uses the algorithm classes and UseFallBackException |
| AbstractRecommender | Builds the user buying matrix, order item sets and product set from training data, and ranks the results (maximum 10). | Implements IRecommender; uses OrderItemSet; extended by all algorithms |
| OrderItemSet | Holds the products and quantities of one order. | Used by AbstractRecommender and OrderBasedRecommender |
| DummyRecommender | Test algorithm that always recommends product -1. | Extends AbstractRecommender |
| PopularityBasedRecommender | Ranks products by total purchased quantity. | Extends AbstractRecommender; the fallback |
| OrderBasedRecommender | Recommends products bought together with the cart items. | Extends AbstractRecommender; may throw UseFallBackException |
| SlopeOneRecommender | Collaborative filtering with the Slope One method. | Extends AbstractRecommender; may throw UseFallBackException |
| PreprocessedSlopeOneRecommender | Slope One with predicted ratings computed during training. | Extends SlopeOneRecommender |
| UseFallBackException | Signals that the fallback recommender should be used. | Thrown by algorithms; caught by RecommenderSelector |
| TrainingSynchronizer | Singleton that loads order items and orders from Persistence, filters them to a common time stamp, trains, and tracks readiness. | Uses LoadBalancedCRUDOperations, ServiceLoadBalancer and RecommenderSelector |
| RecommenderStartup | Startup listener that sets the tracer, initial training and registration, and optional periodic retraining from JNDI (recommenderLoopTime). | Uses RegistryClient, TrainingSynchronizer and RetrainDaemon |
| RetrainDaemon | Daemon thread that retrains after Persistence is available. | Uses RegistryClient and TrainingSynchronizer |
| IndexServlet | Status page at /index. | None |
| Tests | AbstractRecommenderTest, AbstractRecommenderFunctionalityTest and one test per algorithm (DummyRecommenderTest, OrderBasedRecommenderTest, PopularityBasedRecommenderTest, SlopeOneRecommenderTest, PreprocessedSlopeOneRecommenderTest). | Use the algorithm classes |

### 4.8 WebUI Service (tools.descartes.teastore.webui)

This service renders the web front end. Servlets gather data from the other services and forward to JSP pages. Session data is kept in the sessionBlob cookie.

| Component | Responsibility | Interactions |
|---|---|---|
| AbstractUIServlet | Base servlet for cookie and session blob handling, redirects, flash messages, and rendering of timeout, not-found and error pages. | Extended by all servlets; uses Jackson, LoadBalancerTimeoutException and NotFoundException |
| IndexServlet | Home page. | Uses LoadBalancedCRUDOperations, LoadBalancedImageOperations and LoadBalancedStoreOperations |
| CategoryServlet | Paged product listing per category, with page size selection. | Uses LoadBalancedCRUDOperations, ServiceLoadBalancer and LoadBalancedImageOperations |
| ProductServlet | Product detail with recommendations. | Uses LoadBalancedCRUDOperations, LoadBalancedRecommenderOperations, LoadBalancedImageOperations and ELHelperUtils |
| CartServlet | Cart page with recommendations. | Uses LoadBalancedCRUDOperations, LoadBalancedRecommenderOperations and LoadBalancedImageOperations |
| CartActionServlet | Cart actions: add, remove, update quantities, checkout and confirm order. | Uses LoadBalancedStoreOperations |
| OrderServlet | Order form page. | Uses LoadBalancedCRUDOperations and LoadBalancedStoreOperations |
| LoginServlet | Login page. | Uses LoadBalancedStoreOperations |
| LoginActionServlet | Handles login and logout. | Uses LoadBalancedStoreOperations |
| ProfileServlet | User profile and order history. | Uses LoadBalancedCRUDOperations and ELHelperUtils |
| AboutUsServlet | About page with portrait images. | Uses LoadBalancedImageOperations |
| StatusServlet | Shows registered instances and readiness of database, images and recommender. | Uses RegistryClient and ServiceLoadBalancer |
| DataBaseServlet | Database regeneration form. | Uses LoadBalancedImageOperations |
| DataBaseActionServlet | Regenerates the database, images and recommender training. | Uses ServiceLoadBalancer and LoadBalancedImageOperations. It calls the recommender path train/async, which TrainEndpoint does not define |
| ErrorServlet | Error page for container errors. | Uses LoadBalancedCRUDOperations and LoadBalancedImageOperations |
| ELHelperUtils | Formatting of dates and prices for JSP expression language. | Used by ProductServlet and ProfileServlet |
| ReadyRest | Readiness probe "ready/isready". | None |
| WebuiStartup | Startup listener that sets the tracer, pre-initialises the load balancers and registers the service. | Uses Tracing, ServiceLoadBalancer and RegistryClient |
| Static web assets | Bootstrap CSS and JavaScript, teastore.css, autoRefreshScript.js (page auto refresh) and resizingscript.js (layout resizing). | Used by the JSP pages |

### 4.9 Kieker Probes Utility (tools.descartes.teastore.kieker.probes)

| Component | Responsibility | Interactions |
|---|---|---|
| AbstractOperationExecutionWithParameterAspect | AspectJ aspect that records operation executions, optionally with parameters and return values when LOG_PARAMETERS is true. | Uses Kieker controllers and registries, SessionBlob and ImageSize; creates monitoring records |
| OperationExecutionWithParametersRecord | Kieker record extended with parameter and return data. | Extends OperationExecutionRecord; implements IPayloadCharacterization |
| IPayloadCharacterization | Contract for records with parameter and return data. | Implemented by OperationExecutionWithParametersRecord |

### 4.10 Kieker RabbitMQ Utility (tools.descartes.teastore.kieker.rabbitmq)

This web application uses the older javax servlet namespace, unlike the services.

| Component | Responsibility | Interactions |
|---|---|---|
| LogReaderStartup | Listener that starts the log reader and file writer tasks. | Schedules LogReaderDaemon and FileWriterDaemon |
| LogReaderDaemon | Reads Kieker records from the RabbitMQ queue "kieker". | Uses the Kieker analysis API and LogConsumer |
| LogConsumer | Kieker filter that stores records. | Calls MemoryLogStorage |
| MemoryLogStorage | In-memory queue of records. | Used by LogConsumer, DisplayLogs, FileWriterDaemon and Reset |
| FileWriterDaemon | Writes stored records to log files every 5 seconds. | Uses MemoryLogStorage and the Kieker FileWriter |
| DisplayLogs | Servlet that prints records in memory. | Reads MemoryLogStorage |
| Reset | Servlet that clears memory and log files. | Uses LogReaderStartup and MemoryLogStorage |
| IndexServlet | HTML index with links to the log views. | None |

### 4.11 Docker Memory Configurator and Test Tools

| Component | Responsibility | Interactions |
|---|---|---|
| Configurator | Command-line tool that reads host and cgroup memory and writes a Tomcat setenv.sh with a heap limit (default 80 percent). | Reads /proc/meminfo and the cgroup file |
| Cypress specs | End-to-end tests auth.js, categories.js, navigation.js and shopping_cart.js. | Drive the WebUI over HTTP |
| Cypress support | commands.js (login command), index.js and plugins/index.js. | Used by the specs |
| locustfile.py | Locust user behaviour (browse, login, buy, profile, logout) for load testing. | Calls WebUI paths such as /login, /category, /product, /cartAction and /loginAction |