% 3.1 — Architecture Overview – Component Diagram
# 3.1 Architecture Overview: Component Diagram

## 3.1.1 Purpose and Scope of this Section

This section gives the component view of the mall e-commerce code base. It shows which deployable modules and shared libraries exist, which internal components each module is made of, and which external systems each module talks to. Every element was derived from the supplied Java sources (imports, annotations, bean wiring, package names). No build descriptors (`pom.xml`), configuration files (`application.yml`, `generatorConfig.xml`) or MyBatis XML mapper files were supplied. Module-to-module dependencies are therefore inferred from `import` statements and component-scan settings. The technology behind the relational data store is only known to be accessed through MyBatis, and the code does not name the database vendor.

The section has six diagrams: one for the whole system, one for the three shared libraries, and one for each of the four application modules. Where a module contains too many classes for one readable figure (mall-admin has 31 controllers, 31 service interfaces and 22 DAO interfaces), the figure shows functional groups. Tables then list every class, so that nothing is omitted.

## 3.1.2 System-Level Component Diagram

The code base is a multi-module Maven-style project with seven modules. Four are Spring Boot applications, each with its own `@SpringBootApplication` class: `mall-admin`, `mall-portal`, `mall-search` and `mall-demo`. Three are libraries without an entry point: `mall-common`, `mall-security` and `mall-mbg`.

```plantuml
@startuml
title Figure 3.1-1 - System component diagram (fig-3-1-1-system-components.puml)
left to right direction
skinparam componentStyle rectangle

actor "Administrator\n(back-office user)" as AdminUser
actor "Shopper\n(portal member)" as Shopper
actor "API client\n(developer / integrator)" as ApiClient

package "Application modules (Spring Boot)" {
  component "mall-admin" as Admin
  component "mall-portal" as Portal
  component "mall-search" as Search
  component "mall-demo" as Demo
}

package "Shared library modules" {
  component "mall-security" as Sec
  component "mall-common" as Common
  component "mall-mbg" as Mbg
}

database "Relational database\n(accessed through MyBatis)" as Rdb
database "Redis" as Redis
database "MongoDB" as Mongo
database "Elasticsearch\n(index pms)" as Es
queue "RabbitMQ" as Mq
cloud "Alipay gateway" as Alipay
cloud "Aliyun OSS" as Oss
cloud "MinIO" as Minio

AdminUser --> Admin : REST + JWT
Shopper --> Portal : REST + JWT
ApiClient --> Search : REST
ApiClient --> Demo : REST
Demo ..> Admin : HTTP (RestTemplate)

Admin ..> Sec
Admin ..> Common
Admin ..> Mbg
Portal ..> Sec
Portal ..> Common
Portal ..> Mbg
Search ..> Common
Search ..> Mbg
Demo ..> Common
Demo ..> Mbg
Sec ..> Common

Admin --> Rdb
Admin --> Redis
Admin --> Oss
Admin --> Minio
Portal --> Rdb
Portal --> Redis
Portal --> Mongo
Portal --> Mq
Portal --> Alipay
Alipay --> Portal : async notify (POST /alipay/notify)
Search --> Rdb
Search --> Es
Demo --> Rdb
@enduml
```

Dotted arrows are compile-time or library dependencies, and solid arrows are runtime interactions. Browser and mobile front ends are not part of the supplied code. The three actors are inferred from the REST endpoints (`/admin/login`, `/sso/login`), the CORS filters and the Swagger configuration.

### Table 3.1-1: Module inventory

| Module | Role | Entry point and key configuration | Inferred dependencies (evidence) |
|---|---|---|---|
| mall-admin | Back-office REST application: catalogue, orders, marketing, content, RBAC, file upload | `MallAdminApplication` (package `com.macro.mall`); `MyBatisConfig` scans `com.macro.mall.mapper` and `com.macro.mall.dao` | mall-common (`CommonResult`, `RedisService`, `Asserts`, `RequestUtil`); mall-mbg (models, mappers); mall-security (`DynamicSecurityService`, `DynamicSecurityMetadataSource`, `JwtTokenUtil`, `SpringUtil`) |
| mall-portal | Storefront REST application: home, products, cart, orders, payment, member features | `MallPortalApplication` with `scanBasePackages = "com.macro.mall"`; `MyBatisConfig` scans `com.macro.mall.mapper` and `com.macro.mall.portal.dao`; `SpringTaskConfig` enables scheduling | mall-common; mall-mbg; mall-security (`JwtTokenUtil`, `CacheException`) |
| mall-search | Product search REST application on Elasticsearch | `MallSearchApplication` with `scanBasePackages = "com.macro.mall"`; `MyBatisConfig` scans `com.macro.mall.mapper` and `com.macro.mall.search.dao` | mall-common (`CommonResult`, `CommonPage`); mall-mbg (mappers scan). No import from mall-security |
| mall-demo | Sample application showing MyBatis CRUD, validation and `RestTemplate` calls | `MallDemoApplication` (package `com.macro.mall.demo`, so it does not scan the common or security packages); `MyBatisConfig` scans `com.macro.mall.mapper` | mall-common (`CommonResult`, `CommonPage`); mall-mbg (`PmsBrandMapper`, `UmsAdminMapper`); calls mall-admin over HTTP |
| mall-common | Shared API envelope, exception handling, web logging, Redis abstraction | No entry point; `BaseRedisConfig` is extended by mall-security | Spring Data, PageHelper, Hutool, Logstash marker, Swagger annotations |
| mall-security | Shared JWT security, dynamic authorization, Redis cache aspect | No entry point; `CommonSecurityConfig`, `SecurityConfig`, `RedisConfig` | mall-common (`CommonResult`, `BaseRedisConfig`) |
| mall-mbg | MyBatis Generator output (entities, Example classes, mappers) plus generator launcher | `Generator` (main class), `CommentGenerator` | MyBatis, Swagger `@Schema` annotations |

### Table 3.1-2: External systems and access points

| External system | Used by | Access component in code | Configuration keys seen in code |
|---|---|---|---|
| Relational database | admin, portal, search, demo | MyBatis mappers from mall-mbg plus module DAO interfaces | Not visible (datasource settings not supplied) |
| Redis | admin, portal (via mall-security `RedisConfig`) | `RedisService` / `RedisServiceImpl`, `RedisTemplate`, `RedisCacheManager` | `redis.database`, `redis.expire.common`, `redis.expire.authCode`, `redis.key.admin`, `redis.key.resourceList`, `redis.key.member`, `redis.key.authCode`, `redis.key.orderId` |
| MongoDB | portal | `MemberBrandAttentionRepository`, `MemberProductCollectionRepository`, `MemberReadHistoryRepository` (Spring Data `MongoRepository`) | `mongo.insert.sqlEnable` |
| Elasticsearch | search | `EsProductRepository`, `ElasticsearchTemplate`, index `pms` (`EsProduct`) | Not visible |
| RabbitMQ | portal | `RabbitMqConfig`, `CancelOrderSender` (`AmqpTemplate`), `CancelOrderReceiver` (`@RabbitListener`) | Queue names from `QueueEnum` |
| Alipay gateway | portal | `AlipayClientConfig` creates `DefaultAlipayClient`; `AlipayServiceImpl` | `alipay.gatewayUrl`, `alipay.appId`, `alipay.appPrivateKey`, `alipay.alipayPublicKey`, `alipay.returnUrl`, `alipay.notifyUrl` |
| Aliyun OSS | admin | `OssConfig` creates `OSSClient`; `OssServiceImpl` | `aliyun.oss.endpoint`, `accessKeyId`, `accessKeySecret`, `bucketName`, `policy.expire`, `maxSize`, `callback`, `dir.prefix` |
| MinIO | admin | `MinioController` builds `MinioClient` per request | `minio.endpoint`, `minio.bucketName`, `minio.accessKey`, `minio.secretKey` |
| mall-admin (as HTTP server) | demo | `RestTemplateDemoController` with `RestTemplateConfig` | `host.mall.admin` |

## 3.1.3 Shared Library Components

```plantuml
@startuml
title Figure 3.1-2 - Shared library components (fig-3-1-2-shared-libraries.puml)
skinparam componentStyle rectangle

package "mall-common" {
  component "api\nCommonResult, CommonPage,\nIErrorCode, ResultCode" as CApi
  component "exception\nApiException, Asserts,\nGlobalExceptionHandler" as CEx
  component "log\nWebLogAspect" as CLog
  component "domain\nWebLog, SwaggerProperties" as CDom
  component "config\nBaseRedisConfig" as CCfg
  component "service\nRedisService, RedisServiceImpl" as CSvc
  component "util\nRequestUtil" as CUtil
  CEx --> CApi
  CLog --> CDom
  CLog --> CUtil
  CCfg --> CSvc : declares bean
}

package "mall-security" {
  component [CommonSecurityConfig] as SCommon
  component [SecurityConfig] as SMain
  component [RedisConfig] as SRedis
  component [IgnoreUrlsConfig] as SIgnore
  component [JwtAuthenticationTokenFilter] as SFilter
  component [JwtTokenUtil] as SJwt
  component [RestAuthenticationEntryPoint] as SEntry
  component [RestfulAccessDeniedHandler] as SDenied
  component [DynamicAuthorizationManager] as SDam
  component [DynamicSecurityMetadataSource] as SMeta
  component [RedisCacheAspect] as SAspect
  component [SpringUtil] as SSpring
  interface "DynamicSecurityService\n(implemented by application)" as ISvc
  interface "UserDetailsService\n(provided by application)" as IUds
  interface "CacheException\n(annotation)" as IAnn

  SCommon ..> SIgnore : creates
  SCommon ..> SJwt : creates
  SCommon ..> SFilter : creates
  SCommon ..> SEntry : creates
  SCommon ..> SDenied : creates
  SCommon ..> SMeta : creates if dynamicSecurityService bean exists
  SCommon ..> SDam : creates if dynamicSecurityService bean exists
  SMain --> SFilter
  SMain --> SEntry
  SMain --> SDenied
  SMain --> SIgnore
  SMain --> SDam : optional
  SFilter --> SJwt
  SFilter --> IUds
  SDam --> SMeta
  SDam --> SIgnore
  SMeta --> ISvc
  SAspect --> IAnn
}

component "mall-common\n(BaseRedisConfig, CommonResult)" as CommonRef
SRedis --|> CommonRef : extends BaseRedisConfig
SEntry --> CommonRef
SDenied --> CommonRef

package "mall-mbg" {
  component "model\n76 entities + 76 Example classes" as MModel
  component "mapper\n76 mapper interfaces" as MMapper
  component "Generator" as MGen
  component "CommentGenerator" as MCom
  MMapper --> MModel
  MGen ..> MMapper : generates (inferred)
  MGen ..> MModel : generates (inferred)
  MCom ..> MModel : adds Schema annotations
}
@enduml
```

