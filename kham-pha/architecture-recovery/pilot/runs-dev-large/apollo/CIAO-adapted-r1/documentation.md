% 3.1 — Architecture Overview – Component Diagram
# 3.1 Architecture Overview – Component Diagram

## 3.1.1 Purpose of this section

This section gives the structural overview of the Apollo configuration management platform as it exists in the supplied source tree. It shows which deployable units and shared libraries exist, which components each contains, and how they depend on one another and on external systems. Every element was derived from the supplied source files, either from package structure, class declarations, constructor injection, Spring annotations, or import statements. Where a relationship is inferred rather than directly visible in the code, the text says so. The section is written so that a developer who knows the codebase can check each box and arrow against the source.

## 3.1.2 Notation and method

The diagrams use PlantUML component notation. A solid arrow means a compile-time or constructor-injection dependency visible in the supplied code. A dashed arrow means a runtime-only relationship, such as an HTTP call, a database access, or a dependency inferred from Spring conditional wiring. Names are plain ASCII to keep the diagrams portable. Package names are abbreviated by dropping the common prefix `com.ctrip.framework.apollo`.

Several artifacts are referenced by the code but are not part of the supplied source set. They appear in the diagrams as external. They are `apollo-core` (for example `ConfigConsts`, `ApolloConfig`, `ServiceDTO`, `StringUtils`, `ApolloThreadFactory`), the Foundation library (`Foundation`), the Tracer library (`Tracer`, `Transaction`), the generated OpenAPI interfaces and models (`openapi.api.*` and `openapi.model.*`), and the Apollo client SDK (`Config`, `ConfigService`). The SQL scripts, the portal static UI resources (for example `static/login.html`), and the properties files (`adminservice.properties`, `configservice.properties`, `portal.properties`) are also referenced but not supplied.

## 3.1.3 Module inventory

The repository contains the following Maven-style modules. The "Evidence of dependencies" column lists dependencies visible from imports in the supplied files.

| Module | Kind | Responsibility | Evidence of dependencies |
|---|---|---|---|
| apollo-adminservice | Deployable Spring Boot application | Administration REST API over the ConfigDB (apps, clusters, namespaces, items, releases, gray release branches, locks, instances, access keys, server config). Writes release messages. | apollo-biz, apollo-common, apollo-core |
| apollo-configservice | Deployable Spring Boot application, containing two package roots (`configservice` and `metaservice`) | Client-facing config delivery (query, config files, long-polling notifications), access-key authentication, instance audit, service discovery endpoints (meta service), optional embedded Eureka server. | apollo-biz, apollo-common, apollo-core, Eureka and Spring Cloud APIs |
| apollo-portal | Deployable Spring Boot application, containing two package roots (`portal` and `openapi`) | Web portal back end, role-based permission model, OpenAPI for third-party consumers and user tokens, orchestration of calls to Admin Services per environment, notifications (email, webhook, MQ hook). | apollo-common, apollo-audit-annotation, apollo-audit-api, apollo-audit-impl (classes), apollo-core |
| apollo-assembly | Deployable launcher | Starts Config Service, Admin Service and Portal in one JVM as sibling Spring contexts sharing a parent context. | apollo-configservice, apollo-adminservice, apollo-portal, apollo-audit-spring-boot-starter |
| apollo-biz | Shared library | Business services, JPA entities and repositories for ConfigDB, release-message bus, gray-release rule cache, database service registry and discovery, refreshable DB-backed configuration. | apollo-common, apollo-audit-annotation, apollo-core, Foundation, Tracer |
| apollo-common | Shared library | Cross-cutting infrastructure: base entity, DTOs, exceptions, exception handler, JSON converters, web MVC configuration, refreshable config base, profile conditions, SQL initializer, utilities. | apollo-audit-annotation, apollo-audit-api, apollo-core, Foundation, Tracer |
| apollo-audit-annotation | Library | Annotations `ApolloAuditLog`, `ApolloAuditLogDataInfluence`, `ApolloAuditLogDataInfluenceTable`, `ApolloAuditLogDataInfluenceTableField`, and the `OpType` enum. | None within the repository |
| apollo-audit-api | Library | Audit API contracts (`ApolloAuditLogApi`, `ApolloAuditLogQueryApi`, `ApolloAuditLogRecordApi`), DTOs and `ApolloAuditLogDataInfluenceEvent`. | apollo-audit-annotation |
| apollo-audit-impl | Library | Tracing model (tracer, span, scope), JPA-backed and no-op API implementations, AOP aspect, HTTP interceptor, controller, entities, repositories, SPI. | apollo-audit-annotation, apollo-audit-api |
| apollo-audit-spring-boot-starter | Library | Auto-configuration that wires either the JPA implementation or the no-op implementation depending on `apollo.audit.log.enabled`. | apollo-audit-impl, apollo-audit-api |
| apollo-build-sql-converter | Build-time tool | Generates MySQL and H2 SQL script variants from FreeMarker templates under `scripts/sql/src`. | FreeMarker |
| e2e/portal-e2e/release-regression/sdk-client | Test tool | `UiRegressionClient` is a console program that uses the Apollo client SDK to print a configuration value and react to changes during UI regression tests. | Apollo client SDK |

## 3.1.4 Module-level component diagram

Figure 3.1-1 shows the modules, their dependencies, and the external artifacts they use. Dashed arrows from the starter indicate that its auto-configuration supplies the `ApolloAuditLogApi` bean that other modules consume. The code shows the consumers (`ApolloAuditSpanAspect`, `AppService`, `PortalManagementController`) but does not show a compile-time import of the starter by those modules, so that edge is inferred.

```plantuml
@startuml fig-3-1-1-module-view
skinparam componentStyle rectangle
title Figure 3.1-1 Module-level component view

package "Deployable modules" {
  [apollo-assembly] as assembly
  [apollo-configservice\n(config service + meta service)] as cs
  [apollo-adminservice] as admin
  [apollo-portal\n(portal + openapi)] as portal
}

package "Shared libraries" {
  [apollo-biz] as biz
  [apollo-common] as common
}

package "apollo-audit" {
  [apollo-audit-annotation] as aannot
  [apollo-audit-api] as aapi
  [apollo-audit-impl] as aimpl
  [apollo-audit-spring-boot-starter] as astarter
}

package "Build and test tooling" {
  [apollo-build-sql-converter] as sqlconv
  [UiRegressionClient (e2e)] as e2e
}

package "External artifacts (not in supplied source)" {
  [apollo-core] as core
  [Foundation] as foundation
  [Tracer] as tracer
  [Generated OpenAPI api and model] as oapi
  [Apollo client SDK] as client
}

assembly --> cs
assembly --> admin
assembly --> portal
assembly --> astarter

cs --> biz
cs --> common
admin --> biz
admin --> common
portal --> common
portal --> aimpl
portal --> aapi
portal --> aannot
portal --> oapi

biz --> common
biz --> aannot
common --> aannot
common --> aapi

astarter --> aimpl
astarter --> aapi
aimpl --> aapi
aimpl --> aannot
aapi --> aannot

astarter ..> portal : supplies ApolloAuditLogApi bean
astarter ..> biz : supplies ApolloAuditLogApi bean

cs --> core
admin --> core
portal --> core
biz --> core
common --> core
biz --> foundation
common --> foundation
biz --> tracer
common --> tracer
portal --> tracer

e2e --> client
sqlconv ..> assembly : generates SQL used by\nApolloDataSourceScriptDatabaseInitializerFactory
@enduml
```

## 3.1.5 Runtime context diagram

Figure 3.1-2 shows the runtime topology. It includes the databases, the discovery mechanisms, and the integration endpoints that the code reaches. The Portal never reads the ConfigDB directly. It reaches each environment's Admin Service over HTTP through addresses obtained from the meta service.

```plantuml
@startuml fig-3-1-2-runtime-view
skinparam componentStyle rectangle
title Figure 3.1-2 Runtime component and integration view

actor "Portal user (browser)" as user
actor "OpenAPI consumer\n(consumer token or user token)" as consumer
node "Application using Apollo client" as clientapp

package "Per-environment services" {
  [Config Service\n(apollo-configservice)] as cs
  [Meta Service\n(package metaservice, in config service)] as meta
  [Admin Service\n(apollo-adminservice)] as admin
  [Embedded Eureka server\n(ConfigServerEurekaServerConfigure)] as eureka
}

package "Portal" {
  [Portal web and REST\n(portal package)] as portal
  [OpenAPI v1\n(openapi package)] as openapi
}

database "ApolloConfigDB\n(JPA, biz entities)" as configdb
database "ApolloPortalDB\n(JPA, portal entities)" as portaldb

cloud "Optional external systems" {
  [SMTP server] as smtp
  [Webhook receivers] as webhook
  [LDAP directory] as ldap
  [OIDC provider] as oidc
  [Session store (JDBC or Redis)] as session
  [Kubernetes or custom URLs] as k8s
  [Spring Cloud discovery\n(Nacos, Consul, Zookeeper)] as sccloud
}

user --> portal : HTTP (UI and REST)
consumer --> openapi : HTTP /openapi/v1
openapi ..> portal : same JVM

clientapp --> meta : GET /services/config
clientapp --> cs : GET /configs, /configfiles,\n/notifications, /notifications/v2

portal --> meta : GET /services/admin (per env)
portal --> admin : REST via RetryableRestTemplate
cs ..> configdb : JPA
admin ..> configdb : JPA (writes ReleaseMessage)
cs ..> configdb : scans ReleaseMessage table
portal ..> portaldb : JPA

meta ..> eureka : DefaultDiscoveryService
meta ..> configdb : DatabaseDiscoveryService
meta ..> k8s : KubernetesDiscoveryService
meta ..> sccloud : SpringCloudInnerDiscoveryService
admin ..> eureka : ApolloEurekaClientConfig
admin ..> configdb : ServiceRegistry heartbeat

portal ..> smtp : DefaultEmailService
portal ..> webhook : ConfigReleaseWebhookNotifier
portal ..> ldap : profile ldap
portal ..> oidc : profile oidc
portal ..> session : Spring Session
@enduml
```

The diagram expresses the central asynchronous mechanism. When Admin Service publishes, rolls back, merges a gray release, updates gray rules, deletes a branch, or deletes a namespace, it saves a `ReleaseMessage` row through `DatabaseMessageSender`. In Config Service, `ReleaseMessageScanner` periodically scans that table and invokes registered `ReleaseMessageListener` implementations. There is no broker; the ConfigDB is the message bus.

## 3.1.6 Assembly (single-JVM) context hierarchy

`ApolloApplication` in apollo-assembly builds four Spring application contexts in sequence. The first is a non-web common context built from `ApolloApplication` itself, with `DataSourceAutoConfiguration`, `DataSourceTransactionManagerAutoConfiguration`, `HibernateJpaAutoConfiguration`, `ApolloAuditAutoConfiguration` and the two Eureka client auto-configurations excluded. The Config Service, Admin Service and Portal contexts are then started as children of that common context. Each is started with profile `assembly` and with `RefreshScope` added as a source. The assembly profile switches on `ApolloBizAssemblyConfiguration` (data source properties prefixed `spring.config-datasource`), `ConfigServiceAssemblyConfiguration` (SQL initialization properties prefixed `spring.sql.config-init`) and `PortalAssemblyConfiguration` (data source properties prefixed `spring.portal-datasource` and SQL initialization properties prefixed `spring.sql.portal-init`).

```plantuml
@startuml fig-3-1-3-assembly-contexts
skinparam componentStyle rectangle
title Figure 3.1-3 Assembly context hierarchy

[Common context\n(ApolloApplication, WebApplicationType.NONE)] as common
[Config context\n(ConfigServiceApplication)] as cfg
[Admin context\n(AdminServiceApplication)] as adm
[Portal context\n(PortalApplication)] as prt

cfg --> common : parent
adm --> common : parent
prt --> common : parent

database "ConfigDB\n(spring.config-datasource)" as cdb
database "PortalDB\n(spring.portal-datasource)" as pdb
cfg ..> cdb
adm ..> cdb
prt ..> pdb
@enduml
```

## 3.1.7 Component diagram of apollo-configservice

