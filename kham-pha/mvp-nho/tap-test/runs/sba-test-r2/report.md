# Sơ đồ có kiểm chứng: `de.codecentric.boot.admin.server.services`

- 18 class; đề xuất 18 quan hệ; **giữ 18** (18 trực tiếp, 0 gián tiếp), bỏ 0 (không có bằng chứng).
- Quét trước xác nhận 18; quét kế thừa 0; agent xác nhận 0; bằng chứng agent dẫn không khớp tên đích: 0.
- Chi phí theo giá API $0.05; sinh $0.05/14s.

Ký hiệu: `-->` trực tiếp, `-.->` có điều kiện, `--o` gián tiếp hoặc cần xem (qua class cha/interface, hoặc bằng chứng không nhắc tên đích).

```mermaid
flowchart LR
  ApplicationRegistry -->|delegates instance persistence and looku| InstanceRegistry
  InstanceRegistry -->|generates instance ids with| InstanceIdGenerator
  InstanceRegistry -->|filters instances with| InstanceFilter
  CloudFoundryInstanceIdGenerator -->|implements, and falls back to another ge| InstanceIdGenerator
  HashingInstanceUrlIdGenerator -->|implements| InstanceIdGenerator
  InMemoryHealthGroupsCache -->|implements| HealthGroupsCache
  HealthGroupsCacheCleanupListener -->|removes cache entries of deregistered in| HealthGroupsCache
  StatusUpdater -->|caches health groups in| HealthGroupsCache
  StatusUpdater -->|uses for API media types| ApiMediaTypeHandler
  InfoUpdater -->|uses for API media types| ApiMediaTypeHandler
  EndpointDetectionTrigger -->|extends| AbstractEventHandler
  InfoUpdateTrigger -->|extends| AbstractEventHandler
  StatusUpdateTrigger -->|extends| AbstractEventHandler
  EndpointDetectionTrigger -->|triggers endpoint detection| EndpointDetector
  InfoUpdateTrigger -->|triggers info updates| InfoUpdater
  StatusUpdateTrigger -->|triggers status updates| StatusUpdater
  InfoUpdateTrigger -->|schedules periodic checks with| IntervalCheck
  StatusUpdateTrigger -->|schedules periodic checks with| IntervalCheck
```

## Quan hệ trực tiếp

| Quan hệ | Kết luận | Bởi | Bằng chứng | Khớp | Lý do |
|---|---|---|---|---|---|
| ApplicationRegistry->InstanceRegistry | supported | quét trước | spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/ApplicationRegistry.java:50<br>spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/ApplicationRegistry.java:54 | ✅ | tên InstanceRegistry xuất hiện trong code của ApplicationRegistry |
| InstanceRegistry->InstanceIdGenerator | supported | quét trước | spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/InstanceRegistry.java:40<br>spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/InstanceRegistry.java:46<br>spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/InstanceRegistry.java:51 | ✅ | tên InstanceIdGenerator xuất hiện trong code của InstanceRegistry |
| InstanceRegistry->InstanceFilter | supported | quét trước | spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/InstanceRegistry.java:42<br>spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/InstanceRegistry.java:46<br>spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/InstanceRegistry.java:51 | ✅ | tên InstanceFilter xuất hiện trong code của InstanceRegistry |
| CloudFoundryInstanceIdGenerator->InstanceIdGenerator | supported | quét trước | spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/CloudFoundryInstanceIdGenerator.java:30<br>spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/CloudFoundryInstanceIdGenerator.java:32<br>spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/CloudFoundryInstanceIdGenerator.java:34 | ✅ | tên InstanceIdGenerator xuất hiện trong code của CloudFoundryInstanceIdGenerator |
| HashingInstanceUrlIdGenerator->InstanceIdGenerator | supported | quét trước | spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/HashingInstanceUrlIdGenerator.java:29 | ✅ | tên InstanceIdGenerator xuất hiện trong code của HashingInstanceUrlIdGenerator |
| InMemoryHealthGroupsCache->HealthGroupsCache | supported | quét trước | spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/InMemoryHealthGroupsCache.java:29 | ✅ | tên HealthGroupsCache xuất hiện trong code của InMemoryHealthGroupsCache |
| HealthGroupsCacheCleanupListener->HealthGroupsCache | supported | quét trước | spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/HealthGroupsCacheCleanupListener.java:44<br>spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/HealthGroupsCacheCleanupListener.java:56 | ✅ | tên HealthGroupsCache xuất hiện trong code của HealthGroupsCacheCleanupListener |
| StatusUpdater->HealthGroupsCache | supported | quét trước | spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/StatusUpdater.java:67<br>spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/StatusUpdater.java:72 | ✅ | tên HealthGroupsCache xuất hiện trong code của StatusUpdater |
| StatusUpdater->ApiMediaTypeHandler | supported | quét trước | spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/StatusUpdater.java:63<br>spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/StatusUpdater.java:72 | ✅ | tên ApiMediaTypeHandler xuất hiện trong code của StatusUpdater |
| InfoUpdater->ApiMediaTypeHandler | supported | quét trước | spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/InfoUpdater.java:53<br>spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/InfoUpdater.java:56 | ✅ | tên ApiMediaTypeHandler xuất hiện trong code của InfoUpdater |
| EndpointDetectionTrigger->AbstractEventHandler | supported | quét trước | spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/EndpointDetectionTrigger.java:30 | ✅ | tên AbstractEventHandler xuất hiện trong code của EndpointDetectionTrigger |
| InfoUpdateTrigger->AbstractEventHandler | supported | quét trước | spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/InfoUpdateTrigger.java:38 | ✅ | tên AbstractEventHandler xuất hiện trong code của InfoUpdateTrigger |
| StatusUpdateTrigger->AbstractEventHandler | supported | quét trước | spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/StatusUpdateTrigger.java:37 | ✅ | tên AbstractEventHandler xuất hiện trong code của StatusUpdateTrigger |
| EndpointDetectionTrigger->EndpointDetector | supported | quét trước | spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/EndpointDetectionTrigger.java:34<br>spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/EndpointDetectionTrigger.java:36 | ✅ | tên EndpointDetector xuất hiện trong code của EndpointDetectionTrigger |
| InfoUpdateTrigger->InfoUpdater | supported | quét trước | spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/InfoUpdateTrigger.java:42<br>spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/InfoUpdateTrigger.java:50<br>spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/InfoUpdateTrigger.java:55 | ✅ | tên InfoUpdater xuất hiện trong code của InfoUpdateTrigger |
| StatusUpdateTrigger->StatusUpdater | supported | quét trước | spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/StatusUpdateTrigger.java:41<br>spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/StatusUpdateTrigger.java:49<br>spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/StatusUpdateTrigger.java:54 | ✅ | tên StatusUpdater xuất hiện trong code của StatusUpdateTrigger |
| InfoUpdateTrigger->IntervalCheck | supported | quét trước | spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/InfoUpdateTrigger.java:44<br>spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/InfoUpdateTrigger.java:59 | ✅ | tên IntervalCheck xuất hiện trong code của InfoUpdateTrigger |
| StatusUpdateTrigger->IntervalCheck | supported | quét trước | spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/StatusUpdateTrigger.java:43<br>spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/StatusUpdateTrigger.java:58 | ✅ | tên IntervalCheck xuất hiện trong code của StatusUpdateTrigger |

## Quan hệ gián tiếp / cần xem

| Quan hệ | Kết luận | Bởi | Bằng chứng | Khớp | Lý do |
|---|---|---|---|---|---|

## Quan hệ bị bỏ

| Quan hệ | Kết luận | Lý do |
|---|---|---|