### Table 3.1-3: mall-common components

| Package | Components | Responsibility |
|---|---|---|
| `common.api` | `CommonResult`, `CommonPage`, `IErrorCode`, `ResultCode` | Uniform response envelope (code, message, data), pagination wrapper for PageHelper and Spring Data `Page`, result code enum (200, 500, 404, 401, 403) |
| `common.config` | `BaseRedisConfig` | Beans for `RedisTemplate` (JSON serializer), `RedisSerializer`, `RedisCacheManager` (1-day TTL) and `RedisService`; not annotated itself, activated by a subclass |
| `common.domain` | `WebLog`, `SwaggerProperties` | Log record model; Swagger property holder (not referenced elsewhere in the supplied code) |
| `common.exception` | `ApiException`, `Asserts`, `GlobalExceptionHandler` | Business exception, assertion helper, `@ControllerAdvice` mapping `ApiException`, validation and SQL-syntax errors to `CommonResult` |
| `common.log` | `WebLogAspect` | `@Aspect`, order 1; around-advice on controllers in `com.macro.mall.controller` and `com.macro.mall.*.controller`; logs a `WebLog` entry |
| `common.service` | `RedisService`, `RedisServiceImpl` | Operations on strings, hashes, sets and lists over `RedisTemplate` |
| `common.util` | `RequestUtil` | Client IP resolution from proxy headers |

### Table 3.1-4: mall-security components

| Package | Component | Responsibility |
|---|---|---|
| `annotation` | `CacheException` | Marker for cache-service methods whose exceptions must propagate |
| `aspect` | `RedisCacheAspect` | `@Aspect`, order 2; wraps `com.macro.mall.portal.service.*CacheService` and `com.macro.mall.service.*CacheService`; swallows and logs exceptions unless the method has `@CacheException` |
| `component` | `JwtAuthenticationTokenFilter` | Reads the token header, validates through `JwtTokenUtil`, loads `UserDetails` from the application's `UserDetailsService` |
| `component` | `RestAuthenticationEntryPoint`, `RestfulAccessDeniedHandler` | JSON 401 and 403 responses using `CommonResult` |
| `component` | `DynamicSecurityService` | Interface returning a map from URL pattern to `ConfigAttribute`; implemented by mall-admin |
| `component` | `DynamicSecurityMetadataSource` | Caches the URL-to-attribute map, loaded at `@PostConstruct` and cleared by `clearDataSource()` |
| `component` | `DynamicAuthorizationManager` | Permits ignored URLs and OPTIONS; otherwise compares required attributes with the user's authorities |
| `config` | `CommonSecurityConfig` | Beans: `BCryptPasswordEncoder`, `IgnoreUrlsConfig`, `JwtTokenUtil`, handlers, filter; dynamic components only when a bean named `dynamicSecurityService` exists |
| `config` | `SecurityConfig` | Stateless `SecurityFilterChain`: CSRF disabled, ignored URLs permitted, filter before `UsernamePasswordAuthenticationFilter`; uses the dynamic manager if present, else plain authenticated access |
| `config` | `IgnoreUrlsConfig` | Property holder for `secure.ignored.urls` |
| `config` | `RedisConfig` | `@EnableCaching` subclass of `BaseRedisConfig` |
| `util` | `JwtTokenUtil` | Token creation, validation and refresh using Hutool JWT; properties `jwt.secret`, `jwt.expiration`, `jwt.tokenHead` |
| `util` | `SpringUtil` | Static access to the `ApplicationContext` |

### Table 3.1-5: mall-mbg components

| Package | Content | Count by table prefix |
|---|---|---|
| `com.macro.mall.model` | One entity class and one `*Example` criteria class per table | Cms 12, Oms 8, Pms 18, Sms 13, Ums 25 (76 tables) |
| `com.macro.mall.mapper` | One mapper interface per table with count, select, insert, update and delete by example or primary key | Same 76 |
| `com.macro.mall` | `Generator` (loads `/generatorConfig.xml`, runs MyBatis Generator), `CommentGenerator` (writes `@Schema(title=...)` from column remarks) | 2 classes |

## 3.1.4 mall-admin Components

```plantuml
@startuml
title Figure 3.1-3 - mall-admin component diagram (fig-3-1-3-admin-components.puml)
skinparam componentStyle rectangle

package "mall-admin" {
  package "Configuration" {
    component [GlobalCorsConfig] as CfgCors
    component [MallSecurityConfig] as CfgSec
    component [MyBatisConfig] as CfgMb
    component [OssConfig] as CfgOss
    component [SpringDocConfig] as CfgDoc
  }
  package "Controllers (31)" {
    component "Product catalogue (6)" as C_PRD
    component "Orders (5)" as C_ORD
    component "Marketing and home content (10)" as C_MKT
    component "Content CMS (2)" as C_CMS
    component "Member level (1)" as C_MBR
    component "Admin users, roles, menus, resources (5)" as C_IAM
    component "File storage (2)" as C_FILE
  }
  package "Services (31 interfaces, 31 impls)" {
    component "Product catalogue (6)" as S_PRD
    component "Orders (5)" as S_ORD
    component "Marketing and home content (10)" as S_MKT
    component "Content CMS (2)" as S_CMS
    component "Member level (1)" as S_MBR
    component "Admin users, roles, menus, resources (6)" as S_IAM
    component "OssService (1)" as S_FILE
  }
  component "dao (22 MyBatis interfaces)" as Dao
  component "bo.AdminUserDetails" as Bo
  component "validator.FlagValidator" as Val
}

component "mall-mbg\nmappers and models" as Mbg
component "mall-security" as Sec
component "mall-common" as Common
database "Relational database" as Rdb
database "Redis" as Redis
cloud "Aliyun OSS" as Oss
cloud "MinIO" as Minio

C_PRD --> S_PRD
C_ORD --> S_ORD
C_MKT --> S_MKT
C_CMS --> S_CMS
C_MBR --> S_MBR
C_IAM --> S_IAM
C_FILE --> S_FILE
C_FILE --> Minio : MinioClient (no service layer)
C_IAM --> Sec : DynamicSecurityMetadataSource

S_PRD --> Dao
S_ORD --> Dao
S_MKT --> Dao
S_IAM --> Dao
S_PRD --> Mbg
S_ORD --> Mbg
S_MKT --> Mbg
S_CMS --> Mbg
S_MBR --> Mbg
S_IAM --> Mbg
Dao --> Rdb
Mbg --> Rdb
S_IAM --> Bo
S_IAM --> Sec : JwtTokenUtil, SpringUtil
S_IAM --> Common : RedisService, RequestUtil, Asserts
S_IAM --> Redis : admin and resource cache
S_FILE --> CfgOss : OSSClient
CfgOss --> Oss
CfgSec --> S_IAM : UserDetailsService
CfgSec --> Sec : DynamicSecurityService bean
CfgMb --> Dao : MapperScan
CfgMb --> Mbg : MapperScan
C_PRD ..> Val : PmsBrandParam, attribute and category params
C_PRD ..> Common : CommonResult, CommonPage
@enduml
```

The functional groups in the figure are analytical groupings, not Spring components. Table 3.1-6 lists every real class behind them. Cross-group interaction is limited and visible in code. `SmsFlashPromotionSessionServiceImpl` calls `SmsFlashPromotionProductRelationService`. `PmsProductServiceImpl` writes CMS relations through `CmsSubjectProductRelationDao` and `CmsPrefrenceAreaProductRelationDao`. `UmsResourceServiceImpl` and `UmsRoleServiceImpl` invalidate caches through `UmsAdminCacheService`.

### Table 3.1-6: mall-admin controllers, services and collaborators (complete)