Figure 3.1-4 shows the internals of the Config Service module together with the biz components it collaborates with. `ConfigServiceAutoConfiguration` builds the `ConfigService` bean. It is `ConfigServiceWithCache` when `BizConfig.isConfigServiceCacheEnabled()` is true and `DefaultConfigService` otherwise. It also builds `GrayReleaseRulesHolder`, `DefaultIncrementalSyncService`, the `ClientAuthenticationFilter` registration, and `ReleaseMessageScanner` with six listeners.

```plantuml
@startuml fig-3-1-4-configservice
skinparam componentStyle rectangle
title Figure 3.1-4 apollo-configservice components

package "configservice.controller" {
  [ConfigController] as cc
  [ConfigFileController] as cfc
  [NotificationController\n(deprecated)] as nc
  [NotificationControllerV2] as nc2
}
package "configservice.filter" {
  [ClientAuthenticationFilter] as caf
}
package "configservice.service" {
  [AccessKeyServiceWithCache] as aks
  [AppNamespaceServiceWithCache] as ans
  [ReleaseMessageServiceWithCache] as rms
}
package "configservice.service.config" {
  [ConfigService] as cfgsvc
  [AbstractConfigService] as acs
  [DefaultConfigService] as dcs
  [ConfigServiceWithCache] as cswc
  [IncrementalSyncService] as iss
  [DefaultIncrementalSyncService] as diss
}
package "configservice.util" {
  [AccessKeyUtil] as aku
  [InstanceConfigAuditUtil] as icau
  [NamespaceUtil] as nsu
  [WatchKeysUtil] as wku
}
package "configservice.wrapper" {
  [DeferredResultWrapper] as drw
  [CaseInsensitiveMapWrapper] as cimw
  [CaseInsensitiveMultimapWrapper] as cimmw
}
package "configservice (root)" {
  [ConfigServiceApplication] as app
  [ConfigServiceAutoConfiguration] as autoc
  [ConfigServiceAssemblyConfiguration] as asmc
  [ConfigServerEurekaServerConfigure] as eur
  [ConfigServiceHealthIndicator] as hi
  [ServletInitializer] as si
}
package "metaservice" {
  [ServiceController] as sc
  [HomePageController] as hpc
  [DiscoveryService] as ds
  [DefaultDiscoveryService] as dds
  [KubernetesDiscoveryService] as kds
  [SpringCloudInnerDiscoveryService] as scds
  [DatabaseDiscoveryService] as dbds
  [ApolloMetaServiceConfig] as msc
}
package "from apollo-biz" {
  [ReleaseMessageScanner] as scanner
  [GrayReleaseRulesHolder] as grrh
  [ReleaseService] as rs
  [ReleaseMessageService] as rmsvc
  [InstanceService] as isvc
  [AppService] as apps
  [DatabaseDiscoveryClient] as ddc
  [BizConfig] as bc
  [EntityManagerUtil] as emu
}

cc --> cfgsvc
cc --> iss
cc --> ans
cc --> nsu
cc --> icau
cfc --> cc
cfc --> nsu
cfc --> wku
cfc --> grrh
nc --> wku
nc --> rms
nc --> nsu
nc --> emu
nc2 --> wku
nc2 --> rms
nc2 --> nsu
nc2 --> emu
nc2 --> drw
nc2 --> cimmw
nc2 --> bc
caf --> aku
caf --> bc
aku --> aks
nsu --> ans
wku --> ans
ans --> cimw
icau --> isvc
acs ..|> cfgsvc
dcs --|> acs
cswc --|> acs
acs --> grrh
dcs --> rs
cswc --> rs
cswc --> rmsvc
diss ..|> iss
autoc --> scanner : creates and registers\nsix listeners
autoc --> grrh : creates
autoc --> cfgsvc : creates
autoc --> caf : registers filter
hi --> apps
sc --> ds
hpc --> ds
dds ..|> ds
kds ..|> ds
scds ..|> ds
dbds ..|> ds
dbds --> ddc
kds --> bc
scanner ..> rms : listener
scanner ..> grrh : listener
scanner ..> cfgsvc : listener
scanner ..> cfc : listener
scanner ..> nc2 : listener
scanner ..> nc : listener
@enduml
```

The following table lists every component of apollo-configservice and its role.

| Component | Package | Responsibility |
|---|---|---|
| ConfigController | configservice.controller | Serves `GET /configs/{appId}/{clusterName}/{namespace}`. Resolves the release (cluster, data center, default cluster fallback, public namespace association), merges releases, answers 304 on unchanged release key, optionally returns incremental changes, and audits the client instance. |
| ConfigFileController | configservice.controller | Serves `/configfiles/...` in properties, JSON and raw formats from a size-bounded local cache. Invalidated through `handleMessage` as a `ReleaseMessageListener`. |
| NotificationController | configservice.controller | Deprecated long-polling endpoint `/notifications` for a single namespace, using `DeferredResult`. |
| NotificationControllerV2 | configservice.controller | Long-polling endpoint `/notifications/v2` for multiple namespaces. Uses a batch executor for large fan-outs. |
| ClientAuthenticationFilter | configservice.filter | Verifies timestamp and signature of client requests against enabled access keys (filter mode) or only logs mismatches (observer mode). |
| AccessKeyServiceWithCache | configservice.service | Periodically scans and rebuilds an in-memory cache of access keys. |
| AppNamespaceServiceWithCache | configservice.service | Caches `AppNamespace` rows by key and public name. |
| ReleaseMessageServiceWithCache | configservice.service | Caches the latest `ReleaseMessage` per message key. |
| ConfigService and AbstractConfigService | configservice.service.config | Strategy interface and template for release lookup, including gray release resolution. |
| DefaultConfigService | configservice.service.config | Direct database access through `ReleaseService`. |
| ConfigServiceWithCache | configservice.service.config | Guava caches (by key, by id, by release key), optional Micrometer metrics. |
| IncrementalSyncService and DefaultIncrementalSyncService | configservice.service.config | Computes ADDED, MODIFIED and DELETED changes, with a 10-minute cache. |
| AccessKeyUtil, InstanceConfigAuditUtil, NamespaceUtil, WatchKeysUtil | configservice.util | Signature building and app-id extraction, asynchronous instance audit, namespace normalization, watch-key assembly. |
| DeferredResultWrapper, CaseInsensitiveMapWrapper, CaseInsensitiveMultimapWrapper | configservice.wrapper | Helpers for long polling and case-insensitive caches. |
| ConfigServiceApplication, ConfigServiceAutoConfiguration, ConfigServiceAssemblyConfiguration, ConfigServerEurekaServerConfigure, ConfigServiceHealthIndicator, ServletInitializer | configservice | Bootstrap, bean wiring, assembly profile data source initialization, optional embedded Eureka server with optional basic security (property `apollo.eureka.server.enabled`), health probe via `AppService`, WAR deployment support. |
| ServiceController | metaservice.controller | `/services/config`, `/services/admin`, and a deprecated `/services/meta` that returns an empty list. |
| HomePageController | metaservice.controller | `/` lists all service instances. Active only for the profiles `kubernetes`, `nacos-discovery`, `consul-discovery`, `zookeeper-discovery`, `custom-defined-discovery` and `database-discovery`. |
| DiscoveryService and four implementations | metaservice.service | `DefaultDiscoveryService` (Eureka, active when none of the alternative profiles is set), `KubernetesDiscoveryService` (profiles `kubernetes` and `custom-defined-discovery`, configured URLs), `SpringCloudInnerDiscoveryService` (profiles `consul-discovery`, `zookeeper-discovery`, `nacos-discovery`), `DatabaseDiscoveryService` (profile `database-discovery`). |
| ApolloMetaServiceConfig | metaservice | Component scan for the meta service package and a `DefaultHttpFirewall` bean that allows encoded slashes. |

## 3.1.8 Component diagram of apollo-adminservice

Admin Service is a thin REST layer. Each controller delegates to biz services. Two controllers publish release messages, and an aspect pair enforces and releases namespace edit locks around methods annotated with `@PreAcquireNamespaceLock`.

```plantuml
@startuml fig-3-1-5-adminservice
skinparam componentStyle rectangle
title Figure 3.1-5 apollo-adminservice components

package "adminservice.controller" {
  [AccessKeyController] as akc
  [AppController] as ac
  [AppNamespaceController] as anc
  [ClusterController] as clc
  [CommitController] as cmc
  [IndexController] as ic
  [InstanceConfigController] as icc
  [ItemController] as itc
  [ItemSetController] as isc
  [NamespaceBranchController] as nbc
  [NamespaceController] as nsc
  [NamespaceLockController] as nlc
  [ReleaseController] as rc
  [ReleaseHistoryController] as rhc
  [ServerConfigController] as scc
}
package "adminservice.aop" {
  [PreAcquireNamespaceLock] as pal
  [NamespaceAcquireLockAspect] as nala
  [NamespaceUnlockAspect] as nua
}
package "adminservice.filter" {
  [AdminServiceAuthenticationFilter] as asaf
}
package "adminservice (root)" {
  [AdminServiceApplication] as app
  [AdminServiceAutoConfiguration] as aac
  [AdminServiceHealthIndicator] as ahi
  [ServletInitializer] as si
}
package "apollo-biz services" {
  [AccessKeyService] as aks
  [AdminService] as adms
  [AppService] as apps
  [AppNamespaceService] as ans
  [ClusterService] as cls
  [CommitService] as cms
  [InstanceService] as ins
  [ItemService] as its
  [ItemSetService] as iss
  [NamespaceBranchService] as nbs
  [NamespaceLockService] as nls
  [NamespaceService] as nss
  [ReleaseService] as rls
  [ReleaseHistoryService] as rhs
  [ServerConfigService] as scs
  [MessageSender] as ms
  [BizConfig] as bc
}

akc --> aks
ac --> apps
ac --> adms
ac --> aks
anc --> ans
anc --> nss
clc --> cls
cmc --> cms
icc --> rls
icc --> ins
itc --> its
itc --> nss
itc --> cms
itc --> rls
isc --> iss
nbc --> nbs
nbc --> nss
nbc --> ms
nlc --> nls
nlc --> nss
nsc --> nss
rc --> rls
rc --> nss
rc --> nbs
rc --> ms
rhc --> rhs
scc --> scs

itc ..> pal : annotated
isc ..> pal : annotated
nala ..> pal : pointcut
nua ..> pal : pointcut
nala --> nls
nala --> nss
nala --> its
nua --> rls
nua --> nls
aac --> asaf : registers for url patterns
asaf --> bc
ahi --> apps
@enduml
```

| Component | Responsibility |
|---|---|
| AccessKeyController | Create, list, delete, enable and disable access keys at `/apps/{appId}/accesskeys`. |
| AppController | CRUD and uniqueness check at `/apps`. Optionally auto-provisions a default access key when `apollo.access-key.auto-provision.enabled` is true. |
| AppNamespaceController | App namespace create (with silent creation), delete (with optional id-match guard), lookup, and public namespace queries. |
| ClusterController | Cluster create (with or without private namespace instances), delete (the default cluster is protected), list, get, uniqueness. |
| CommitController | Paged commit history, optionally filtered by key. |
| IndexController | Returns the string `apollo-adminservice` at `/`. |
| InstanceConfigController | Instance queries by release, by namespace, by releases not in a set, and counts. |
| ItemController | Item CRUD, comment items, deleted items, search by key and value, paged listing, encoded-key lookup. Enforces item count limit. |
| ItemSetController | Batch change set application at `.../itemset`. |
| NamespaceBranchController | Gray branch lifecycle: create, find, update rules, delete. Sends a release message on rule update and delete. |
| NamespaceController | Namespace CRUD, lookup by item key, associated public namespace, publish-info map. |
| NamespaceLockController | Reads the current lock owner for a namespace. |
| ReleaseController | Release read, publish, update-and-publish (merge gray), rollback, gray deletion release. Sends release messages. |
| ReleaseHistoryController | Paged release history queries. |
| ServerConfigController | Reads, writes and deletes ConfigDB `ServerConfig` rows. |
| NamespaceAcquireLockAspect and NamespaceUnlockAspect | Before and after advice around methods annotated with `@PreAcquireNamespaceLock`. Lock acquisition and release are disabled unless `namespace.lock.switch` is true. |
| AdminServiceAuthenticationFilter and AdminServiceAutoConfiguration | Optional token check on the `Authorization` header, enabled by `admin-service.access.control.enabled` and registered for the URL patterns `/apollo/audit/*`, `/apps/*`, `/appnamespaces/*`, `/instances/*`, `/items/*`, `/items-search/*`, `/namespaces/*`, `/releases/*` and `/server/*`. |
| AdminServiceApplication, AdminServiceHealthIndicator, ServletInitializer | Bootstrap (component scan of `ApolloCommonConfig`, `ApolloBizConfig` and its own package), health probe, WAR support. |

