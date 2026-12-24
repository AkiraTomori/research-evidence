# Sơ đồ có kiểm chứng: `de.codecentric.boot.admin.server.services`

- 18 class; đề xuất 18 quan hệ; **giữ 18** (18 trực tiếp, 0 gián tiếp), bỏ 0 (không có bằng chứng).
- Quét trước xác nhận 18; quét kế thừa 0; agent xác nhận 0; bằng chứng agent dẫn không khớp tên đích: 0.
- Chi phí theo giá API $0.05; sinh $0.05/17s.

Ký hiệu: `-->` trực tiếp, `-.->` có điều kiện, `--o` gián tiếp hoặc cần xem (qua class cha/interface, hoặc bằng chứng không nhắc tên đích).

```mermaid
flowchart LR
  EndpointDetectionTrigger -->|extends| AbstractEventHandler
  InfoUpdateTrigger -->|extends| AbstractEventHandler
  StatusUpdateTrigger -->|extends| AbstractEventHandler
  EndpointDetectionTrigger -->|triggers endpoint detection| EndpointDetector
  InfoUpdateTrigger -->|triggers info updates| InfoUpdater
  InfoUpdateTrigger -->|schedules periodic checks| IntervalCheck
  StatusUpdateTrigger -->|triggers status updates| StatusUpdater
  StatusUpdateTrigger -->|schedules periodic checks| IntervalCheck
  InfoUpdater -->|uses for media types| ApiMediaTypeHandler
  StatusUpdater -->|uses for media types| ApiMediaTypeHandler
  StatusUpdater -->|caches health groups| HealthGroupsCache
  InMemoryHealthGroupsCache -->|implements| HealthGroupsCache
  HealthGroupsCacheCleanupListener -->|evicts entries on deregistration| HealthGroupsCache
  ApplicationRegistry -->|builds applications from registered inst| InstanceRegistry
  InstanceRegistry -->|generates instance ids| InstanceIdGenerator
  InstanceRegistry -->|filters instances| InstanceFilter
  HashingInstanceUrlIdGenerator -->|implements| InstanceIdGenerator
  CloudFoundryInstanceIdGenerator -->|delegates to fallback generator| InstanceIdGenerator
```

## Quan hệ trực tiếp

| Quan hệ | Kết luận | Bởi | Bằng chứng | Khớp | Lý do |
|---|---|---|---|---|---|
| EndpointDetectionTrigger->AbstractEventHandler | supported | quét trước | spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/EndpointDetectionTrigger.java:30 | ✅ | tên AbstractEventHandler xuất hiện trong code của EndpointDetectionTrigger |
| InfoUpdateTrigger->AbstractEventHandler | supported | quét trước | spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/InfoUpdateTrigger.java:38 | ✅ | tên AbstractEventHandler xuất hiện trong code của InfoUpdateTrigger |
| StatusUpdateTrigger->AbstractEventHandler | supported | quét trước | spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/StatusUpdateTrigger.java:37 | ✅ | tên AbstractEventHandler xuất hiện trong code của StatusUpdateTrigger |
| EndpointDetectionTrigger->EndpointDetector | supported | quét trước | spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/EndpointDetectionTrigger.java:34<br>spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/EndpointDetectionTrigger.java:36 | ✅ | tên EndpointDetector xuất hiện trong code của EndpointDetectionTrigger |
| InfoUpdateTrigger->InfoUpdater | supported | quét trước | spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/InfoUpdateTrigger.java:42<br>spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/InfoUpdateTrigger.java:50<br>spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/InfoUpdateTrigger.java:55 | ✅ | tên InfoUpdater xuất hiện trong code của InfoUpdateTrigger |
| InfoUpdateTrigger->IntervalCheck | supported | quét trước | spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/InfoUpdateTrigger.java:44<br>spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/InfoUpdateTrigger.java:59 | ✅ | tên IntervalCheck xuất hiện trong code của InfoUpdateTrigger |
| StatusUpdateTrigger->StatusUpdater | supported | quét trước | spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/StatusUpdateTrigger.java:41<br>spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/StatusUpdateTrigger.java:49<br>spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/StatusUpdateTrigger.java:54 | ✅ | tên StatusUpdater xuất hiện trong code của StatusUpdateTrigger |
| StatusUpdateTrigger->IntervalCheck | supported | quét trước | spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/StatusUpdateTrigger.java:43<br>spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/StatusUpdateTrigger.java:58 | ✅ | tên IntervalCheck xuất hiện trong code của StatusUpdateTrigger |
| InfoUpdater->ApiMediaTypeHandler | supported | quét trước | spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/InfoUpdater.java:53<br>spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/InfoUpdater.java:56 | ✅ | tên ApiMediaTypeHandler xuất hiện trong code của InfoUpdater |
| StatusUpdater->ApiMediaTypeHandler | supported | quét trước | spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/StatusUpdater.java:63<br>spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/StatusUpdater.java:72 | ✅ | tên ApiMediaTypeHandler xuất hiện trong code của StatusUpdater |
| StatusUpdater->HealthGroupsCache | supported | quét trước | spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/StatusUpdater.java:67<br>spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/StatusUpdater.java:72 | ✅ | tên HealthGroupsCache xuất hiện trong code của StatusUpdater |
| InMemoryHealthGroupsCache->HealthGroupsCache | supported | quét trước | spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/InMemoryHealthGroupsCache.java:29 | ✅ | tên HealthGroupsCache xuất hiện trong code của InMemoryHealthGroupsCache |
| HealthGroupsCacheCleanupListener->HealthGroupsCache | supported | quét trước | spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/HealthGroupsCacheCleanupListener.java:44<br>spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/HealthGroupsCacheCleanupListener.java:56 | ✅ | tên HealthGroupsCache xuất hiện trong code của HealthGroupsCacheCleanupListener |
| ApplicationRegistry->InstanceRegistry | supported | quét trước | spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/ApplicationRegistry.java:50<br>spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/ApplicationRegistry.java:54 | ✅ | tên InstanceRegistry xuất hiện trong code của ApplicationRegistry |
| InstanceRegistry->InstanceIdGenerator | supported | quét trước | spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/InstanceRegistry.java:40<br>spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/InstanceRegistry.java:46<br>spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/InstanceRegistry.java:51 | ✅ | tên InstanceIdGenerator xuất hiện trong code của InstanceRegistry |
| InstanceRegistry->InstanceFilter | supported | quét trước | spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/InstanceRegistry.java:42<br>spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/InstanceRegistry.java:46<br>spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/InstanceRegistry.java:51 | ✅ | tên InstanceFilter xuất hiện trong code của InstanceRegistry |
| HashingInstanceUrlIdGenerator->InstanceIdGenerator | supported | quét trước | spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/HashingInstanceUrlIdGenerator.java:29 | ✅ | tên InstanceIdGenerator xuất hiện trong code của HashingInstanceUrlIdGenerator |
| CloudFoundryInstanceIdGenerator->InstanceIdGenerator | supported | quét trước | spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/CloudFoundryInstanceIdGenerator.java:30<br>spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/CloudFoundryInstanceIdGenerator.java:32<br>spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/services/CloudFoundryInstanceIdGenerator.java:34 | ✅ | tên InstanceIdGenerator xuất hiện trong code của CloudFoundryInstanceIdGenerator |

## Quan hệ gián tiếp / cần xem

| Quan hệ | Kết luận | Bởi | Bằng chứng | Khớp | Lý do |
|---|---|---|---|---|---|

## Quan hệ bị bỏ

| Quan hệ | Kết luận | Lý do |
|---|---|---|