| Controller | Base path | Service (impl) | Collaborators of the service implementation |
|---|---|---|---|
| PmsProductController | /product | PmsProductService | PmsProductMapper, PmsMemberPriceMapper, PmsProductLadderMapper, PmsProductFullReductionMapper, PmsSkuStockMapper, PmsProductAttributeValueMapper, CmsSubjectProductRelationMapper, CmsPrefrenceAreaProductRelationMapper; DAOs PmsMemberPriceDao, PmsProductLadderDao, PmsProductFullReductionDao, PmsSkuStockDao, PmsProductAttributeValueDao, CmsSubjectProductRelationDao, CmsPrefrenceAreaProductRelationDao, PmsProductDao, PmsProductVertifyRecordDao |
| PmsBrandController | /brand | PmsBrandService | PmsBrandMapper, PmsProductMapper |
| PmsProductCategoryController | /productCategory | PmsProductCategoryService | PmsProductCategoryMapper, PmsProductMapper, PmsProductCategoryAttributeRelationMapper; DAOs PmsProductCategoryAttributeRelationDao, PmsProductCategoryDao |
| PmsProductAttributeController | /productAttribute | PmsProductAttributeService | PmsProductAttributeMapper, PmsProductAttributeCategoryMapper; DAO PmsProductAttributeDao |
| PmsProductAttributeCategoryController | /productAttribute/category | PmsProductAttributeCategoryService | PmsProductAttributeCategoryMapper; DAO PmsProductAttributeCategoryDao |
| PmsSkuStockController | /sku | PmsSkuStockService | PmsSkuStockMapper; DAO PmsSkuStockDao |
| OmsOrderController | /order | OmsOrderService | OmsOrderMapper, OmsOrderOperateHistoryMapper; DAOs OmsOrderDao, OmsOrderOperateHistoryDao |
| OmsOrderReturnApplyController | /returnApply | OmsOrderReturnApplyService | OmsOrderReturnApplyMapper; DAO OmsOrderReturnApplyDao |
| OmsOrderReturnReasonController | /returnReason | OmsOrderReturnReasonService | OmsOrderReturnReasonMapper |
| OmsOrderSettingController | /orderSetting | OmsOrderSettingService | OmsOrderSettingMapper |
| OmsCompanyAddressController | /companyAddress | OmsCompanyAddressService | OmsCompanyAddressMapper |
| SmsCouponController | /coupon | SmsCouponService | SmsCouponMapper, SmsCouponProductRelationMapper, SmsCouponProductCategoryRelationMapper; DAOs SmsCouponDao, SmsCouponProductRelationDao, SmsCouponProductCategoryRelationDao |
| SmsCouponHistoryController | /couponHistory | SmsCouponHistoryService | SmsCouponHistoryMapper |
| SmsFlashPromotionController | /flash | SmsFlashPromotionService | SmsFlashPromotionMapper |
| SmsFlashPromotionSessionController | /flashSession | SmsFlashPromotionSessionService | SmsFlashPromotionSessionMapper, SmsFlashPromotionProductRelationService |
| SmsFlashPromotionProductRelationController | /flashProductRelation | SmsFlashPromotionProductRelationService | SmsFlashPromotionProductRelationMapper; DAO SmsFlashPromotionProductRelationDao |
| SmsHomeAdvertiseController | /home/advertise | SmsHomeAdvertiseService | SmsHomeAdvertiseMapper |
| SmsHomeBrandController | /home/brand | SmsHomeBrandService | SmsHomeBrandMapper |
| SmsHomeNewProductController | /home/newProduct | SmsHomeNewProductService | SmsHomeNewProductMapper |
| SmsHomeRecommendProductController | /home/recommendProduct | SmsHomeRecommendProductService | SmsHomeRecommendProductMapper |
| SmsHomeRecommendSubjectController | /home/recommendSubject | SmsHomeRecommendSubjectService | SmsHomeRecommendSubjectMapper |
| CmsPrefrenceAreaController | /prefrenceArea | CmsPrefrenceAreaService | CmsPrefrenceAreaMapper |
| CmsSubjectController | /subject | CmsSubjectService | CmsSubjectMapper |
| UmsMemberLevelController | /memberLevel | UmsMemberLevelService | UmsMemberLevelMapper |
| UmsAdminController | /admin | UmsAdminService (also uses UmsRoleService) | UmsAdminMapper, UmsAdminRoleRelationMapper, UmsAdminLoginLogMapper; DAO UmsAdminRoleRelationDao; JwtTokenUtil, PasswordEncoder, RequestUtil, Asserts, UmsAdminCacheService (resolved through SpringUtil) |
| UmsRoleController | /role | UmsRoleService | UmsRoleMapper, UmsRoleMenuRelationMapper, UmsRoleResourceRelationMapper; DAO UmsRoleDao; UmsAdminCacheService |
| UmsMenuController | /menu | UmsMenuService | UmsMenuMapper |
| UmsResourceController | /resource | UmsResourceService (also uses DynamicSecurityMetadataSource) | UmsResourceMapper, UmsAdminCacheService |
| UmsResourceCategoryController | /resourceCategory | UmsResourceCategoryService | UmsResourceCategoryMapper |
| OssController | /aliyun/oss | OssService | OSSClient (Aliyun SDK) |
| MinioController | /minio | none (direct) | MinioClient, BucketPolicyConfigDto, MinioUploadDto |
| (no controller) | none | UmsAdminCacheService | UmsAdminService, RedisService, UmsAdminRoleRelationMapper, UmsAdminRoleRelationDao |

### Table 3.1-7: mall-admin other components

| Package | Component | Responsibility |
|---|---|---|
| `config` | GlobalCorsConfig | `CorsFilter` for `/**`, all origin patterns, credentials allowed |
| `config` | MallSecurityConfig | `UserDetailsService` bean delegating to `UmsAdminService.loadUserByUsername`; `DynamicSecurityService` bean mapping each `UmsResource` URL to attribute `id:name` |
| `config` | MyBatisConfig | `@MapperScan` of `com.macro.mall.mapper` and `com.macro.mall.dao`; `@EnableTransactionManagement` |
| `config` | OssConfig | `OSSClient` bean from `aliyun.oss.*` properties |
| `config` | SpringDocConfig | OpenAPI metadata, bearer-JWT security scheme, `/swagger-ui/` redirect |
| `bo` | AdminUserDetails | `UserDetails` whose authorities are `resourceId:resourceName`; enabled when status equals 1 |
| `validator` | FlagValidator, FlagValidatorClass | Bean-validation constraint accepting only listed integer flags |
| `dto` | 29 DTO classes | BucketPolicyConfigDto, MinioUploadDto, OmsMoneyInfoParam, OmsOrderDeliveryParam, OmsOrderDetail, OmsOrderQueryParam, OmsOrderReturnApplyResult, OmsReceiverInfoParam, OmsReturnApplyQueryParam, OmsUpdateStatusParam, OssCallbackParam, OssCallbackResult, OssPolicyResult, PmsBrandParam, PmsProductAttributeCategoryItem, PmsProductAttributeParam, PmsProductCategoryParam, PmsProductCategoryWithChildrenItem, PmsProductParam, PmsProductQueryParam, PmsProductResult, ProductAttrInfo, SmsCouponParam, SmsFlashPromotionProduct, SmsFlashPromotionSessionDetail, UmsAdminLoginParam, UmsAdminParam, UmsMenuNode, UpdateAdminPasswordParam |

## 3.1.5 mall-portal Components