## 3.1.9 Component diagram of apollo-biz

The biz module is the domain core shared by Config Service and Admin Service. Its package-level structure is shown in Figure 3.1-6.

```plantuml
@startuml fig-3-1-6-biz
skinparam componentStyle rectangle
title Figure 3.1-6 apollo-biz components

package "biz.service" {
  [Domain services\n(AccessKey, Admin, AppNamespace, App, Audit,\nCluster, Commit, Instance, Item, ItemSet,\nNamespaceBranch, NamespaceLock, Namespace,\nReleaseHistory, ReleaseMessage, Release,\nServerConfig)] as svc
  [BizDBPropertySource] as bdps
  [ServiceRegistryService] as srs
}
package "biz.repository" {
  [18 Spring Data repositories] as repo
}
package "biz.entity" {
  [17 JPA entities and converter] as ent
}
package "biz.message" {
  [MessageSender] as ms
  [DatabaseMessageSender] as dms
  [ReleaseMessageScanner] as scan
  [ReleaseMessageListener] as rml
  [Topics] as topics
}
package "biz.grayReleaseRule" {
  [GrayReleaseRulesHolder] as grrh
  [GrayReleaseRuleCache] as grc
}
package "biz.registry" {
  [DatabaseServiceRegistry\nDatabaseServiceRegistryImpl] as dsr
  [DatabaseDiscoveryClient and three implementations] as ddc
  [ServiceInstance] as si
  package "registry.configuration" {
    [ApolloServiceRegistryAutoConfiguration] as rac
    [ApolloServiceDiscoveryAutoConfiguration] as dac
  }
  package "registry.configuration.support" {
    [Registry and Discovery properties,\nHeartbeat runner, Clear runner,\nDeregister listener] as sup
  }
}
package "biz.config, utils, eureka, auth" {
  [BizConfig] as bc
  [Utilities (key generators, builder, EntityManagerUtil)] as utl
  [ApolloEurekaClientConfig] as eurc
  [WebSecurityConfig] as wsc
}
package "biz (root)" {
  [ApolloBizConfig] as abc
  [ApolloBizAssemblyConfiguration] as abac
}

svc --> repo
repo --> ent
svc --> ms
svc --> utl
svc --> bc
dms ..|> ms
dms --> repo
scan --> repo
scan --> bc
scan ..> rml : notifies
grrh ..|> rml
grrh --> repo
grrh --> grc
bc --> bdps
bdps --> repo
srs --> repo
dsr --> srs
ddc --> srs
rac --> dsr
rac --> srs
rac --> sup
dac --> ddc
dac --> sup
eurc --> bc
@enduml
```

**Entities in biz.entity.** The package holds AccessKey, Audit, Cluster, Commit, GrayReleaseRule, Instance, InstanceConfig, Item, Namespace, NamespaceLock, Privilege, Release, ReleaseHistory, ReleaseMessage, ServerConfig and ServiceRegistry, plus the package-private `JpaMapFieldJsonConverter`. Those extending `common.entity.BaseEntity` use soft deletion through `@SQLDelete` and `@SQLRestriction`. `NamespaceLock` has a restriction but no `@SQLDelete`. `Instance`, `InstanceConfig`, `ReleaseMessage` and `ServiceRegistry` are standalone entities. `App` and `AppNamespace` live in apollo-common and are used by biz repositories.

**Repositories in biz.repository.** AccessKeyRepository, AppNamespaceRepository, AppRepository, AuditRepository, ClusterRepository, CommitRepository, GrayReleaseRuleRepository, InstanceConfigRepository, InstanceRepository, ItemRepository, NamespaceLockRepository, NamespaceRepository, PrivilegeRepository, ReleaseHistoryRepository, ReleaseMessageRepository, ReleaseRepository, ServerConfigRepository and ServiceRegistryRepository.

| Component | Responsibility |
|---|---|
| Domain services | Transactional business logic. `AdminService`, `ClusterService`, `AppNamespaceService`, `NamespaceService`, `ItemService` and others reference each other through `@Lazy` injection to break cycles. `ReleaseService` implements publish, gray release merge, rollback and rollback-to. `ReleaseHistoryService` runs an asynchronous retention cleaner. `ItemService` validates key length, value length and JSON or YAML syntax. |
| BizConfig and BizDBPropertySource | Typed accessors for dozens of runtime settings, backed by a DB `ServerConfig` property source that `RefreshableConfig` reloads every 60 seconds. |
| DatabaseMessageSender, MessageSender, Topics | Persists `ReleaseMessage` rows for the topic `apollo-release` and asynchronously deletes superseded duplicates. |
| ReleaseMessageScanner and ReleaseMessageListener | Polls the message table, tracks gaps, and notifies registered listeners. |
| GrayReleaseRulesHolder and GrayReleaseRuleCache | In-memory index of active gray rules, refreshed by scan and by release messages. |
| Registry classes | Database-backed service registration (heartbeat, deregistration, daily cleanup) and discovery with decorators for always including self and for in-memory caching. Activated by `apollo.service.registry.enabled` and `apollo.service.discovery.enabled`. |
| ApolloEurekaClientConfig | Overrides Eureka service URLs with `eureka.service.url` from `BizConfig`. Active unless `eureka.client.enabled=false`. |
| WebSecurityConfig | Basic security with two in-memory users, CSRF disabled, method security enabled. |
| ApolloBizConfig and ApolloBizAssemblyConfiguration | Component scan root and the assembly-profile data source properties. |

## 3.1.10 Component diagram of apollo-common

Common is the lowest shared layer. It contains no deployable behavior of its own beyond Spring MVC configuration and an exception handler that applies in every service that scans it.

| Package | Components |
|---|---|
| aop | `RepositoryAspect` wraps every public Spring Data repository method in a Tracer transaction named `SQL`. |
| condition | `ConditionalOnProfile`, `ConditionalOnMissingProfile`, `OnProfileCondition`. |
| config | `RefreshableConfig`, `RefreshablePropertySource` (periodic reload every 60 seconds). |
| constants | `AccessKeyMode`, `ApolloServer`, `GsonType`, `NamespaceBranchStatus`, `ReleaseOperation`, `ReleaseOperationContext`. |
| controller | `ApolloInfoController` (`/apollo/net`, `/apollo/server`, `/apollo/version`), `CharacterEncodingFilterConfiguration`, `GlobalDefaultExceptionHandler`, `HttpMessageConverterConfiguration` (Gson), `WebMvcConfig`. |
| datasource | `ApolloDataSourceScriptDatabaseInitializer`, its factory, and `ApolloSqlInitializationProperties`. |
| dto | AccessKeyDTO, AppDTO, AppNamespaceDTO, BaseDTO, ClusterDTO, CommitDTO, GrayReleaseRuleDTO, GrayReleaseRuleItemDTO, InstanceConfigDTO, InstanceDTO, ItemChangeSets, ItemDTO, ItemInfoDTO, NamespaceDTO, NamespaceLockDTO, PageDTO, ReleaseDTO, ReleaseHistoryDTO. |
| entity | `App`, `AppNamespace`, `BaseEntity` (raises `ApolloAuditLogDataInfluenceEvent` as a domain event), `EntityPair`. |
| exception | `AbstractApolloHttpException`, `BadRequestException`, `BeanUtilsException`, `NotFoundException`, `ServiceException`. |
| http | `MultiResponseEntity`, `RichResponseEntity`, `SearchResponseEntity`. |
| jpa | `H2Function`, `SqlFunctionsMetadataBuilderContributor`. |
| utils | `BeanUtils`, `ExceptionUtils`, `GrayReleaseRuleItemTransformer`, `InputValidator`, `NamespaceContentSyntaxValidator`, `RequestPrecondition`, `UniqueKeyGenerator`, `WebUtils`. |
| root | `ApolloCommonConfig` (scan root and a `RequestRejectedHandler` that returns 400). |

## 3.1.11 Component diagram of apollo-portal

The portal module has two package roots. The `portal` package is the legacy UI back end (most controllers are annotated `@Deprecated`), and the `openapi` package is the versioned OpenAPI. Both share services, permission validators and filters.

```plantuml
@startuml fig-3-1-7-portal
skinparam componentStyle rectangle
title Figure 3.1-7 apollo-portal components

package "Filters and identity" {
  [UserTokenAuthenticationFilter] as utaf
  [ConsumerAuthenticationFilter] as caf
  [PortalUserSessionFilter] as pusf
  [UserTypeResolverFilter] as utrf
  [UserIdentityContextHolder] as uich
  [AuthConfiguration and AuthFilterConfiguration] as authc
}
package "Controllers" {
  [portal.controller\n(27 controllers)] as pc
  [openapi.v1.controller\n(15 classes)] as oc
}
package "Authorization" {
  [UnifiedPermissionValidator] as upv
  [UserPermissionValidator] as upuv
  [UserTokenPermissionValidator] as utpv
  [ConsumerPermissionValidator] as cpv
}
package "Services" {
  [portal.service\n(AppService, ItemService, ReleaseService,\nNamespaceService, ...)] as ps
  [openapi.server.service\n(Server*OpenApiService)] as osvc
  [ConsumerService] as csvc
  [UserTokenService] as utsvc
  [RoleInitializationService and RolePermissionService] as rps
}
package "Integration" {
  [AdminServiceAPI\n(13 nested API services)] as asapi
  [RetryableRestTemplate] as rrt
  [RestTemplateFactory] as rtf
  [AdminServiceAddressLocator] as asal
  [PortalSettings] as pset
  [PortalMetaDomainService] as pmds
  [ConfigPublishListener and email builders,\nwebhook notifier, MQService] as notif
}
package "SPI (profile selected)" {
  [UserInfoHolder] as uih
  [UserService] as us
  [LogoutHandler, SsoHeartbeatHandler,\nEmailService, MQService] as spi
  [auth, ldap, oidc, default implementations] as spiimpl
}
package "Persistence" {
  [portal.repository (12)] as prepo
  [openapi.repository (4)] as orepo
  [portal.entity.po and openapi.entity] as pent
}
package "Configuration" {
  [PortalConfig] as pcfg
  [PortalDBPropertySource] as pdbps
}
package "Audit hooks" {
  [ApolloAuditOperatorPortalSupplier] as aops
  [ApolloAuditLogQueryApiPortalPreAuthorizer] as aqpa
}

utaf --> utsvc
caf --> csvc
utrf --> uich
pc --> ps
pc --> upv
oc --> osvc
oc --> upv
oc --> csvc
oc --> utsvc
upv --> upuv
upv --> utpv
upv --> cpv
upuv --> rps
utpv --> upuv
utpv --> utsvc
cpv --> csvc
ps --> asapi
osvc --> ps
asapi --> rrt
rrt --> rtf
rrt --> asal
rrt --> pmds
asal --> pmds
pset --> asapi : health check
pset --> pmds
notif --> ps
ps --> prepo
csvc --> orepo
utsvc --> prepo
prepo --> pent
orepo --> pent
pcfg --> pdbps
pdbps --> prepo
authc --> spiimpl
spiimpl ..|> spi
aops --> uih
aqpa --> upv
@enduml
```

### Portal REST layer