```plantuml
@startuml
title Figure 3.1-4 - mall-portal component diagram (fig-3-1-4-portal-components.puml)
skinparam componentStyle rectangle

package "mall-portal" {
  package "Controllers (13)" {
    component "Home and catalogue\nHomeController\nPmsPortalBrandController\nPmsPortalProductController" as C_CAT
    component "Cart\nOmsCartItemController" as C_CART
    component "Order and payment\nOmsPortalOrderController\nOmsPortalOrderReturnApplyController\nAlipayController" as C_ORD
    component "Member account\nUmsMemberController\nUmsMemberCouponController\nUmsMemberReceiveAddressController" as C_MBR
    component "Member activity\nMemberAttentionController\nMemberProductCollectionController\nMemberReadHistoryController" as C_ACT
  }
  package "Services (15 interfaces, 15 impls)" {
    component [HomeService] as S_HOME
    component [PmsPortalBrandService] as S_PBRAND
    component [PmsPortalProductService] as S_PPROD
    component [OmsCartItemService] as S_CART
    component [OmsPromotionService] as S_PROMO
    component [OmsPortalOrderService] as S_ORDER
    component [OmsPortalOrderReturnApplyService] as S_RETURN
    component [AlipayService] as S_PAY
    component [UmsMemberService] as S_MEMBER
    component [UmsMemberCacheService] as S_MCACHE
    component [UmsMemberCouponService] as S_COUPON
    component [UmsMemberReceiveAddressService] as S_ADDR
    component [MemberAttentionService] as S_ATT
    component [MemberCollectionService] as S_COL
    component [MemberReadHistoryService] as S_HIST
  }
  package "Messaging and scheduling" {
    component [RabbitMqConfig] as MqCfg
    component [CancelOrderSender] as Sender
    component [CancelOrderReceiver] as Receiver
    component [OrderTimeOutCancelTask] as Task
  }
  package "Data access" {
    component [HomeDao] as HomeDao
    component [PortalProductDao] as ProdDao
    component [PortalOrderDao] as OrdDao
    component [PortalOrderItemDao] as OrdItemDao
    component [SmsCouponHistoryDao] as CouponDao
    component [MemberBrandAttentionRepository] as RepoAtt
    component [MemberProductCollectionRepository] as RepoCol
    component [MemberReadHistoryRepository] as RepoHist
  }
  component [AlipayClientConfig + AlipayConfig] as PayCfg
  component [MallSecurityConfig] as SecCfg
}

component "mall-mbg mappers" as Mbg
component "mall-security\n(JwtTokenUtil, filters)" as Sec
component "mall-common\n(RedisService, CommonResult)" as Common
database "Relational database" as Rdb
database "Redis" as Redis
database "MongoDB" as Mongo
queue "RabbitMQ" as Mq
cloud "Alipay gateway" as Alipay

C_CAT --> S_HOME
C_CAT --> S_PBRAND
C_CAT --> S_PPROD
C_CART --> S_CART
C_CART --> S_MEMBER
C_ORD --> S_ORDER
C_ORD --> S_RETURN
C_ORD --> S_PAY
C_MBR --> S_MEMBER
C_MBR --> S_COUPON
C_MBR --> S_ADDR
C_MBR --> S_CART
C_ACT --> S_ATT
C_ACT --> S_COL
C_ACT --> S_HIST

S_CART --> S_PROMO
S_CART --> S_MEMBER
S_CART --> ProdDao
S_PROMO --> ProdDao
S_ORDER --> S_MEMBER
S_ORDER --> S_CART
S_ORDER --> S_ADDR
S_ORDER --> S_COUPON
S_ORDER --> OrdDao
S_ORDER --> OrdItemDao
S_ORDER --> CouponDao
S_ORDER --> Sender
S_ORDER --> Common : RedisService (order number)
S_PAY --> S_ORDER
S_PAY --> PayCfg
S_COUPON --> S_MEMBER
S_COUPON --> CouponDao
S_ADDR --> S_MEMBER
S_MEMBER --> S_MCACHE
S_MEMBER --> Sec : JwtTokenUtil
S_MCACHE --> Common : RedisService
S_HOME --> HomeDao
S_PBRAND --> HomeDao
S_PPROD --> ProdDao
S_ATT --> S_MEMBER
S_COL --> S_MEMBER
S_HIST --> S_MEMBER
S_ATT --> RepoAtt
S_COL --> RepoCol
S_HIST --> RepoHist

Sender --> Mq : TTL queue
MqCfg --> Mq : declares exchanges, queues, bindings
Mq --> Receiver : dead-letter queue
Receiver --> S_ORDER : cancelOrder
Task ..> S_ORDER : cancelTimeOutOrder

SecCfg --> S_MEMBER : UserDetailsService
PayCfg --> Alipay
Alipay --> C_ORD : notify callback

S_HOME ..> Mbg
S_PBRAND ..> Mbg
S_PPROD ..> Mbg
S_CART ..> Mbg
S_ORDER ..> Mbg
S_RETURN ..> Mbg
S_PAY ..> Mbg
S_MEMBER ..> Mbg
S_MCACHE ..> Mbg
S_COUPON ..> Mbg
S_ADDR ..> Mbg
S_ATT ..> Mbg
S_COL ..> Mbg
S_HIST ..> Mbg
Mbg --> Rdb
HomeDao --> Rdb
ProdDao --> Rdb
OrdDao --> Rdb
OrdItemDao --> Rdb
CouponDao --> Rdb
RepoAtt --> Mongo
RepoCol --> Mongo
RepoHist --> Mongo
Common --> Redis
@enduml
```

The delayed-cancellation flow is visible in `RabbitMqConfig` and `QueueEnum`. `OmsPortalOrderServiceImpl.generateOrder` ends by calling `sendDelayMessageCancelOrder`. `CancelOrderSender` publishes the order id to exchange `mall.order.direct.ttl` with a per-message expiration of `normalOrderOvertime` minutes. The TTL queue `mall.order.cancel.ttl` has dead-letter settings pointing to exchange `mall.order.direct` with routing key `mall.order.cancel`. When the message expires, it lands in queue `mall.order.cancel`. `CancelOrderReceiver` consumes it and calls `cancelOrder`, which releases stock locks, restores coupon and integration, and sets the order status to 4.

### Table 3.1-8: mall-portal controllers (complete)

| Controller | Base path | Services used | Notes |
|---|---|---|---|
| HomeController | /home | HomeService | Home content, recommended, hot and new products, categories, subjects |
| PmsPortalBrandController | /brand | PmsPortalBrandService | Recommended brands, brand detail, brand products |
| PmsPortalProductController | /product | PmsPortalProductService | Search, category tree, product detail (search runs on the relational store, not Elasticsearch) |
| OmsCartItemController | /cart | OmsCartItemService, UmsMemberService | Cart CRUD and promotion calculation |
| OmsPortalOrderController | /order | OmsPortalOrderService | Confirm order, create order, pay success, cancel, receive, delete, list |
| OmsPortalOrderReturnApplyController | /returnApply | OmsPortalOrderReturnApplyService | Create return request |
| AlipayController | /alipay | AlipayService, AlipayConfig | Page pay, wap pay, asynchronous notify, trade query |
| UmsMemberController | /sso | UmsMemberService | Register, login, info, auth code, password change, token refresh |
| UmsMemberCouponController | /member/coupon | UmsMemberCouponService, OmsCartItemService, UmsMemberService | Claim and list coupons |
| UmsMemberReceiveAddressController | /member/address | UmsMemberReceiveAddressService | Address CRUD |
| MemberAttentionController | /member/attention | MemberAttentionService | Brand follow list (MongoDB) |
| MemberProductCollectionController | /member/productCollection | MemberCollectionService | Product favourites (MongoDB) |
| MemberReadHistoryController | /member/readHistory | MemberReadHistoryService | Browsing history (MongoDB) |

### Table 3.1-9: mall-portal services and collaborators (complete)

| Service (impl) | Collaborators |
|---|---|
| HomeService | SmsHomeAdvertiseMapper, SmsFlashPromotionMapper, SmsFlashPromotionSessionMapper, PmsProductMapper, PmsProductCategoryMapper, CmsSubjectMapper, HomeDao, DateUtil |
| PmsPortalBrandService | HomeDao, PmsBrandMapper, PmsProductMapper |
| PmsPortalProductService | PmsProductMapper, PmsProductCategoryMapper, PmsBrandMapper, PmsProductAttributeMapper, PmsProductAttributeValueMapper, PmsSkuStockMapper, PmsProductLadderMapper, PmsProductFullReductionMapper, PortalProductDao |
| OmsCartItemService | OmsCartItemMapper, PortalProductDao, OmsPromotionService, UmsMemberService |
| OmsPromotionService | PortalProductDao |
| OmsPortalOrderService | UmsMemberService, OmsCartItemService, UmsMemberReceiveAddressService, UmsMemberCouponService, UmsIntegrationConsumeSettingMapper, PmsSkuStockMapper, OmsOrderMapper, OmsOrderItemMapper, OmsOrderSettingMapper, SmsCouponHistoryMapper, SmsCouponHistoryDao, PortalOrderDao, PortalOrderItemDao, RedisService, CancelOrderSender |
| OmsPortalOrderReturnApplyService | OmsOrderReturnApplyMapper |
| AlipayService | AlipayConfig, AlipayClient, OmsOrderMapper, OmsPortalOrderService |
| UmsMemberService | PasswordEncoder, JwtTokenUtil, UmsMemberMapper, UmsMemberLevelMapper, UmsMemberCacheService |
| UmsMemberCacheService | RedisService, UmsMemberMapper (methods `setAuthCode` and `getAuthCode` carry `@CacheException`) |
| UmsMemberCouponService | UmsMemberService, SmsCouponMapper, SmsCouponHistoryMapper, SmsCouponHistoryDao, SmsCouponProductRelationMapper, SmsCouponProductCategoryRelationMapper, PmsProductMapper |
| UmsMemberReceiveAddressService | UmsMemberService, UmsMemberReceiveAddressMapper |
| MemberAttentionService | UmsMemberService, MemberBrandAttentionRepository, PmsBrandMapper |
| MemberCollectionService | UmsMemberService, MemberProductCollectionRepository, PmsProductMapper |
| MemberReadHistoryService | UmsMemberService, MemberReadHistoryRepository, PmsProductMapper |

### Table 3.1-10: mall-portal other components

| Package | Components | Responsibility |
|---|---|---|
| `component` | CancelOrderSender, CancelOrderReceiver, OrderTimeOutCancelTask | Delay-message publisher, queue consumer, cron job `0 0/10 * ? * ?` calling `cancelTimeOutOrder` |
| `config` | AlipayClientConfig, AlipayConfig | `AlipayClient` bean; `@ConfigurationProperties(prefix="alipay")` |
| `config` | GlobalCorsConfig, JacksonConfig, MallSecurityConfig, MyBatisConfig, RabbitMqConfig, SpringDocConfig, SpringTaskConfig | CORS, non-null JSON mapper, `UserDetailsService` via `UmsMemberService`, mapper scan, exchanges and queues, OpenAPI, `@EnableScheduling` |
| `dao` | HomeDao, PortalOrderDao, PortalOrderItemDao, PortalProductDao, SmsCouponHistoryDao | Custom MyBatis queries (SQL in XML files not supplied) |
| `repository` | MemberBrandAttentionRepository, MemberProductCollectionRepository, MemberReadHistoryRepository | Spring Data MongoDB repositories |
| `domain` | 21 classes | MongoDB documents (MemberBrandAttention, MemberProductCollection, MemberReadHistory), `MemberDetails` (`UserDetails`), `QueueEnum`, and view and parameter objects (AliPayParam, CartProduct, CartPromotionItem, ConfirmOrderResult, FlashPromotionProduct, HomeContentResult, HomeFlashPromotion, OmsOrderDetail, OmsOrderReturnApplyParam, OrderParam, PmsPortalProductDetail, PmsProductCategoryNode, PromotionProduct, SmsCouponHistoryDetail) |
| `util` | DateUtil | Date and time-of-day normalisation for flash-sale lookup |

## 3.1.6 mall-search Components

```plantuml
@startuml
title Figure 3.1-5 - mall-search component diagram (fig-3-1-5-search-components.puml)
skinparam componentStyle rectangle

package "mall-search" {
  component [EsProductController] as Ctl
  component [EsProductService] as Svc
  component [EsProductDao] as Dao
  component [EsProductRepository] as Repo
  component [ElasticsearchTemplate] as Tpl
  component "domain\nEsProduct, EsProductAttributeValue,\nEsProductRelatedInfo" as Dom
  component [MyBatisConfig] as Cfg
  component [SpringDocConfig] as Doc
}
component "mall-common\n(CommonResult, CommonPage)" as Common
component "mall-mbg mappers" as Mbg
database "Relational database" as Rdb
database "Elasticsearch\nindex pms" as Es

Ctl --> Svc
Ctl ..> Common
Svc --> Dao : load products
Svc --> Repo : save, delete, derived query
Svc --> Tpl : native queries, aggregations
Svc ..> Dom
Dao --> Rdb
Repo --> Es
Tpl --> Es
Cfg ..> Dao : MapperScan
Cfg ..> Mbg : MapperScan
@enduml
```

### Table 3.1-11: mall-search components

| Component | Responsibility |
|---|---|
| EsProductController (`/esProduct`) | Endpoints: importAll, delete (single and batch), create by id, simple search, composite search with sort, recommend by id, related-info aggregation |
| EsProductService / EsProductServiceImpl | Imports products from the relational store through `EsProductDao`, persists with `EsProductRepository`, builds function-score and aggregation queries with `ElasticsearchTemplate` |
| EsProductDao | MyBatis query `getAllEsProductList(id)` |
| EsProductRepository | `ElasticsearchRepository<EsProduct, Long>` with `findByNameOrSubTitleOrKeywords` |
| EsProduct, EsProductAttributeValue, EsProductRelatedInfo | Index document (`@Document(indexName="pms")`, `ik_max_word` analyzer), nested attribute value, aggregation result |
| MyBatisConfig, SpringDocConfig | Mapper scan; OpenAPI metadata (no security scheme) |

## 3.1.7 mall-demo Components

```plantuml
@startuml
title Figure 3.1-6 - mall-demo component diagram (fig-3-1-6-demo-components.puml)
skinparam componentStyle rectangle

package "mall-demo" {
  component [DemoController] as DCtl
  component [RestTemplateDemoController] as RCtl
  component [DemoService] as DSvc
  component [RestTemplateConfig] as RtCfg
  component [SecurityConfig] as SecCfg
  component [AdminUserDetails] as Bo
  component [PmsBrandDto] as Dto
  component "validator\nFlagValidator, FlagValidatorClass" as Val
  component [MyBatisConfig] as MbCfg
  component [SpringDocConfig] as Doc
}
component "mall-mbg\nPmsBrandMapper, UmsAdminMapper" as Mbg
component "mall-common\n(CommonResult, CommonPage)" as Common
component "mall-admin" as Admin
database "Relational database" as Rdb

DCtl --> DSvc
DCtl ..> Dto
DCtl ..> Common
Dto ..> Val
DSvc --> Mbg
RCtl --> RtCfg : RestTemplate
RtCfg --> Admin : /brand/{id}, /brand/create,\n/productAttribute/category/create
SecCfg --> Mbg : UmsAdminMapper
SecCfg --> Bo
MbCfg ..> Mbg : MapperScan
Mbg --> Rdb
@enduml
```

### Table 3.1-12: mall-demo components

| Component | Responsibility |
|---|---|
| DemoController, DemoService / DemoServiceImpl | Brand CRUD and paging on `PmsBrandMapper` with validated `PmsBrandDto` |
| RestTemplateDemoController (`/template`) | Shows `getForEntity`, `getForObject`, `postForEntity` (JSON and form) against `host.mall.admin` |
| SecurityConfig | Permits every request (`/**`), `BCryptPasswordEncoder`, `UserDetailsService` backed by `UmsAdminMapper` (the demo module defines its own security and does not use mall-security) |
| AdminUserDetails (demo) | `UserDetails` with the fixed authority `TEST`, always enabled |
| FlagValidator, FlagValidatorClass (demo) | Local copy of the flag constraint (rejects null, unlike the admin copy, which accepts null) |
| MyBatisConfig, RestTemplateConfig, SpringDocConfig | Mapper scan, `RestTemplate` bean, OpenAPI with bearer scheme |

## 3.1.8 Observations for Validation by the Development Team

Four modules reuse the same Swagger, CORS and MyBatis configuration pattern. Besides the module-level facts above, the following points are directly evident from the code and may be confirmed by the team.

**Component-scan scope.** `MallPortalApplication` and `MallSearchApplication` scan `com.macro.mall`, whereas `MallAdminApplication` sits in that package and scans it by default. `MallDemoApplication` sits in `com.macro.mall.demo` and therefore does not pick up mall-common or mall-security beans such as `WebLogAspect` or `GlobalExceptionHandler`. Whether mall-search actually has mall-security on its classpath cannot be decided without its build file.

**Security wiring differs per application.** mall-admin supplies a `DynamicSecurityService` bean, so the dynamic authorization components are created and every URL is checked against `resourceId:resourceName` authorities. mall-portal supplies none, so `SecurityConfig` falls back to `AuthenticatedAuthorizationManager.authenticated()` plus the ignore-URL list. `UmsResourceController` calls `clearDataSource()` after every create, update and delete so the URL map is reloaded lazily.

**Cache aspect behaviour.** `RedisCacheAspect` (order 2) swallows cache errors for the admin and portal cache services, so Redis outages degrade to database reads. Only `setAuthCode` and `getAuthCode` rethrow. `UmsAdminService.getCacheService()` resolves its cache service through `SpringUtil`, which avoids the circular field injection with `UmsAdminCacheServiceImpl`.

**Scheduled cancellation.** `OrderTimeOutCancelTask` carries no Spring stereotype annotation in the supplied source, so it is not registered as a bean even though `SpringTaskConfig` enables scheduling. The active cancellation path is the RabbitMQ delay message. The same batch operation is also exposed manually as `POST /order/cancelTimeOutOrder`.

**Search is decoupled.** No code in mall-admin or mall-portal calls mall-search. The portal's `/product/search` queries the relational store through MyBatis. The Elasticsearch index is filled only through `/esProduct/importAll` and `/esProduct/create/{id}`.

**MongoDB enrichment toggle.** The three portal member-activity services copy product or brand attributes from the relational store into the MongoDB document only when `mongo.insert.sqlEnable` is true.

**Payment callback.** Alipay posts to `/alipay/notify`. `AlipayServiceImpl.notify` verifies the signature and, on `TRADE_SUCCESS`, calls `paySuccessByOrderSn`. `query` also marks the order paid when the gateway reports success.

**Layer exceptions.** `MinioController` talks to MinIO directly with no service interface. `OmsOrderServiceImpl` and several other admin services call both a MyBatis-generated mapper and a hand-written DAO in the same method.

% 4 — Components
## 4. Components

This section decomposes each runnable container of the mall system into its principal internal components, following the C4 "Component" level. The containers considered are mall-admin (back-office REST application), mall-portal (storefront REST application), mall-search (Elasticsearch-based search application), mall-demo (sample application), and the shared library modules mall-common, mall-security and mall-mbg. For each component the tables give its responsibility and the collaborators it actually calls, injects or is configured with in the source code. No PlantUML diagram is included in this section, as requested. The components are described at the level of cohesive classes and packages. Repetitive artefacts that follow an identical pattern (the 60+ generated MyBatis mapper interfaces, their Example classes and the model entities) are grouped by the generator that produces them and enumerated in full where they carry distinct names.

The code base follows a layered pattern in every web container: a Controller component (annotated `@Controller`, `@Tag`, `@RequestMapping`) delegates to a Service interface, whose `*ServiceImpl` uses generated MyBatis Mappers (`mall-mbg`) and hand-written DAO interfaces (`*Dao`) for custom SQL. Cross-cutting behaviour (logging, exception handling, security, caching) is provided by `mall-common` and `mall-security`.

### 4.1 Shared library: mall-common