| Group | Components |
|---|---|
| portal.controller (27) | AccessKeyController, AppController, ClusterController, CommitController, ConfigsExportController, ConfigsImportController, ConsumerController, EnvController, FavoriteController, GlobalSearchController, InstanceController, ItemController, NamespaceBranchController, NamespaceController, NamespaceLockController, OrganizationController, PageSettingController, PermissionController, PrefixPathController, ReleaseController, ReleaseHistoryController, SearchController, ServerConfigController, SignInController, SsoHeartbeatController, SystemInfoController, UserInfoController. All carry `@Deprecated` except `PrefixPathController`, `SignInController` and `SsoHeartbeatController`. |
| openapi.v1.controller (15) | AccessKeyController, AppController, ClusterController, EnvController, InstanceController, ItemController, NamespaceBranchController, NamespaceController (implements three generated API interfaces), OpenApiOperatorResolver (a helper component), OrganizationController, PermissionController, PortalManagementController, ReleaseController, UserController, UserTokenOpenApiController. Each controller except the resolver implements a generated `*ManagementApi` interface. |

### Authentication model

Three identity types are resolved per request by `UserTypeResolverFilter`: `USER` (portal session), `USER_TOKEN` (personal access token with prefix `apollo_pat_`, validated by `UserTokenAuthenticationFilter`), and `CONSUMER` (third-party token, validated by `ConsumerAuthenticationFilter`). A fourth value, `ANONYMOUS`, applies otherwise. `PortalUserSessionFilter` bridges portal sessions into OpenAPI. `UnifiedPermissionValidator` delegates to one of three validators according to `UserIdentityContextHolder`. `AuthConfiguration` selects security configuration by Spring profile: `auth` (database users with form login), `ldap`, `oidc`, or the default open mode (no authentication and a fixed user `apollo`). The default mode is rejected at startup by `portalAuthenticationValidator` when `DefaultUserInfoHolder` is detected.

### Admin Service client API

`AdminServiceAPI` contains the following nested `@Service` classes, all extending `API` and using `RetryableRestTemplate`: HealthAPI, AppAPI, NamespaceAPI, ItemAPI, ClusterAPI, AccessKeyAPI, ReleaseAPI, CommitAPI, NamespaceLockAPI, InstanceAPI, NamespaceBranchAPI, ReleaseHistoryAPI and ServerConfigAPI. `RetryableRestTemplate` selects an Admin Service address from `AdminServiceAddressLocator`, adds the per-environment access token, and retries on connection failures (and on read timeouts for GET only).

### OpenAPI service layer

| Interface | Implementation |
|---|---|
| AccessKeyOpenApiService | ServerAccessKeyOpenApiService |
| AppOpenApiService | ServerAppOpenApiService |
| ClusterOpenApiService | ServerClusterOpenApiService |
| EnvOpenApiService | ServerEnvOpenApiService |
| ItemOpenApiService | ServerItemOpenApiService |
| NamespaceOpenApiService | ServerNamespaceManagementOpenApiService |
| OrganizationOpenApiService | ServerOrganizationOpenApiService |
| PermissionOpenApiService | ServerPermissionOpenApiService |

### Portal services, SPI and persistence

| Category | Components |
|---|---|
| portal.service | AccessKeyService, AdditionalUserInfoEnrichService with Impl, AppNamespaceDeletionService, AppNamespaceService, AppService, ClusterService, CommitService, ConfigsExportService, ConfigsImportService, FavoriteService, GlobalSearchService, InstanceService, ItemService, NamespaceBranchService, NamespaceLockService, NamespaceService, PortalDBPropertySource, ReleaseHistoryService, ReleaseService, RoleInitializationService (interface), RolePermissionService (interface), ServerConfigService, SystemRoleManagerService, UserTokenService. |
| openapi.service | ConsumerRolePermissionService, ConsumerService. |
| Event listeners | AppInfoChangedListener, ConfigPublishListener, CreationListener, DeletionListener (events: AppCreationEvent, AppDeletionEvent, AppInfoChangedEvent, AppNamespaceCreationEvent, AppNamespaceDeletionEvent, ConfigPublishEvent). They propagate changes to all active environments or send notifications. |
| Notification components | ConfigPublishEmailBuilder with GrayPublishEmailBuilder, MergeEmailBuilder, NormalPublishEmailBuilder, RollbackEmailBuilder; ConfigReleaseWebhookNotifier; EmailService with DefaultEmailService; MQService with DefaultMQService. |
| Text resolvers | ConfigTextResolver with FileTextResolver and PropertyResolver, ItemsComparator. |
| Environment | Env, PortalMetaDomainService, PortalMetaServerProvider with DatabasePortalMetaServerProvider and DefaultPortalMetaServerProvider. |
| SPI interfaces | EmailService, LogoutHandler, MQService, SsoHeartbeatHandler, UserInfoHolder, UserService. |
| SPI implementations | defaultimpl (DefaultEmailService, DefaultLogoutHandler, DefaultMQService, DefaultRoleInitializationService, DefaultRolePermissionService, DefaultSsoHeartbeatHandler, DefaultUserInfoHolder, DefaultUserService); springsecurity (SpringSecurityUserInfoHolder, SpringSecurityUserService, ApolloPasswordEncoderFactory, PasswordEncoderAdapter); ldap (ApolloLdapAuthenticationProvider, FilterLdapByGroupUserSearch, LdapUserService); oidc (ExcludeClientCredentialsClientRegistrationRepository, OidcAuthenticationSuccessEventListener, OidcLocalUserService with Impl, OidcLogoutHandler, OidcUserInfoHolder, OidcUserInfoUtil, PlaceholderPasswordEncoder). |
| Repositories | portal.repository: AppNamespaceRepository, AppRepository, AuthorityRepository, FavoriteRepository, PermissionRepository, RolePermissionRepository, RoleRepository, ServerConfigRepository, UserRepository, UserRoleRepository, UserTokenAuditRepository, UserTokenRepository. openapi.repository: ConsumerAuditRepository, ConsumerRepository, ConsumerRoleRepository, ConsumerTokenRepository. |
| Persistent entities | portal.entity.po: Authority, Favorite, Permission, Role, RolePermission, ServerConfig, UserPO, UserRole, UserToken, UserTokenAudit. openapi.entity: Consumer, ConsumerAudit, ConsumerRole, ConsumerToken. |
| Configuration | PortalConfig, SessionStoreAutoConfigurationImportFilter, SpringSessionConfig, PortalApplication, PortalAssemblyConfiguration, PortalOpenApiConfig, ServletInitializer. |

## 3.1.12 Component diagram of the audit subsystem

The audit subsystem is optional and has two operating modes. When `apollo.audit.log.enabled=true`, `ApolloAuditAutoConfiguration` wires the JPA implementation. When the property is false or missing, `ApolloAuditNoOpAutoConfiguration` wires a no-op implementation, so callers never need null checks.

```plantuml
@startuml fig-3-1-8-audit
skinparam componentStyle rectangle
title Figure 3.1-8 apollo-audit components

package "apollo-audit-annotation" {
  [ApolloAuditLog\n(OpType: CREATE UPDATE DELETE RPC)] as al
  [ApolloAuditLogDataInfluence\nTable, TableField] as ali
}
package "apollo-audit-api" {
  [ApolloAuditLogApi] as api
  [ApolloAuditLogRecordApi] as rapi
  [ApolloAuditLogQueryApi] as qapi
  [DTOs and ApolloAuditLogDataInfluenceEvent] as dto
}
package "apollo-audit-impl" {
  [ApolloAuditSpanAspect] as asa
  [ApolloAuditLogApiJpaImpl] as jpa
  [ApolloAuditLogApiNoOpImpl] as noop
  [ApolloAuditTraceContext] as atc
  [ApolloAuditTracer, Span, SpanContext,\nScope, ScopeManager] as tr
  [ApolloAuditHttpInterceptor] as hi
  [ApolloAuditController\n/apollo/audit] as ctl
  [ApolloAuditLogDataInfluenceEventListener] as lis
  [ApolloAuditLogService\nApolloAuditLogDataInfluenceService] as svc
  [Repositories and entities] as repo
  [ApolloAuditOperatorSupplier\nApolloAuditLogQueryApiPreAuthorizer\n(SPI with default impls)] as spi
  [ApolloAuditProperties\nApolloAuditRegistrar\nApolloAuditUtil\nApolloAuditConstants] as misc
}
package "apollo-audit-spring-boot-starter" {
  [ApolloAuditAutoConfiguration] as on
  [ApolloAuditNoOpAutoConfiguration] as off
}

api --|> rapi
api --|> qapi
jpa ..|> api
noop ..|> api
asa --> api
asa ..> al
asa ..> ali
jpa --> svc
jpa --> atc
atc --> tr
atc --> spi
hi --> atc
svc --> repo
ctl --> api
ctl --> spi
lis --> api
lis ..> dto
on --> jpa
on --> asa
on --> hi
on --> ctl
on --> lis
off --> noop
off --> hi
off --> ctl
@enduml
```

The tracer propagates audit context between services through the HTTP headers `Apollo-Audit-TraceId`, `Apollo-Audit-SpanId`, `Apollo-Audit-Operator`, `Apollo-Audit-ParentId` and `Apollo-Audit-FollowsFromId`. The Portal's `RestTemplateFactory` adds `ApolloAuditHttpInterceptor` to its `RestTemplate` for this purpose. In the Portal, `ApolloAuditOperatorPortalSupplier` and `ApolloAuditLogQueryApiPortalPreAuthorizer` replace the default SPI implementations when audit is enabled.

## 3.1.13 Component diagram of apollo-build-sql-converter

This is a command-line build tool, not a runtime service. `ApolloSqlConverter.main` reads FreeMarker templates from `scripts/sql/src`, plus the gist snippets from `scripts/sql/src/gist`. It writes three variants under `scripts/sql/profiles`: `mysql-default`, `mysql-database-not-specified` and `h2-default`. `ApolloMysqlDefaultConverterUtil` produces the MySQL variants. `ApolloH2ConverterUtil` rewrites MySQL DDL into H2-compatible DDL by regular expressions. `ApolloSqlConverterUtil` provides template discovery, statement splitting and file operations. The data classes are `SqlStatement`, `SqlTemplate`, `SqlTemplateContext` and `SqlTemplateGist`. At runtime, `ApolloDataSourceScriptDatabaseInitializerFactory` in apollo-common resolves these generated scripts from `classpath:META-INF/sql` or from `scripts/sql`.

## 3.1.14 Cross-module interface summary

The following table summarizes the principal interfaces between components. Together with the diagrams above, it gives the complete picture of how the parts interact.

| Provider | Consumer | Interface and protocol | Notes |
|---|---|---|---|
| Config Service | Application with Apollo client | HTTP GET `/configs/...`, `/configfiles/...`, `/notifications`, `/notifications/v2` | Optional signature authentication through access keys. Long polling timeout configured by `long.polling.timeout`, bounded to 1–90 seconds. |
| Meta Service (inside Config Service) | Apollo client and Portal | HTTP `/services/config`, `/services/admin` | Backed by Eureka, Kubernetes URLs, Spring Cloud discovery or the database registry. |
| Admin Service | Portal | HTTP REST on `/apps`, `/namespaces`, `/releases`, `/instances`, `/items`, `/server`, and so on | Optional bearer-style token in the `Authorization` header, per environment. |
| Admin Service | Config Service | Rows in `ReleaseMessage` table | Asynchronous notification through the shared ConfigDB. |
| Portal | OpenAPI consumers | HTTP `/openapi/v1/...` | Consumer token, user token or portal session. |
| Portal | Notification targets | SMTP, HTTP POST webhooks, `MQService` hook | Controlled by `email.enabled`, `webhook.supported.envs` and the SPI bean. |
| apollo-audit-impl | Services using `@ApolloAuditLog` | Spring AOP around advice | Active only when audit is enabled. |
| apollo-common `BaseEntity` | apollo-audit-impl | Spring Data domain events (`@DomainEvents`) to `ApolloAuditLogDataInfluenceEventListener` | Records field-level data influence on annotated entities. |
| apollo-build-sql-converter | Runtime SQL initializer | Generated SQL scripts | Build-time to run-time handoff through files. |

## 3.1.15 Validation notes for the development team

The following observations are intended to help a reviewer verify the diagrams against the code.

The Portal module has no import of any `biz` package. It reaches ConfigDB data only through Admin Service HTTP calls, which is why Figure 3.1-1 has no edge from `apollo-portal` to `apollo-biz`.

`DefaultConfigService` and `ConfigServiceWithCache` carry no stereotype annotation. They are created by `ConfigServiceAutoConfiguration.configService()` according to the property `config-service.cache.enabled`. Likewise `GrayReleaseRulesHolder` and `ReleaseMessageScanner` are created in that auto-configuration, not by component scan, so Admin Service does not run a scanner.