| Component | Responsibility | Interactions |
|---|---|---|
| CommonResult | Generic response envelope with code, message and data; factory methods success, failed, validateFailed, unauthorized, forbidden. | Uses ResultCode and IErrorCode; returned by every controller, GlobalExceptionHandler, RestAuthenticationEntryPoint and RestfulAccessDeniedHandler. |
| CommonPage | Pagination envelope; converts a PageHelper PageInfo list or a Spring Data Page into pageNum, pageSize, totalPage, total, list. | Uses PageInfo (PageHelper) and Spring Data Page; called by controllers and OmsPortalOrderServiceImpl and PmsPortalBrandServiceImpl. |
| IErrorCode | Interface exposing getCode and getMessage. | Implemented by ResultCode; consumed by CommonResult, ApiException and Asserts. |
| ResultCode | Enumeration of SUCCESS (200), FAILED (500), VALIDATE_FAILED (404), UNAUTHORIZED (401), FORBIDDEN (403). | Implements IErrorCode; used by CommonResult. |
| ApiException | Runtime exception carrying an optional IErrorCode. | Thrown by Asserts; handled by GlobalExceptionHandler. |
| Asserts | Static helper that throws ApiException from a message or error code. | Creates ApiException; called by UmsAdminServiceImpl, OmsPortalOrderServiceImpl, UmsMemberServiceImpl, UmsMemberCouponServiceImpl, AlipayServiceImpl. |
| GlobalExceptionHandler | @ControllerAdvice mapping ApiException, MethodArgumentNotValidException, BindException and SQLSyntaxErrorException to CommonResult. | Uses CommonResult, ApiException, hutool StrUtil. |
| WebLogAspect | Around-advice (Order 1) on all controller methods; builds a WebLog, reads the Swagger Operation summary and writes a structured log entry. | Uses WebLog, RequestUtil, Operation annotation, logstash Markers, hutool JSONUtil. |
| WebLog | Data holder for request log fields (uri, url, method, ip, parameter, result, spendTime, username). | Populated by WebLogAspect. |
| RequestUtil | Resolves client IP from x-forwarded-for, Proxy-Client-IP, WL-Proxy-Client-IP or remote address. | Called by WebLogAspect and UmsAdminServiceImpl.insertLoginLog. |
| SwaggerProperties | Lombok builder describing API documentation settings. | Standalone value object. |
| BaseRedisConfig | Defines RedisTemplate, Jackson-based RedisSerializer, RedisCacheManager (1-day TTL) and the RedisService bean. | Creates RedisServiceImpl; extended by RedisConfig in mall-security. |
| RedisService | Interface of Redis operations on strings, hashes, sets and lists with expiry. | Implemented by RedisServiceImpl; injected into UmsAdminCacheServiceImpl, UmsMemberCacheServiceImpl and OmsPortalOrderServiceImpl. |
| RedisServiceImpl | Implementation delegating to RedisTemplate (opsForValue, opsForHash, opsForSet, opsForList). | Uses RedisTemplate. |

### 4.2 Shared library: mall-security

| Component | Responsibility | Interactions |
|---|---|---|
| CommonSecurityConfig | Registers PasswordEncoder (BCrypt), IgnoreUrlsConfig, JwtTokenUtil, access-denied handler, entry point, JWT filter, and conditionally (when a dynamicSecurityService bean exists) DynamicSecurityMetadataSource and DynamicAuthorizationManager. | Creates the beans listed; depends on DynamicSecurityService from mall-admin. |
| SecurityConfig | Builds the SecurityFilterChain: permits ignored URLs and OPTIONS, applies dynamic or plain authenticated authorization, disables CSRF, stateless sessions, installs JwtAuthenticationTokenFilter before UsernamePasswordAuthenticationFilter. | Uses IgnoreUrlsConfig, RestfulAccessDeniedHandler, RestAuthenticationEntryPoint, JwtAuthenticationTokenFilter, DynamicAuthorizationManager (optional). |
| IgnoreUrlsConfig | Properties bean (prefix secure.ignored) with list of public URLs. | Read by SecurityConfig and DynamicAuthorizationManager. |
| JwtAuthenticationTokenFilter | OncePerRequestFilter that extracts the bearer token, loads the user and sets the SecurityContext. | Uses JwtTokenUtil and UserDetailsService (supplied by MallSecurityConfig of admin or portal). |
| JwtTokenUtil | Creates, parses, validates and refreshes JWT tokens using hutool JWTUtil and configured secret and expiration. | Called by JwtAuthenticationTokenFilter, UmsAdminServiceImpl and UmsMemberServiceImpl. |
| DynamicSecurityService | Interface returning a map of URL pattern to ConfigAttribute. | Implemented as anonymous bean in mall-admin MallSecurityConfig. |
| DynamicSecurityMetadataSource | Caches the URL-to-permission map, matches request paths with AntPathMatcher, can be cleared. | Uses DynamicSecurityService; cleared by UmsResourceController. |
| DynamicAuthorizationManager | AuthorizationManager that allows ignored URLs and OPTIONS, then compares the user's authorities with those required by the path. | Uses DynamicSecurityMetadataSource and IgnoreUrlsConfig. |
| RestAuthenticationEntryPoint | Writes a 401 CommonResult JSON response. | Uses CommonResult. |
| RestfulAccessDeniedHandler | Writes a 403 CommonResult JSON response. | Uses CommonResult. |
| RedisConfig | Enables caching and reuses BaseRedisConfig. | Extends BaseRedisConfig. |
| RedisCacheAspect | Around-advice (Order 2) on *CacheService methods; swallows and logs exceptions unless annotated with CacheException. | Uses CacheException. |
| CacheException | Marker annotation to force exception propagation. | Used by UmsMemberCacheServiceImpl and RedisCacheAspect. |
| SpringUtil | ApplicationContextAware static bean lookup. | Used by UmsAdminServiceImpl.getCacheService. |

### 4.3 Generated persistence: mall-mbg

| Component | Responsibility | Interactions |
|---|---|---|
| Generator | Runs MyBatis Generator from generatorConfig.xml. | Uses CommentGenerator. |
| CommentGenerator | Adds Swagger @Schema annotations from column remarks to generated model fields. | Extends DefaultCommentGenerator. |
| Mapper interfaces (com.macro.mall.mapper) | One interface per table with count, delete, insert, select, update by example or primary key. Full list: CmsHelpCategoryMapper, CmsHelpMapper, CmsMemberReportMapper, CmsPrefrenceAreaMapper, CmsPrefrenceAreaProductRelationMapper, CmsSubjectCategoryMapper, CmsSubjectCommentMapper, CmsSubjectMapper, CmsSubjectProductRelationMapper, CmsTopicCategoryMapper, CmsTopicCommentMapper, CmsTopicMapper, OmsCartItemMapper, OmsCompanyAddressMapper, OmsOrderItemMapper, OmsOrderMapper, OmsOrderOperateHistoryMapper, OmsOrderReturnApplyMapper, OmsOrderReturnReasonMapper, OmsOrderSettingMapper, PmsAlbumMapper, PmsAlbumPicMapper, PmsBrandMapper, PmsCommentMapper, PmsCommentReplayMapper, PmsFeightTemplateMapper, PmsMemberPriceMapper, PmsProductAttributeCategoryMapper, PmsProductAttributeMapper, PmsProductAttributeValueMapper, PmsProductCategoryAttributeRelationMapper, PmsProductCategoryMapper, PmsProductFullReductionMapper, PmsProductLadderMapper, PmsProductMapper, PmsProductOperateLogMapper, PmsProductVertifyRecordMapper, PmsSkuStockMapper, SmsCouponHistoryMapper, SmsCouponMapper, SmsCouponProductCategoryRelationMapper, SmsCouponProductRelationMapper, SmsFlashPromotionLogMapper, SmsFlashPromotionMapper, SmsFlashPromotionProductRelationMapper, SmsFlashPromotionSessionMapper, SmsHomeAdvertiseMapper, SmsHomeBrandMapper, SmsHomeNewProductMapper, SmsHomeRecommendProductMapper, SmsHomeRecommendSubjectMapper, UmsAdminLoginLogMapper, UmsAdminMapper, UmsAdminPermissionRelationMapper, UmsAdminRoleRelationMapper, UmsGrowthChangeHistoryMapper, UmsIntegrationChangeHistoryMapper, UmsIntegrationConsumeSettingMapper, UmsMemberLevelMapper, UmsMemberLoginLogMapper, UmsMemberMapper, UmsMemberMemberTagRelationMapper, UmsMemberProductCategoryRelationMapper, UmsMemberReceiveAddressMapper, UmsMemberRuleSettingMapper, UmsMemberStatisticsInfoMapper, UmsMemberTagMapper, UmsMemberTaskMapper, UmsMenuMapper, UmsPermissionMapper, UmsResourceCategoryMapper, UmsResourceMapper, UmsRoleMapper, UmsRoleMenuRelationMapper, UmsRolePermissionRelationMapper, UmsRoleResourceRelationMapper. | Each pairs with the model entity and its Example class of the same stem; used by all ServiceImpl classes. Mappers whose entity has large text columns add WithBLOBs variants (CmsHelp, CmsPrefrenceArea, CmsSubject, CmsTopic, PmsBrand, PmsComment, PmsProductCategory, PmsProduct). |
| Model entities and Example classes (com.macro.mall.model) | One Serializable entity and one Example criteria builder per mapper stem listed above (for example PmsProduct and PmsProductExample, OmsOrder and OmsOrderExample). Examples expose createCriteria, or, orderByClause and andXxx predicates. | Used by mappers, services and DTOs that extend entities (for example OmsOrderDetail extends OmsOrder). |

### 4.4 Container mall-admin

#### 4.4.1 Configuration, security and validation components

| Component | Responsibility | Interactions |
|---|---|---|
| MallAdminApplication | Spring Boot entry point. | Scans com.macro.mall. |
| GlobalCorsConfig | Permissive CORS filter for all paths. | Registers CorsFilter. |
| MallSecurityConfig | Provides UserDetailsService (via UmsAdminService.loadUserByUsername) and DynamicSecurityService loading all UmsResource rows as URL-to-permission map. | Uses UmsAdminService, UmsResourceService. |
| MyBatisConfig | Enables transactions, scans mapper and dao packages. | Scans com.macro.mall.mapper and com.macro.mall.dao. |
| OssConfig | Creates Aliyun OSSClient from properties. | Used by OssServiceImpl. |
| SpringDocConfig | OpenAPI metadata with bearer JWT scheme and swagger-ui redirect. | Springdoc. |
| AdminUserDetails | UserDetails wrapping UmsAdmin and its UmsResource list as authorities (id:name). | Created by UmsAdminServiceImpl.loadUserByUsername. |
| FlagValidator / FlagValidatorClass | Bean-validation constraint restricting an Integer to listed values. | Used in PmsBrandParam, PmsProductAttributeParam, PmsProductCategoryParam. |

#### 4.4.2 Controllers

| Component | Responsibility | Interactions |
|---|---|---|
| CmsPrefrenceAreaController | Lists preference areas (/prefrenceArea). | CmsPrefrenceAreaService. |
| CmsSubjectController | Lists and pages subjects (/subject). | CmsSubjectService, CommonPage. |
| MinioController | Uploads and deletes files in MinIO, creates bucket and public-read policy on demand (/minio). | MinioClient, BucketPolicyConfigDto, MinioUploadDto. |
| OssController | Aliyun OSS upload policy and callback (/aliyun/oss). | OssService. |
| OmsCompanyAddressController | Lists company addresses. | OmsCompanyAddressService. |
| OmsOrderController | Order query, delivery, close, delete, detail, receiver, money and note updates (/order). | OmsOrderService. |
| OmsOrderReturnApplyController | Return application query, delete, detail, status update (/returnApply). | OmsOrderReturnApplyService. |
| OmsOrderReturnReasonController | CRUD and status of return reasons (/returnReason). | OmsOrderReturnReasonService. |
| OmsOrderSettingController | Reads and updates order timeout settings (/orderSetting). | OmsOrderSettingService. |
| PmsBrandController | Brand CRUD, batch delete, show and factory status (/brand). | PmsBrandService. |
| PmsProductAttributeCategoryController | Attribute category CRUD and list with attributes. | PmsProductAttributeCategoryService. |
| PmsProductAttributeController | Attribute CRUD and attribute info per category. | PmsProductAttributeService. |
| PmsProductCategoryController | Category CRUD, nav and show status, tree list. | PmsProductCategoryService. |
| PmsProductController | Product create, update, list, verify, publish, recommend, new and delete status. | PmsProductService. |
| PmsSkuStockController | SKU stock query and bulk update (/sku). | PmsSkuStockService. |
| SmsCouponController | Coupon CRUD (/coupon). | SmsCouponService. |
| SmsCouponHistoryController | Coupon claim history query. | SmsCouponHistoryService. |
| SmsFlashPromotionController | Flash promotion CRUD and status (/flash). | SmsFlashPromotionService. |
| SmsFlashPromotionProductRelationController | Flash promotion-product relation CRUD. | SmsFlashPromotionProductRelationService. |
| SmsFlashPromotionSessionController | Session CRUD, status, selectable sessions. | SmsFlashPromotionSessionService. |
| SmsHomeAdvertiseController | Home advertisement management. | SmsHomeAdvertiseService. |
| SmsHomeBrandController | Home recommended brands. | SmsHomeBrandService. |
| SmsHomeNewProductController | Home new products. | SmsHomeNewProductService. |
| SmsHomeRecommendProductController | Home popular products. | SmsHomeRecommendProductService. |
| SmsHomeRecommendSubjectController | Home recommended subjects. | SmsHomeRecommendSubjectService. |
| UmsAdminController | Register, login, refresh token, info, logout, list, update, password, status, role assignment (/admin). | UmsAdminService, UmsRoleService. |
| UmsMemberLevelController | Lists member levels. | UmsMemberLevelService. |
| UmsMenuController | Menu CRUD and tree list. | UmsMenuService. |
| UmsResourceCategoryController | Resource category CRUD. | UmsResourceCategoryService. |
| UmsResourceController | Resource CRUD and refresh of security metadata cache. | UmsResourceService, DynamicSecurityMetadataSource. |
| UmsRoleController | Role CRUD, menu and resource allocation. | UmsRoleService. |

#### 4.4.3 Services

| Component | Responsibility | Interactions |
|---|---|---|
| CmsPrefrenceAreaServiceImpl | Lists preference areas. | CmsPrefrenceAreaMapper. |
| CmsSubjectServiceImpl | Lists and keyword-pages subjects. | CmsSubjectMapper, PageHelper. |
| OmsCompanyAddressServiceImpl | Lists company addresses. | OmsCompanyAddressMapper. |
| OmsOrderServiceImpl | Order query, delivery, closing, soft delete, detail, edits; records operation history. | OmsOrderMapper, OmsOrderDao, OmsOrderOperateHistoryDao, OmsOrderOperateHistoryMapper. |
| OmsOrderReturnApplyServiceImpl | Return application list, delete and status transitions. | OmsOrderReturnApplyDao, OmsOrderReturnApplyMapper. |
| OmsOrderReturnReasonServiceImpl | Return reason CRUD. | OmsOrderReturnReasonMapper. |
| OmsOrderSettingServiceImpl | Order setting read and update. | OmsOrderSettingMapper. |
| OssServiceImpl | Generates signed OSS post policy and callback data. | OSSClient, OssPolicyResult, OssCallbackParam. |
| PmsBrandServiceImpl | Brand CRUD, renames products' brand name. | PmsBrandMapper, PmsProductMapper. |
| PmsProductAttributeCategoryServiceImpl | Attribute category CRUD. | PmsProductAttributeCategoryMapper, PmsProductAttributeCategoryDao. |
| PmsProductAttributeServiceImpl | Attribute CRUD and category counters. | PmsProductAttributeMapper, PmsProductAttributeCategoryMapper, PmsProductAttributeDao. |
| PmsProductCategoryServiceImpl | Category CRUD, level calculation, attribute relations. | PmsProductCategoryMapper, PmsProductMapper, PmsProductCategoryAttributeRelationDao and Mapper, PmsProductCategoryDao. |
| PmsProductServiceImpl | Product creation and update with ladder, full-reduction, member price, SKU, attributes, subject and preference-area relations; reflection helper relateAndInsertList; verify records. | Many Mapper and Dao pairs (PmsMemberPrice, PmsProductLadder, PmsProductFullReduction, PmsSkuStock, PmsProductAttributeValue, CmsSubjectProductRelation, CmsPrefrenceAreaProductRelation), PmsProductDao, PmsProductVertifyRecordDao. |
| PmsSkuStockServiceImpl | SKU query and replace. | PmsSkuStockMapper, PmsSkuStockDao. |
| SmsCouponServiceImpl | Coupon CRUD with product and category relations. | SmsCouponMapper, relation Mappers and Daos, SmsCouponDao. |
| SmsCouponHistoryServiceImpl | Coupon history query. | SmsCouponHistoryMapper. |
| SmsFlashPromotionServiceImpl | Flash promotion CRUD. | SmsFlashPromotionMapper. |
| SmsFlashPromotionSessionServiceImpl | Session CRUD and product counts. | SmsFlashPromotionSessionMapper, SmsFlashPromotionProductRelationService. |
| SmsFlashPromotionProductRelationServiceImpl | Relation CRUD, count. | SmsFlashPromotionProductRelationMapper and Dao. |
| SmsHomeAdvertiseServiceImpl | Advertisement CRUD and date-range query. | SmsHomeAdvertiseMapper. |
| SmsHomeBrandServiceImpl, SmsHomeNewProductServiceImpl, SmsHomeRecommendProductServiceImpl, SmsHomeRecommendSubjectServiceImpl | Add, sort, delete, set recommend status and page home recommendation records. | Corresponding SmsHome* Mapper. |
| UmsAdminServiceImpl | Admin registration, login (JWT, login log), update, delete, role assignment, password change, cached user and resource lookup. | UmsAdminMapper, UmsAdminRoleRelationMapper and Dao, UmsAdminLoginLogMapper, PasswordEncoder, JwtTokenUtil, UmsAdminCacheService via SpringUtil, RequestUtil, Asserts. |
| UmsAdminCacheServiceImpl | Redis cache of admin and resource lists and targeted invalidation. | RedisService, UmsAdminService, UmsAdminRoleRelationMapper and Dao. |
| UmsMemberLevelServiceImpl | Lists member levels. | UmsMemberLevelMapper. |
| UmsMenuServiceImpl | Menu CRUD and tree building. | UmsMenuMapper. |
| UmsResourceCategoryServiceImpl | Resource category CRUD. | UmsResourceCategoryMapper. |
| UmsResourceServiceImpl | Resource CRUD with cache invalidation. | UmsResourceMapper, UmsAdminCacheService. |
| UmsRoleServiceImpl | Role CRUD, menu and resource allocation. | UmsRoleMapper, UmsRoleMenuRelationMapper, UmsRoleResourceRelationMapper, UmsRoleDao, UmsAdminCacheService. |

The corresponding service interfaces (for example OmsOrderService, PmsProductService, UmsAdminService, UmsAdminCacheService) define the contracts and declare @Transactional boundaries.

#### 4.4.4 DAO interfaces and DTOs