Several Portal controllers are marked `@Deprecated` while the `openapi.v1.controller` classes implement the generated API interfaces. The set of OpenAPI interfaces (for example `AppManagementApi`, `ItemManagementApi`, `PortalManagementApi`) and their model classes are generated and not present in the supplied tree, so their exact method sets cannot be shown here.

The audit starter is not imported by any module other than the assembly launcher. Its role as the provider of the `ApolloAuditLogApi` bean for the Portal and for biz services is inferred from the conditional properties and bean types, and should be confirmed against the build descriptors, which were not supplied.

The Apollo core, Foundation and Tracer libraries are referenced throughout. Their internals are outside the supplied source and are therefore shown only as external artifacts.

% 4 — Components
## 4. Components

This section decomposes each container identified in Section 3 into its internal components. A component is a Spring bean, a servlet filter, an aspect, a JPA entity group, a scheduled worker, or another cohesive class that carries a distinct responsibility in the source code. For each component the tables give its responsibility and its interactions, meaning the classes it calls, injects, extends, implements or is registered into. No diagram is included in this section, as requested.

The repository is a multi-module Maven build. Three runnable containers sit on top of shared libraries:

| Container | Module | Role |
|---|---|---|
| Apollo Config Service | apollo-configservice | Serves configuration and change notifications to clients. Also hosts the Meta Service and an optional embedded Eureka server. |
| Apollo Admin Service | apollo-adminservice | Provides the management REST API on the ConfigDB. |
| Apollo Portal | apollo-portal | Hosts the web UI, the OpenAPI, authentication and authorization. |
| Apollo Assembly | apollo-assembly | Starts all three in one JVM for quick start. |

The shared libraries are apollo-common, apollo-biz and the apollo-audit modules. The build tool apollo-build-sql-converter and the e2e client are described in Section 4.5.

Classes from apollo-core, apollo-client (such as `Tracer`, `Foundation`, `ConfigConsts`, `ApolloThreadFactory`) and generated OpenAPI classes (`com.ctrip.framework.apollo.openapi.api.*` and `openapi.model.*`) are used but are not part of the supplied source. They are treated as external dependencies.

---

### 4.1 Apollo Config Service container (apollo-configservice)

#### 4.1.1 Configuration delivery components

| Component | Responsibility | Interactions |
|---|---|---|
| ConfigServiceApplication | Spring Boot entry point. Loads `configservice.properties`, enables AspectJ proxies and transaction management, and excludes `UserDetailsServiceAutoConfiguration`. | Component-scans ApolloCommonConfig, ApolloBizConfig, ApolloMetaServiceConfig and its own package. |
| ServletInitializer | Allows deployment as a WAR in a servlet container. | Extends SpringBootServletInitializer; registers ConfigServiceApplication. |
| ConfigServiceAutoConfiguration | Central wiring. Creates the GrayReleaseRulesHolder, chooses ConfigService (cached or default, depending on `BizConfig.isConfigServiceCacheEnabled`), creates IncrementalSyncService, registers ClientAuthenticationFilter and builds the ReleaseMessageScanner. | BizConfig; ReleaseService; ReleaseMessageService; GrayReleaseRuleRepository; ReleaseMessageRepository; MeterRegistry; AccessKeyUtil; registers listeners ReleaseMessageServiceWithCache, GrayReleaseRulesHolder, ConfigService, ConfigFileController, NotificationControllerV2 and NotificationController into ReleaseMessageScanner. |
| ConfigServiceAssemblyConfiguration | Active only under the `assembly` profile. Provides the SQL initialization properties (prefix `spring.sql.config-init`) and the script database initializer. | ApolloSqlInitializationProperties; ApolloDataSourceScriptDatabaseInitializerFactory; ApolloDataSourceScriptDatabaseInitializer. |
| ConfigServerEurekaServerConfigure | Enables the embedded Eureka server (property `apollo.eureka.server.enabled`, default true). Adds a security filter chain for `/eureka/**` with optional HTTP Basic credentials. | Spring Security HttpSecurity; InMemoryUserDetailsManager; DaoAuthenticationProvider. |
| ConfigServiceHealthIndicator | Spring Boot health contributor. Probes the ConfigDB by reading one App page. | AppService (apollo-biz). |
| ConfigController | REST endpoint `/configs/{appId}/{clusterName}/{namespace}`. Resolves the effective release for the app and for public namespaces, merges them, compares release keys (304 Not Modified), optionally returns an incremental diff, and audits instance usage. | ConfigService; IncrementalSyncService; AppNamespaceServiceWithCache; NamespaceUtil; InstanceConfigAuditUtil; BizConfig; Gson; WebUtils; Release. |
| ConfigFileController | Serves configuration as properties, JSON or raw text under `/configfiles`. Keeps a weight-bounded Guava cache and invalidates it on release messages. Bypasses the cache when a gray rule applies. | ConfigController; NamespaceUtil; WatchKeysUtil; GrayReleaseRulesHolder; implements ReleaseMessageListener. |
| NotificationController | Deprecated v1 long-polling endpoint `/notifications`. Holds DeferredResults per watch key and completes them on release messages. | WatchKeysUtil; ReleaseMessageServiceWithCache; EntityManagerUtil; NamespaceUtil; ReleaseMessageKeyGenerator; implements ReleaseMessageListener. |
| NotificationControllerV2 | Long-polling endpoint `/notifications/v2` for multiple namespaces. Matches client notification ids against latest release messages and notifies waiting clients, in batches when many are waiting. | WatchKeysUtil; ReleaseMessageServiceWithCache; EntityManagerUtil; NamespaceUtil; BizConfig; Gson; CaseInsensitiveMultimapWrapper; DeferredResultWrapper; implements ReleaseMessageListener. |
| ClientAuthenticationFilter | Servlet filter for `/configs`, `/configfiles` and `/notifications`. Validates the timestamp and signature of requests against the app's access keys, in enforcing (FILTER) or observing (OBSERVER) mode. | BizConfig; AccessKeyUtil; Signature; WebUtils; Tracer. |
| ConfigService (interface) | Contract for loading a release for a client (`loadConfig`) and for looking up releases by release key. | Extends ReleaseMessageListener; returns Release. |
| AbstractConfigService | Template for the cluster, data center and default fallback order. Honors gray release rules before the latest active release. | GrayReleaseRulesHolder; ConfigConsts. |
| DefaultConfigService | Non-cached implementation that reads directly from the database. | ReleaseService; GrayReleaseRulesHolder. |
| ConfigServiceWithCache | Cached implementation using three Guava LoadingCaches (by message key, release id, release key). Records cache metrics and invalidates when messages arrive. | ReleaseService; ReleaseMessageService; BizConfig; MeterRegistry; GuavaCacheMetrics; ReleaseMessageKeyGenerator; Tracer. |
| IncrementalSyncService (interface) | Contract for computing configuration changes between two releases. | ConfigurationChange. |
| DefaultIncrementalSyncService | Computes ADDED, MODIFIED and DELETED changes and caches results per pair of release keys. | Guava Cache; ReleaseKeyPair (inner class). |
| AccessKeyServiceWithCache | In-memory cache of access keys per app. Periodically scans new or updated keys and rebuilds the cache to detect deletions. | AccessKeyRepository; BizConfig; AccessKeyMode; Tracer. |
| AppNamespaceServiceWithCache | In-memory cache of AppNamespaces, including a separate cache for public ones. Does incremental load by id and periodic rebuild. | AppNamespaceRepository; BizConfig; CaseInsensitiveMapWrapper; Tracer. |
| ReleaseMessageServiceWithCache | Cache of the latest ReleaseMessage per message key. Updated by listener callbacks and by a fallback scan thread. | ReleaseMessageRepository; BizConfig; implements ReleaseMessageListener. |
| AccessKeyUtil | Extracts the appId from the request path (including defensive handling of encoded and matrix path segments) and builds request signatures. | AccessKeyServiceWithCache; InputValidator; Signature. |
| InstanceConfigAuditUtil | Asynchronously records which client instance received which release, through a bounded queue and caches. | InstanceService; BizConfig; MeterRegistry; Instance; InstanceConfig. |
| NamespaceUtil | Strips the `.properties` suffix and normalizes namespace names to stored casing. | AppNamespaceServiceWithCache. |
| WatchKeysUtil | Builds the set of release-message keys (cluster, data center, default, public namespace) that a client must watch. | AppNamespaceServiceWithCache; ReleaseMessageKeyGenerator; ConfigConsts. |
| CaseInsensitiveMapWrapper | Map wrapper that lower-cases keys. | Used by AppNamespaceServiceWithCache. |
| CaseInsensitiveMultimapWrapper | Thread-safe case-insensitive multimap of watch keys to waiters. | Used by NotificationControllerV2. |
| DeferredResultWrapper | Wraps a Spring DeferredResult with timeout, namespace-name restoration and notification serialization. | ApolloConfigNotification; ResponseEntity. |

#### 4.1.2 Meta Service components (package `metaservice`)

| Component | Responsibility | Interactions |
|---|---|---|
| ApolloMetaServiceConfig | Configuration class for the meta service package. Registers a permissive `DefaultHttpFirewall` bean. | Imported by ConfigServiceApplication. |
| ServiceController | Endpoints `/services/config`, `/services/admin` and the deprecated `/services/meta`. Returns service instances for clients and the Portal. | DiscoveryService; ServiceNameConsts. |
| HomePageController | Root endpoint that lists all config and admin service instances. Active for non-Eureka profiles. | DiscoveryService. |
| DiscoveryService (interface) | Abstraction for discovering service instances. | ServiceDTO. |
| DefaultDiscoveryService | Eureka-backed discovery. Active when no other discovery profile is set. | EurekaClient; Tracer. |
| DatabaseDiscoveryService | Discovery backed by the ServiceRegistry table (profile `database-discovery`). | DatabaseDiscoveryClient. |
| KubernetesDiscoveryService | Reads fixed URLs from `apollo.config-service.url` and `apollo.admin-service.url` (profiles `kubernetes`, `custom-defined-discovery`). | BizConfig. |
| SpringCloudInnerDiscoveryService | Delegates to Spring Cloud DiscoveryClient (profiles consul, zookeeper, nacos). | DiscoveryClient. |

---

### 4.2 Apollo Admin Service container (apollo-adminservice)

| Component | Responsibility | Interactions |
|---|---|---|
| AdminServiceApplication | Spring Boot entry point. Loads `adminservice.properties`, enables aspects and transactions. | Scans ApolloCommonConfig, ApolloBizConfig and its own package. |
| ServletInitializer | WAR deployment bootstrap. | Registers AdminServiceApplication. |
| AdminServiceAutoConfiguration | Registers AdminServiceAuthenticationFilter on the URL patterns `/apollo/audit/*`, `/apps/*`, `/appnamespaces/*`, `/instances/*`, `/items/*`, `/items-search/*`, `/namespaces/*`, `/releases/*` and `/server/*`. | BizConfig. |
| AdminServiceAuthenticationFilter | Optional token check against `admin-service.access.tokens` (Authorization header), enabled by `admin-service.access.control.enabled`. | BizConfig. |
| AdminServiceHealthIndicator | Health probe that reads one App page. | AppService. |
| PreAcquireNamespaceLock | Marker annotation for methods that must lock the namespace. | Read by both lock aspects. |
| NamespaceAcquireLockAspect | Before advice that acquires the per-namespace edit lock. Fails if another user holds it. | NamespaceLockService; NamespaceService; ItemService; BizConfig; ItemDTO; ItemChangeSets. |
| NamespaceUnlockAspect | After advice that releases the lock when the namespace no longer differs from its latest release. | NamespaceLockService; NamespaceService; ItemService; ReleaseService; BizConfig. |
| AppController | CRUD for apps. Optionally auto-provisions a default access key. | AppService; AdminService; AccessKeyService; BizConfig; UniqueKeyGenerator. |
| AppNamespaceController | CRUD for app namespaces, public namespace queries and usage counts. | AppNamespaceService; NamespaceService. |
| ClusterController | CRUD for clusters. Blocks deletion of the default cluster. | ClusterService. |
| NamespaceController | CRUD and queries for namespaces, including find-by-item and publish info. | NamespaceService. |
| NamespaceBranchController | Gray release branch lifecycle and gray rules. Sends release messages after rule changes. | NamespaceBranchService; NamespaceService; MessageSender; ReleaseMessageKeyGenerator; GrayReleaseRuleItemTransformer. |
| NamespaceLockController | Reports the current lock owner of a namespace. | NamespaceLockService; NamespaceService; BizConfig. |
| ItemController | CRUD for items with commit creation, item limits and search. | ItemService; NamespaceService; CommitService; ReleaseService; BizConfig; ConfigChangeContentBuilder. |
| ItemSetController | Applies a change set of create, update and delete items. | ItemSetService. |
| ReleaseController | Publish, gray publish, merge-and-publish, rollback and release queries. Emits release messages. | ReleaseService; NamespaceService; NamespaceBranchService; MessageSender. |
| ReleaseHistoryController | Pageable release history queries. | ReleaseHistoryService. |
| CommitController | Commit history queries, optionally by key. | CommitService. |
| InstanceConfigController | Instance queries by release, namespace and releases-not-in. | InstanceService; ReleaseService. |
| AccessKeyController | Create, list, enable, disable and delete access keys. | AccessKeyService. |
| ServerConfigController | Manage ConfigDB ServerConfig rows. | ServerConfigService. |
| IndexController | Returns the string "apollo-adminservice". | None. |