| Component | Responsibility | Interactions |
|---|---|---|
| DAO interfaces | CmsPrefrenceAreaProductRelationDao, CmsSubjectProductRelationDao, OmsOrderDao, OmsOrderOperateHistoryDao, OmsOrderReturnApplyDao, PmsMemberPriceDao, PmsProductAttributeCategoryDao, PmsProductAttributeDao, PmsProductAttributeValueDao, PmsProductCategoryAttributeRelationDao, PmsProductCategoryDao, PmsProductDao, PmsProductFullReductionDao, PmsProductLadderDao, PmsProductVertifyRecordDao, PmsSkuStockDao, SmsCouponDao, SmsCouponProductCategoryRelationDao, SmsCouponProductRelationDao, SmsFlashPromotionProductRelationDao, UmsAdminRoleRelationDao, UmsRoleDao provide batch insert and join queries. | Used by the ServiceImpl classes above. |
| DTO classes | BucketPolicyConfigDto, MinioUploadDto, OmsMoneyInfoParam, OmsOrderDeliveryParam, OmsOrderDetail, OmsOrderQueryParam, OmsOrderReturnApplyResult, OmsReceiverInfoParam, OmsReturnApplyQueryParam, OmsUpdateStatusParam, OssCallbackParam, OssCallbackResult, OssPolicyResult, PmsBrandParam, PmsProductAttributeCategoryItem, PmsProductAttributeParam, PmsProductCategoryParam, PmsProductCategoryWithChildrenItem, PmsProductParam, PmsProductQueryParam, PmsProductResult, ProductAttrInfo, SmsCouponParam, SmsFlashPromotionProduct, SmsFlashPromotionSessionDetail, UmsAdminLoginParam, UmsAdminParam, UmsMenuNode, UpdateAdminPasswordParam. | Carry request and response data between controllers, services and DAOs; many extend generated entities. |

### 4.5 Container mall-portal

| Component | Responsibility | Interactions |
|---|---|---|
| MallPortalApplication | Entry point scanning com.macro.mall. | Spring Boot. |
| AlipayConfig | Properties (prefix alipay) for gateway, keys, URLs. | Read by AlipayClientConfig, AlipayController, AlipayServiceImpl. |
| AlipayClientConfig | Builds DefaultAlipayClient. | AlipayConfig. |
| GlobalCorsConfig, JacksonConfig, MyBatisConfig, SpringDocConfig, SpringTaskConfig | CORS, non-null Jackson mapper, mapper scan, OpenAPI, scheduling enablement. | Spring infrastructure. |
| MallSecurityConfig | UserDetailsService backed by UmsMemberService. | UmsMemberService. |
| RabbitMqConfig | Declares direct exchanges, the cancel queue, the TTL queue with dead-letter routing, and bindings. | QueueEnum. |
| QueueEnum | Exchange, queue and route key constants. | Used by RabbitMqConfig, CancelOrderSender. |
| CancelOrderSender | Publishes delayed order-cancel messages with per-message expiration. | AmqpTemplate, QueueEnum. |
| CancelOrderReceiver | Consumes mall.order.cancel and cancels the order. | OmsPortalOrderService. |
| OrderTimeOutCancelTask | Scheduled cron every ten minutes to cancel timed-out orders (not annotated as a bean in the source). | OmsPortalOrderService. |
| AlipayController | Alipay page pay, wap pay, async notify, query (/alipay). | AlipayService, AlipayConfig. |
| HomeController | Home content, recommended, hot, new products, categories, subjects (/home). | HomeService. |
| MemberAttentionController | Brand attention CRUD (/member/attention). | MemberAttentionService. |
| MemberProductCollectionController | Product collection management. | MemberCollectionService. |
| MemberReadHistoryController | Read history management. | MemberReadHistoryService. |
| OmsCartItemController | Cart management (/cart). | OmsCartItemService, UmsMemberService. |
| OmsPortalOrderController | Confirm order, generate order, pay success, cancel, list, detail, receive, delete (/order). | OmsPortalOrderService. |
| OmsPortalOrderReturnApplyController | Create return application. | OmsPortalOrderReturnApplyService. |
| PmsPortalBrandController | Recommended brands, detail, products. | PmsPortalBrandService. |
| PmsPortalProductController | Search, category tree, detail. | PmsPortalProductService. |
| UmsMemberController | Register, login, info, auth code, password, token refresh (/sso). | UmsMemberService. |
| UmsMemberCouponController | Claim and list coupons. | UmsMemberCouponService, OmsCartItemService, UmsMemberService. |
| UmsMemberReceiveAddressController | Address CRUD. | UmsMemberReceiveAddressService. |
| HomeDao, PortalOrderDao, PortalOrderItemDao, PortalProductDao, SmsCouponHistoryDao | Custom SQL for home content, order detail and stock updates, batch item insert, cart product and promotion lookup, coupon history details. | Used by service implementations. |
| Domain classes | AliPayParam, CartProduct, CartPromotionItem, ConfirmOrderResult, FlashPromotionProduct, HomeContentResult, HomeFlashPromotion, MemberDetails, OmsOrderDetail, OmsOrderReturnApplyParam, OrderParam, PmsPortalProductDetail, PmsProductCategoryNode, PromotionProduct, QueueEnum, SmsCouponHistoryDetail. | Transfer objects and view models. |
| MemberBrandAttention, MemberProductCollection, MemberReadHistory | MongoDB documents. | Used by the three repositories. |
| MemberBrandAttentionRepository, MemberProductCollectionRepository, MemberReadHistoryRepository | Spring Data MongoDB repositories. | MongoDB. |
| AlipayServiceImpl | Builds Alipay pay forms, verifies notify signature, queries trades, triggers payment success. | AlipayClient, AlipayConfig, OmsOrderMapper, OmsPortalOrderService. |
| HomeServiceImpl | Assembles home content including current flash sale session. | Advertise, flash promotion, product, category, subject Mappers, HomeDao, DateUtil. |
| MemberAttentionServiceImpl, MemberCollectionServiceImpl, MemberReadHistoryServiceImpl | Maintain Mongo documents, optionally enriched from SQL when mongo.insert.sqlEnable is true. | Repositories, PmsBrandMapper or PmsProductMapper, UmsMemberService. |
| OmsCartItemServiceImpl | Cart operations and promotion calculation. | OmsCartItemMapper, PortalProductDao, OmsPromotionService, UmsMemberService. |
| OmsPromotionServiceImpl | Computes single, ladder, full-reduction promotions per cart. | PortalProductDao. |
| OmsPortalOrderServiceImpl | Confirmation and creation of orders with coupons, integration, stock locking, order number from Redis, delay message; payment, cancellation, receipt, deletion, listing. | Many Mappers, PortalOrderDao, PortalOrderItemDao, SmsCouponHistoryDao, RedisService, CancelOrderSender, UmsMemberService, OmsCartItemService, UmsMemberReceiveAddressService, UmsMemberCouponService. |
| OmsPortalOrderReturnApplyServiceImpl | Creates return applications. | OmsOrderReturnApplyMapper. |
| PmsPortalBrandServiceImpl | Brand queries. | HomeDao, PmsBrandMapper, PmsProductMapper. |
| PmsPortalProductServiceImpl | Product search, category tree, product detail. | Product, category, brand, attribute, SKU, ladder, reduction Mappers, PortalProductDao. |
| UmsMemberCacheServiceImpl | Redis cache for members and auth codes. | RedisService, UmsMemberMapper, CacheException. |
| UmsMemberCouponServiceImpl | Claim coupons, list history and usable coupons. | Coupon Mappers, SmsCouponHistoryDao, UmsMemberService. |
| UmsMemberReceiveAddressServiceImpl | Address CRUD for current member. | UmsMemberReceiveAddressMapper, UmsMemberService. |
| UmsMemberServiceImpl | Registration, auth code, password update, login, current member, integration update. | UmsMemberMapper, UmsMemberLevelMapper, UmsMemberCacheService, PasswordEncoder, JwtTokenUtil. |
| DateUtil | Date and time normalisation. | Used by HomeServiceImpl. |

### 4.6 Container mall-search

| Component | Responsibility | Interactions |
|---|---|---|
| MallSearchApplication | Entry point. | Spring Boot. |
| MyBatisConfig, SpringDocConfig | Mapper scan and OpenAPI. | Spring infrastructure. |
| EsProductController | Import, create, delete, simple and composite search, recommend, related info (/esProduct). | EsProductService. |
| EsProductService / EsProductServiceImpl | Index management and Elasticsearch query construction with weighted function scores and aggregations. | EsProductDao, EsProductRepository, ElasticsearchTemplate. |
| EsProductDao | MyBatis query for products to index. | Relational database. |
| EsProductRepository | Spring Data Elasticsearch repository with findByNameOrSubTitleOrKeywords. | Elasticsearch. |
| EsProduct, EsProductAttributeValue, EsProductRelatedInfo | Index document, nested attribute document, related-info result. | Used by service and controller. |

### 4.7 Container mall-demo

| Component | Responsibility | Interactions |
|---|---|---|
| MallDemoApplication | Entry point. | Spring Boot. |
| DemoController | Brand CRUD sample (/brand). | DemoService. |
| RestTemplateDemoController | Demonstrates RestTemplate calls to mall-admin (/template). | RestTemplate, host.mall.admin property. |
| DemoService / DemoServiceImpl | Brand operations. | PmsBrandMapper, PageHelper. |
| PmsBrandDto | Validated brand input. | FlagValidator. |
| FlagValidator / FlagValidatorClass | Demo-local flag constraint (rejects null). | Used by PmsBrandDto. |
| SecurityConfig | Permits all requests, BCrypt encoder, UserDetailsService from UmsAdminMapper. | AdminUserDetails, UmsAdminMapper. |
| AdminUserDetails | Demo user details with fixed authority TEST. | UmsAdmin. |
| MyBatisConfig, RestTemplateConfig, SpringDocConfig | Mapper scan, RestTemplate bean, OpenAPI. | Spring infrastructure. |