---

### 4.3 Apollo Portal container (apollo-portal)

#### 4.3.1 Bootstrap and configuration

| Component | Responsibility | Interactions |
|---|---|---|
| PortalApplication | Spring Boot entry point. Loads `portal.properties`. | Scans ApolloCommonConfig, PortalApplication and PortalOpenApiConfig packages. |
| ServletInitializer | WAR deployment bootstrap. | Registers PortalApplication. |
| PortalAssemblyConfiguration | `assembly` profile: Portal data source properties and SQL initializer. | ApolloDataSourceScriptDatabaseInitializerFactory; ApolloSqlInitializationProperties. |
| PortalOpenApiConfig | Scans OpenAPI packages. Relaxes Tomcat path and query characters through a nested PortalWebMvcConfig. | Extends WebMvcConfig. |
| PortalConfig | Typed accessors for portal settings (environments, meta servers, timeouts, super admins, e-mail, webhooks, token limits). Backed by database properties. | PortalDBPropertySource; Env; Organization; SystemRoleManagerService. |
| PortalDBPropertySource | Loads the Portal ServerConfig table into the Spring Environment. Runs an H2 init script under the `h2` profile. | ServerConfigRepository; DataSource. |
| SpringSessionConfig | JSON serialization for Spring Session (JDBC or Redis). | Jackson; SecurityJackson2Modules. |
| SessionStoreAutoConfigurationImportFilter | Selects session auto-configurations by `spring.session.store-type`. | Environment. |
| PortalSettings | Maintains the list of environments and a periodic health check. Marks an environment down after two consecutive failures. | PortalConfig; PortalMetaDomainService; AdminServiceAPI.HealthAPI. |

#### 4.3.2 Environment and remote access

| Component | Responsibility | Interactions |
|---|---|---|
| Env | Dynamic environment value type with normalization (for example PROD to PRO). | Used across the portal. |
| PortalMetaServerProvider (interface), DatabasePortalMetaServerProvider, DefaultPortalMetaServerProvider | Providers of meta server addresses. The database provider reads PortalConfig. The default provider reads the properties file `apollo-env.properties`, OS environment variables and system properties. | PortalConfig; KeyValueUtils; ResourceUtils. |
| PortalMetaDomainService | Resolves and caches the meta address per environment. Picks a reachable address from a comma-separated list and refreshes it periodically. | PortalMetaServerProvider implementations; NetUtil; Tracer. |
| AdminServiceAddressLocator | Caches the admin service list per environment and refreshes it from the meta server. | PortalSettings; RestTemplateFactory; PortalMetaDomainService; PortalConfig. |
| RestTemplateFactory | Builds a pooled Apache HttpClient RestTemplate with audit header propagation. | PortalConfig; ApolloAuditHttpInterceptor; HttpMessageConverters. |
| RetryableRestTemplate | Calls admin services with retry over multiple instances and attaches per-environment access tokens. | AdminServiceAddressLocator; RestTemplateFactory; PortalMetaDomainService; PortalConfig; Tracer. |
| API | Abstract base holding RetryableRestTemplate. | RetryableRestTemplate. |
| AdminServiceAPI | Facade of nested clients: HealthAPI, AppAPI, NamespaceAPI, ItemAPI, ClusterAPI, AccessKeyAPI, ReleaseAPI, CommitAPI, NamespaceLockAPI, InstanceAPI, NamespaceBranchAPI, ReleaseHistoryAPI, ServerConfigAPI. | API; RetryableRestTemplate; DTOs from apollo-common; audit annotation on mutating calls. |

#### 4.3.3 Application services

| Component | Responsibility | Interactions |
|---|---|---|
| AppService | App lifecycle in the Portal DB and remote creation. Initializes roles and publishes events. | AppAPI; AppRepository; ClusterService; AppNamespaceService; RoleInitializationService; RolePermissionService; FavoriteService; UserService; PortalSettings; ApolloAuditLogApi. |
| AppNamespaceService | AppNamespace persistence, global uniqueness checks, name-length and format validation, role initialization and deletion. | AppNamespaceRepository; RoleInitializationService; AppService; RolePermissionService. |
| AppNamespaceDeletionService | Multi-environment deletion, cleanup and deletion check of an AppNamespace. | AppNamespaceService; PortalSettings; NamespaceAPI; ApplicationEventPublisher. |
| ClusterService | Cluster operations through admin service and role setup. | ClusterAPI; RoleInitializationService; RolePermissionService. |
| NamespaceService | Namespace BO assembly (items versus latest release), usage, publish info, role assignment. Uses a thread pool. | NamespaceAPI; ItemService; ReleaseService; AppNamespaceService; InstanceService; NamespaceBranchService; RolePermissionService; AdditionalUserInfoEnrichService; ClusterService; PortalConfig; PortalSettings. |
| NamespaceBranchService | Gray branch create, rules, delete and merge. | ItemsComparator; NamespaceService; ItemService; NamespaceBranchAPI; ReleaseService. |
| NamespaceLockService | Lock owner and emergency publish flag lookup. | NamespaceLockAPI; PortalConfig. |
| ItemService | Item operations including text resolution, sync, revoke and compare. | NamespaceAPI; ItemAPI; ReleaseAPI; ConfigTextResolver (fileTextResolver, propertyResolver). |
| ReleaseService | Publish, gray-deletion publish, update-and-publish, rollback and release comparison. | ReleaseAPI; Tracer; ReleaseCompareResult. |
| ReleaseHistoryService | Builds ReleaseHistoryBO from DTOs with display names. | ReleaseHistoryAPI; ReleaseService; AdditionalUserInfoEnrichService. |
| CommitService | Commit lookups with user enrichment. | CommitAPI; AdditionalUserInfoEnrichService. |
| InstanceService | Instance queries. | InstanceAPI. |
| AccessKeyService | Access key management. | AccessKeyAPI; Tracer. |
| ServerConfigService | Portal DB and ConfigDB ServerConfig management. | ServerConfigRepository; ServerConfigAPI. |
| FavoriteService | Favorite apps per user. | FavoriteRepository; UserService. |
| GlobalSearchService | Cross-environment search of item key and value. | ItemAPI; PortalSettings. |
| ConfigsExportService | Writes zipped exports of apps, app namespaces, clusters and namespaces. | AppService; ClusterService; NamespaceService; AppNamespaceService; PortalSettings; UnifiedPermissionValidator; ConfigFileUtils. |
| ConfigsImportService | Imports zip data or single files in parallel with failure aggregation. | ItemService; AppService; ClusterService; NamespaceService; AppNamespaceService; RoleInitializationService; ApplicationEventPublisher. |
| RoleInitializationService (interface) | Contract for creating roles and permissions. Default implementation is DefaultRoleInitializationService. | RolePermissionService. |
| RolePermissionService (interface) | Contract for roles, permissions and user assignment. Default implementation is DefaultRolePermissionService. | Repositories; UserService. |
| SystemRoleManagerService | System roles (CreateApplication, ManageUsers, ManageAppMaster) and their feature switches. Initializes roles at startup. | RolePermissionService; PortalConfig; RoleInitializationService. |
| UserTokenService | Personal access token lifecycle (create, rotate, revoke, delete, authenticate, scope parsing). Stores only a SHA-256 hash. | UserTokenRepository; UserTokenAuditRepository; UserService; PortalPermissionValidators; PortalConfig. |
| AdditionalUserInfoEnrichService (interface), AdditionalUserInfoEnrichServiceImpl | Applies enrichers to adapters, filling display names for user ids. | UserService; AdditionalUserInfoEnricher. |
| UserDisplayNameEnricher | Enricher that sets display names. | UserInfoEnrichedAdapter. |
| UserInfoEnrichedAdapter, AppDtoUserInfoEnrichedAdapter, BaseDtoUserInfoEnrichedAdapter, OpenAppDtoUserInfoEnrichedAdapter | Adapters exposing up to three user ids on different DTO types. | AppDTO; BaseDTO; OpenAppDTO. |

#### 4.3.4 Event, notification and text components

| Component | Responsibility | Interactions |
|---|---|---|
| AppCreationEvent, AppDeletionEvent, AppInfoChangedEvent, AppNamespaceCreationEvent, AppNamespaceDeletionEvent | Spring application events carrying App or AppNamespace. | Published by services and controllers. |
| ConfigPublishEvent | Event with a fluent builder for publish, gray, rollback and merge details. | ConfigPublishListener. |
| CreationListener | Propagates created Apps and AppNamespaces to all active environments. | PortalSettings; AppAPI; NamespaceAPI. |
| DeletionListener | Propagates App deletion to environments. | PortalSettings; AppAPI. |
| AppInfoChangedListener | Propagates App updates to environments. | PortalSettings; AppAPI. |
| ConfigPublishListener | Asynchronous post-publish tasks. Sends webhook, e-mail and MQ notification. | ReleaseHistoryService; EmailService; email builders; ConfigReleaseWebhookNotifier; MQService; PortalConfig. |
| ConfigPublishEmailBuilder, NormalPublishEmailBuilder, GrayPublishEmailBuilder, RollbackEmailBuilder, MergeEmailBuilder | Template-based HTML e-mail builders with HTML escaping of interpolated values. Recipients are collected from role users. | RolePermissionService; ReleaseService; AppNamespaceService; UserService; PortalConfig. |
| ConfigReleaseWebhookNotifier | POSTs release history to configured webhook URLs. | RestTemplateFactory. |
| ConfigTextResolver (interface), PropertyResolver, FileTextResolver | Convert pasted text into ItemChangeSets. PropertyResolver handles key=value, comments and blank lines. FileTextResolver treats the whole text as one `content` item. | ItemDTO; ItemChangeSets. |
| ItemsComparator | Computes change sets between two item lists, ignoring comments and blanks. | BeanUtils. |

#### 4.3.5 Security, identity and SPI components

| Component | Responsibility | Interactions |
|---|---|---|
| AuthConfiguration | Profile-driven security (`auth`, `ldap`, `oidc`, default). Defines filter chains, user stores, CSRF handling and the validator that rejects an unconfigured portal. | Spring Security; UserTokenAuthenticationFilter; SPI beans; JdbcUserDetailsManager; LDAP and OIDC classes. |
| AuthFilterConfiguration | Registers filters (UserTokenAuthenticationFilter, ConsumerAuthenticationFilter, UserTypeResolverFilter, PortalUserSessionFilter) in a fixed order. | UserTokenService; ConsumerAuthUtil; ConsumerAuditUtil. |
| EmailConfiguration, MQConfiguration, RoleConfiguration | SPI default wiring for e-mail, MQ, and role services. | DefaultEmailService; DefaultMQService; DefaultRoleInitializationService; DefaultRolePermissionService. |
| UserTokenAuthenticationFilter | Authenticates `apollo_pat_` bearer tokens on `/openapi/`, applies rate limiting and auditing, and sets the security context. | UserTokenService; UserTokenAuthUtil; UserTokenAuditUtil; UserTokenAuthenticationToken. |
| UserTokenAuthenticationToken | Spring Security authentication object for user tokens. | UserToken. |
| ConsumerAuthenticationFilter | Authenticates consumer tokens on `/openapi/*`, with rate limiting. Skips if already authenticated by portal session or user token. | ConsumerAuthUtil; ConsumerAuditUtil; UserTokenAuthUtil. |
| PortalUserSessionFilter | Detects portal-session callers of OpenAPI and handles expired sessions. | SecurityContextHolder; Environment. |
| UserTypeResolverFilter | Resolves the caller type (USER, USER_TOKEN, CONSUMER, ANONYMOUS) into a thread-local. | UserIdentityContextHolder; UserIdentityConstants. |
| UserIdentityContextHolder, UserIdentityConstants | Thread-local holder and constants of the auth type. | Read by validators and controllers. |
| PermissionValidator (interface), AbstractPermissionValidator | Contract and shared logic for permission checks. | Permission; RoleUtils; Env. |
| UserPermissionValidator | Permission checks for portal users. | UserInfoHolder; RolePermissionService; PortalConfig; AppNamespaceService; SystemRoleManagerService. |
| UserTokenPermissionValidator | User checks intersected with token scope. | UserPermissionValidator; UserTokenService; UserTokenAuthUtil; RolePermissionService. |
| ConsumerPermissionValidator | Permission checks for consumers. | ConsumerRolePermissionService; ConsumerAuthUtil. |
| UnifiedPermissionValidator | Facade delegating to the right validator by auth type. Referenced in SpEL by `@PreAuthorize`. | UserPermissionValidator; UserTokenPermissionValidator; ConsumerPermissionValidator. |
| UserInfoHolder, UserService, LogoutHandler, SsoHeartbeatHandler, EmailService, MQService | SPI interfaces for pluggable identity, e-mail and messaging. | Implemented by default, LDAP, OIDC and Spring Security classes. |
| DefaultUserInfoHolder, DefaultUserService, DefaultLogoutHandler, DefaultSsoHeartbeatHandler, DefaultEmailService, DefaultMQService | Default SPI implementations (single user "apollo", SMTP e-mail, no-op MQ). | PortalConfig; SMTP. |
| SpringSecurityUserInfoHolder, SpringSecurityUserService, ApolloPasswordEncoderFactory, PasswordEncoderAdapter | Form-login user store using the Users and Authorities tables, with delegating password encoders. | UserRepository; AuthorityRepository; PasswordEncoder. |
| ApolloLdapAuthenticationProvider, FilterLdapByGroupUserSearch, LdapUserService | LDAP authentication, group-restricted user search and user directory lookup. | LdapExtendProperties; LdapTemplate; BindAuthenticator. |
| LdapProperties, LdapExtendProperties, LdapMappingProperties, LdapGroupProperties | Configuration properties for LDAP connection, mapping and group. | Spring Boot properties binding. |
| OidcUserInfoHolder, OidcUserInfoUtil, OidcAuthenticationSuccessEventListener, OidcLocalUserService, OidcLocalUserServiceImpl, OidcLogoutHandler, ExcludeClientCredentialsClientRegistrationRepository, PlaceholderPasswordEncoder, OidcExtendProperties | OIDC login and resource-server support. Extracts user id and display name from claims, creates local user records on login, and excludes client-credentials registrations from login. | OAuth2 clients; JdbcUserDetailsManager; UserRepository. |
| AuthUserPasswordChecker (implements UserPasswordChecker), CheckResult | Password strength rules and a configurable block list. | PortalConfig. |
| ApolloAuditLogQueryApiPortalPreAuthorizer | Restricts audit log queries to super admins when auditing is enabled. | UnifiedPermissionValidator. |
| ApolloAuditOperatorPortalSupplier | Supplies the current portal user name as the audit operator. | UserInfoHolder. |

#### 4.3.6 Web controllers (UI-facing, mostly deprecated in favor of OpenAPI)

| Component | Responsibility | Interactions |
|---|---|---|
| AppController | Apps list, create, update, delete, nav tree and missing environments. | AppService; PortalSettings; RolePermissionService; RoleInitializationService; AdditionalUserInfoEnrichService. |
| ClusterController | Create, delete and load clusters. | ClusterService; UserInfoHolder. |
| NamespaceController | Namespace and AppNamespace management, usage, publish info, missing namespaces. | NamespaceService; AppNamespaceService; AppNamespaceDeletionService; RoleInitializationService; AdminServiceAPI.NamespaceAPI. |
| NamespaceBranchController | Gray branch UI endpoints. | NamespaceBranchService; ReleaseService; PortalConfig; ApplicationEventPublisher. |
| NamespaceLockController | Lock owner and lock info. | NamespaceLockService. |
| ItemController | Item edit, text modify, sync, diff, syntax check and revoke. | ItemService; NamespaceService; NamespaceTextSyntaxChecker. |
| ReleaseController | Release, gray release, compare, rollback. | ReleaseService; NamespaceBranchService; PortalConfig; ApplicationEventPublisher. |
| ReleaseHistoryController | Release history query. | ReleaseHistoryService. |
| CommitController | Commit history query. | CommitService. |
| InstanceController | Instance queries with read-access decision (allow, hide, deny). | InstanceService; ReleaseService; validators; UserInfoHolder. |
| AccessKeyController | Access key CRUD (deprecated). | AccessKeyService. |
| ConsumerController | Consumer creation, token and role assignment. | ConsumerService; UserInfoHolder. |
| ConfigsExportController, ConfigsImportController | Export and import endpoints. | ConfigsExportService; ConfigsImportService; NamespaceService. |
| EnvController | Lists active environments. | PortalSettings. |
| FavoriteController | Favorite apps. | FavoriteService. |
| GlobalSearchController | Cross-environment item search for super admins. | GlobalSearchService; PortalConfig. |
| SearchController | App search by id, name or item. | AppService; NamespaceService; PortalSettings. |
| OrganizationController | Lists organizations. | PortalConfig. |
| PageSettingController | Page settings (wiki address and private namespace flag). | PortalConfig. |
| PermissionController | Permission checks, role assignment and removal at app, namespace, cluster and system levels. | RolePermissionService; RoleInitializationService; SystemRoleManagerService; UserService. |
| PrefixPathController | Returns context path. | ServletContext. |
| ServerConfigController | Portal and Config DB server config. | ServerConfigService. |
| SignInController | Renders login page with a CSRF input. | CsrfToken. |
| SsoHeartbeatController | SSO heartbeat page. | SsoHeartbeatHandler. |
| SystemInfoController | System information and health proxy. | PortalSettings; RestTemplateFactory; PortalMetaDomainService. |
| UserInfoController | Current user, logout, user search, create, update, enable. | UserInfoHolder; UserService; LogoutHandler; AuthUserPasswordChecker. |

#### 4.3.7 OpenAPI components (package `openapi`)

| Component | Responsibility | Interactions |
|---|---|---|
| AccessKeyController, AppController, ClusterController, EnvController, InstanceController, ItemController, NamespaceBranchController, NamespaceController, OrganizationController, PermissionController, ReleaseController, UserController (package `v1.controller`) | Implementations of generated `*ManagementApi` interfaces. Each resolves the operator by auth type and checks permission. | UnifiedPermissionValidator; the corresponding OpenApi service; UserInfoHolder; UserService; ApolloAuditLog annotations. |
| PortalManagementController | Portal-only operations: user token lifecycle, audit queries, consumers, favorites, search, release history, server config, system info, import and export. | UserTokenService; ApolloAuditLogApi; ConsumerService; GlobalSearchService; ConfigsExportService; ConfigsImportService; ServerConfigService. |
| UserTokenOpenApiController | Reports the capabilities and action catalog of the current user token. | UserTokenService; UserTokenAuthUtil. |
| OpenApiOperatorResolver | Resolves the operator from user or consumer identity. | UserInfoHolder; UserService. |
| AccessKeyOpenApiService, AppOpenApiService, ClusterOpenApiService, EnvOpenApiService, ItemOpenApiService, NamespaceOpenApiService, OrganizationOpenApiService, PermissionOpenApiService | Interfaces of OpenAPI service layer. | Implemented by Server* classes below. |
| ServerAccessKeyOpenApiService, ServerAppOpenApiService, ServerClusterOpenApiService, ServerEnvOpenApiService, ServerItemOpenApiService, ServerNamespaceManagementOpenApiService, ServerOrganizationOpenApiService, ServerPermissionOpenApiService | Implementations that delegate to portal services. | AccessKeyService; AppService; ClusterService; PortalSettings; ItemService; NamespaceService; PortalConfig; RolePermissionService; OpenApiModelConverters. |
| OpenApiModelConverters | Converts between internal and OpenAPI models with ISO date formatting. | BeanUtils; DTOs and BOs. |
| ConsumerService | Consumer, token, role and audit management. Tokens are SHA-256 over app id, timestamp and salt. | ConsumerTokenRepository; ConsumerRepository; ConsumerAuditRepository; ConsumerRoleRepository; RolePermissionService; UserService; RoleRepository; PortalConfig. |
| ConsumerRolePermissionService | Consumer permission checks. | PermissionRepository; ConsumerRoleRepository; RolePermissionRepository. |
| ConsumerAuthUtil, ConsumerAuditUtil, UserTokenAuthUtil, UserTokenAuditUtil | Request attribute storage of consumer id or user token, and asynchronous batched audit of non-GET calls. | ConsumerService; UserTokenService. |

#### 4.3.8 Persistence, entities and utilities

| Component | Responsibility | Interactions |
|---|---|---|
| Repositories (Portal) | AppNamespaceRepository, AppRepository, AuthorityRepository, FavoriteRepository, PermissionRepository, RolePermissionRepository, RoleRepository, ServerConfigRepository, UserRepository, UserRoleRepository, UserTokenAuditRepository, UserTokenRepository: Spring Data JPA access to the PortalDB. | Used by services. |
| Repositories (OpenAPI) | ConsumerAuditRepository, ConsumerRepository, ConsumerRoleRepository, ConsumerTokenRepository. | Used by ConsumerService. |
| Persistent objects (po) | Authority, Favorite, Permission, Role, RolePermission, ServerConfig, UserPO, UserRole, UserToken, UserTokenAudit. | JPA mapped. |
| Consumer entities | Consumer, ConsumerAudit, ConsumerRole, ConsumerToken. | JPA mapped. |
| Business objects (bo) | AppNamespaceDeletionCheckBO, AppNamespaceEnvDeletionStatusBO, ConfigBO, Email, ItemBO, KVEntity, NamespaceBO, ReleaseBO, ReleaseHistoryBO, UserInfo. | Used between services and controllers. |
| Request models | AppModel, NamespaceCreationModel, NamespaceGrayDelReleaseModel, NamespaceReleaseModel, NamespaceSyncModel, NamespaceTextModel, Verifiable. | Validated input. |
| View objects (vo) | AppRolesAssignedUsers, Change, ClusterNamespaceRolesAssignedUsers, EnvClusterInfo, EnvironmentInfo, ItemDiffs, ItemInfo, LockInfo, NamespaceEnvRolesAssignedUsers, NamespaceIdentifier, NamespaceRolesAssignedUsers, NamespaceUsage, Number, Organization, PageSetting, PermissionCondition, ReleaseCompareResult, SystemInfo; consumer: ConsumerCreateRequestVO, ConsumerInfo; usertoken: UserTokenCapability, UserTokenCreateRequest, UserTokenCurrentCapability, UserTokenInfo, UserTokenNamespaceScope, UserTokenOpenApiAction, UserTokenOperation, UserTokenScope. | Response and scope data holders. |
| ChangeType, PermissionType, RoleType, TracerEventType | Enumerations and constants. | Used across services. |
| Utilities | ConfigFileUtils, ConfigToFileUtils, KeyValueUtils, NamespaceBOUtils, NamespaceTextSyntaxChecker, RelativeDateFormat, RoleUtils. | File-name conventions, role naming, syntax validation and relative time formatting. |

---

### 4.4 Shared library components

#### 4.4.1 Apollo Biz (apollo-biz)

| Component | Responsibility | Interactions |
|---|---|---|
| ApolloBizConfig | Component-scan and auto-configuration root. | Imported by Admin and Config Service. |
| ApolloBizAssemblyConfiguration | Provides the `spring.config-datasource` properties under profile `assembly`. | DataSourceProperties. |
| WebSecurityConfig | Basic security for admin and config services (HTTP Basic, CSRF disabled, in-memory users). | Spring Security. |
| BizConfig | Typed server settings, refreshed from ServerConfig (limits, intervals, switches). | BizDBPropertySource; RefreshableConfig. |
| BizDBPropertySource | Loads ConfigDB ServerConfig, applying default, data center and cluster precedence. | ServerConfigRepository; Foundation. |
| ApolloEurekaClientConfig | Eureka client config using URLs from BizConfig. Switches registry fetch on after startup. | BizConfig; RefreshScope. |
| GrayReleaseRulesHolder | Cache of gray rules (forward and reverse index). Refreshed on release messages and periodic scan. | GrayReleaseRuleRepository; BizConfig; GrayReleaseRuleCache; ReleaseMessageKeyGenerator. |
| GrayReleaseRuleCache | Cached rule snapshot with client matching. | GrayReleaseRuleItemDTO. |
| MessageSender (interface), DatabaseMessageSender | Persists release messages into the ReleaseMessage table and cleans older duplicates. | ReleaseMessageRepository; Topics. |
| ReleaseMessageScanner | Polls ReleaseMessage by increasing id, tracking gaps, and notifies listeners. | ReleaseMessageRepository; BizConfig; ReleaseMessageListener. |
| ReleaseMessageListener, Topics | Listener contract and topic constant `apollo-release`. | Implemented by config service components. |
| ServiceInstance, DatabaseServiceRegistry, DatabaseServiceRegistryImpl | Database-based registration. | ServiceRegistryService. |
| DatabaseDiscoveryClient, DatabaseDiscoveryClientImpl, DatabaseDiscoveryClientAlwaysAddSelfInstanceDecoratorImpl, DatabaseDiscoveryClientMemoryCacheDecoratorImpl | Layered discovery with self-instance guarantee and in-memory cache. | ServiceRegistryService; ApolloServiceDiscoveryProperties. |
| ApolloServiceRegistryAutoConfiguration, ApolloServiceDiscoveryAutoConfiguration | Conditional auto-configuration for registry and discovery. | Beans below. |
| ApolloServiceRegistryProperties, ApolloServiceDiscoveryProperties | Settings (`apollo.service.registry`, `apollo.service.discovery`). | InetUtils; ServletContext. |
| ApolloServiceRegistryHeartbeatApplicationRunner, ApolloServiceRegistryDeregisterApplicationListener, ApolloServiceRegistryClearApplicationRunner | Heartbeat registration, deregistration at shutdown, and daily purging of stale rows. | DatabaseServiceRegistry; ServiceRegistryService. |
| Services | AccessKeyService, AdminService, AppNamespaceService, AppService, AuditService, ClusterService, CommitService, InstanceService, ItemService, ItemSetService, NamespaceBranchService, NamespaceLockService, NamespaceService, ReleaseHistoryService, ReleaseMessageService, ReleaseService, ServerConfigService, ServiceRegistryService: transactional business logic of the ConfigDB. ReleaseService implements merge, gray and rollback logic. ReleaseHistoryService prunes history in the background. ItemService validates lengths and syntax. | The corresponding repositories; AuditService; BizConfig; MessageSender; each other (with `@Lazy` to break cycles). |
| Repositories | AccessKeyRepository, AppNamespaceRepository, AppRepository, AuditRepository, ClusterRepository, CommitRepository, GrayReleaseRuleRepository, InstanceConfigRepository, InstanceRepository, ItemRepository, NamespaceLockRepository, NamespaceRepository, PrivilegeRepository, ReleaseHistoryRepository, ReleaseMessageRepository, ReleaseRepository, ServerConfigRepository, ServiceRegistryRepository. | Spring Data JPA. |
| Entities | AccessKey, Audit, Cluster, Commit, GrayReleaseRule, Instance, InstanceConfig, Item, Namespace, NamespaceLock, Privilege, Release, ReleaseHistory, ReleaseMessage, ServerConfig, ServiceRegistry; JpaMapFieldJsonConverter for JSON map columns. | JPA mapped. Most extend the common BaseEntity with soft delete. |
| ConfigChangeContentBuilder, EntityManagerUtil, ReleaseKeyGenerator, ReleaseMessageKeyGenerator | Commit change set JSON, EntityManager closing for long polling, release key and message key generation. | Item; UniqueKeyGenerator; ConfigConsts. |

#### 4.4.2 Apollo Common (apollo-common)

| Component | Responsibility | Interactions |
|---|---|---|
| ApolloCommonConfig | Auto-configuration, component scan and a rejected-request handler returning 400. | Imported by all three containers. |
| RepositoryAspect | Wraps every Spring Data repository call in a tracer transaction. | Tracer. |
| ConditionalOnProfile, ConditionalOnMissingProfile, OnProfileCondition | Profile-based bean conditions. | Used by DefaultDiscoveryService and AuthConfiguration. |
| RefreshableConfig, RefreshablePropertySource | Periodically refreshes database-backed properties into the Environment. | Subclassed by BizConfig and PortalConfig. |
| AccessKeyMode, ApolloServer, GsonType, NamespaceBranchStatus, ReleaseOperation, ReleaseOperationContext | Shared constants and Gson types. | Used widely. |
| ApolloInfoController | `/apollo/net`, `/apollo/server`, `/apollo/version`. | Foundation; ApolloServer. |
| CharacterEncodingFilterConfiguration, HttpMessageConverterConfiguration, WebMvcConfig | UTF-8 filter, Gson-based message converters, pageable resolver and static caching. | Spring MVC. |
| GlobalDefaultExceptionHandler | Maps exceptions to JSON error responses. | Tracer; exception classes. |
| ApolloDataSourceScriptDatabaseInitializer, ApolloDataSourceScriptDatabaseInitializerFactory, ApolloSqlInitializationProperties | Initialization of the databases from SQL scripts (used in assembly mode). | DataSource; DatabaseInitializationSettings. |
| DTOs | AccessKeyDTO, AppDTO, AppNamespaceDTO, BaseDTO, ClusterDTO, CommitDTO, GrayReleaseRuleDTO, GrayReleaseRuleItemDTO, InstanceConfigDTO, InstanceDTO, ItemChangeSets, ItemDTO, ItemInfoDTO, NamespaceDTO, NamespaceLockDTO, PageDTO, ReleaseDTO, ReleaseHistoryDTO. | Data contract between Portal and Admin Service. |
| Entities | App, AppNamespace, BaseEntity (audit columns, soft delete, domain events for audit), EntityPair. | JPA. |
| Exceptions and responses | AbstractApolloHttpException, BadRequestException, BeanUtilsException, NotFoundException, ServiceException; MultiResponseEntity, RichResponseEntity, SearchResponseEntity. | Used by controllers and services. |
| H2Function, SqlFunctionsMetadataBuilderContributor | Hibernate and H2 SQL function support. | Hibernate. |
| Utilities | BeanUtils, ExceptionUtils, GrayReleaseRuleItemTransformer, InputValidator, NamespaceContentSyntaxValidator, RequestPrecondition, UniqueKeyGenerator, WebUtils. | Shared helpers. NamespaceContentSyntaxValidator validates JSON and YAML strictly. |

#### 4.4.3 Apollo Audit modules

| Component | Responsibility | Interactions |
|---|---|---|
| ApolloAuditLog, ApolloAuditLogDataInfluence, ApolloAuditLogDataInfluenceTable, ApolloAuditLogDataInfluenceTableField, OpType | Annotations and operation enum (CREATE, UPDATE, DELETE, RPC) that mark audited methods and fields. | Read by ApolloAuditSpanAspect and ApolloAuditUtil. |
| ApolloAuditLogApi, ApolloAuditLogRecordApi, ApolloAuditLogQueryApi | API for recording and querying audit logs. | Implemented by the JPA and no-op classes. |
| ApolloAuditLogDTO, ApolloAuditLogDetailsDTO, ApolloAuditLogDataInfluenceDTO, ApolloAuditLogDataInfluenceEvent | Audit data transfer objects and the data-influence event. | Published by BaseEntity. |
| ApolloAuditSpanAspect | Around advice on `@ApolloAuditLog` methods; opens a span and records data influences from annotated arguments. | ApolloAuditLogApi; ApolloAuditConstants. |
| ApolloAuditHttpInterceptor | Injects trace headers into outgoing HTTP requests. | ApolloAuditTraceContext. |
| ApolloAuditLogApiJpaImpl | Persistent implementation. | ApolloAuditLogService; ApolloAuditLogDataInfluenceService; ApolloAuditTraceContext; ApolloAuditUtil. |
| ApolloAuditLogApiNoOpImpl | No-op implementation when auditing is disabled. | None. |
| ApolloAuditTraceContext, ApolloAuditTracer, ApolloAuditScope, ApolloAuditScopeManager, ApolloAuditSpan, ApolloAuditSpanContext | Request-scoped tracing model with parent and follows-from relations. | RequestContextHolder; ApolloAuditOperatorSupplier. |
| ApolloAuditConstants | Header names and constants. | Used by tracer. |
| ApolloAuditController | `/apollo/audit` query endpoints, protected by a pre-authorizer. | ApolloAuditLogApi; ApolloAuditProperties; ApolloAuditLogQueryApiPreAuthorizer. |
| ApolloAuditLog (entity), ApolloAuditLogDataInfluence (entity), BaseEntity | JPA entities for tables AuditLog and AuditLogDataInfluence. | Repositories. |
| ApolloAuditLogRepository, ApolloAuditLogDataInfluenceRepository | JPA access. | Services. |
| ApolloAuditLogService, ApolloAuditLogDataInfluenceService | Persist and query logs. | Repositories. |
| ApolloAuditLogDataInfluenceEventListener | Converts domain events into data-influence records. | ApolloAuditLogApi. |
| ApolloAuditLogQueryApiPreAuthorizer, ApolloAuditOperatorSupplier, ApolloAuditLogQueryApiDefaultPreAuthorizer, ApolloAuditOperatorDefaultSupplier | SPI and defaults for query authorization and operator resolution. | Overridden by portal classes. |
| ApolloAuditUtil | Id generation, reflection helpers and entity-to-DTO mapping. | Entities; DTOs. |
| ApolloAuditProperties, ApolloAuditRegistrar | Property `apollo.audit.log.enabled` and entity package registration. | AutoConfigurationPackages. |
| ApolloAuditAutoConfiguration, ApolloAuditNoOpAutoConfiguration | Starter configurations. The first is active when auditing is enabled and the second when disabled. | Beans above. |

---

### 4.5 Assembly, build tool and test client

| Component | Responsibility | Interactions |
|---|---|---|
| ApolloApplication (apollo-assembly) | Starts a parent common context, then Config Service, Admin Service and Portal contexts as children, each with profile `assembly`. Excludes data source auto-configuration and Eureka client. | SpringApplicationBuilder; ConfigServiceApplication; AdminServiceApplication; PortalApplication; RefreshScope. |
| ApolloSqlConverter | Entry point that renders SQL templates into three profile variants (mysql-default, mysql-database-not-specified, h2-default). | ApolloSqlConverterUtil; Freemarker; the converters below. |
| ApolloSqlConverterUtil | Locates the repository, parses templates and splits SQL statements. | SqlTemplate; SqlStatement; SqlTemplateGist. |
| ApolloMysqlDefaultConverterUtil | Produces MySQL output with the right database name. | SqlTemplate; SqlTemplateContext. |
| ApolloH2ConverterUtil | Converts MySQL DDL into H2-compatible SQL. | SqlStatement. |
| SqlStatement, SqlTemplate, SqlTemplateContext, SqlTemplateGist | Immutable value and builder classes. | Used by converters. |
| UiRegressionClient (e2e) | Sample client built on the Apollo client SDK, printing the `qa3ui.number` value and its changes for UI regression testing. | Config; ConfigService. |