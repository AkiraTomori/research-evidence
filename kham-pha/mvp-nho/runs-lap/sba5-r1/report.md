# Sơ đồ có kiểm chứng: `de.codecentric.boot.admin.server.notify`

- 23 class; đề xuất 13 quan hệ; **giữ 13** (13 trực tiếp, 0 gián tiếp), bỏ 0 (không có bằng chứng).
- Quét trước xác nhận 13; quét kế thừa 0; agent xác nhận 0; bằng chứng agent dẫn không khớp tên đích: 0.
- Chi phí theo giá API $0.05; sinh $0.05/9s.

Ký hiệu: `-->` trực tiếp, `-.->` có điều kiện, `--o` gián tiếp (qua class cha/interface).

```mermaid
flowchart LR
  AbstractEventNotifier -->|implements| Notifier
  AbstractStatusChangeNotifier -->|extends| AbstractEventNotifier
  CompositeNotifier -->|implements and delegates to several noti| Notifier
  RemindingNotifier -->|extends| AbstractEventNotifier
  RemindingNotifier -->|delegates reminders to| Notifier
  NotificationTrigger -->|passes instance events to| Notifier
  HazelcastNotificationTrigger -->|extends| NotificationTrigger
  HazelcastNotificationTrigger -->|sends notifications through| Notifier
  LoggingNotifier -->|extends| AbstractStatusChangeNotifier
  MailNotifier -->|extends| AbstractStatusChangeNotifier
  MicrosoftTeamsNotifier -->|extends| AbstractStatusChangeNotifier
  OpsGenieNotifier -->|extends| AbstractStatusChangeNotifier
  PagerdutyNotifier -->|extends| AbstractStatusChangeNotifier
```

## Quan hệ trực tiếp

| Quan hệ | Kết luận | Bởi | Bằng chứng | Khớp | Lý do |
|---|---|---|---|---|---|
| AbstractEventNotifier->Notifier | supported | quét trước | spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/notify/AbstractEventNotifier.java:32 | ✅ | tên Notifier xuất hiện trong code của AbstractEventNotifier |
| AbstractStatusChangeNotifier->AbstractEventNotifier | supported | quét trước | spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/notify/AbstractStatusChangeNotifier.java:37 | ✅ | tên AbstractEventNotifier xuất hiện trong code của AbstractStatusChangeNotifier |
| CompositeNotifier->Notifier | supported | quét trước | spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/notify/CompositeNotifier.java:32<br>spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/notify/CompositeNotifier.java:36<br>spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/notify/CompositeNotifier.java:38 | ✅ | tên Notifier xuất hiện trong code của CompositeNotifier |
| RemindingNotifier->AbstractEventNotifier | supported | quét trước | spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/notify/RemindingNotifier.java:49 | ✅ | tên AbstractEventNotifier xuất hiện trong code của RemindingNotifier |
| RemindingNotifier->Notifier | supported | quét trước | spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/notify/RemindingNotifier.java:57<br>spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/notify/RemindingNotifier.java:69 | ✅ | tên Notifier xuất hiện trong code của RemindingNotifier |
| NotificationTrigger->Notifier | supported | quét trước | spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/notify/NotificationTrigger.java:37<br>spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/notify/NotificationTrigger.java:39 | ✅ | tên Notifier xuất hiện trong code của NotificationTrigger |
| HazelcastNotificationTrigger->NotificationTrigger | supported | quét trước | spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/notify/HazelcastNotificationTrigger.java:29 | ✅ | tên NotificationTrigger xuất hiện trong code của HazelcastNotificationTrigger |
| HazelcastNotificationTrigger->Notifier | supported | quét trước | spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/notify/HazelcastNotificationTrigger.java:35 | ✅ | tên Notifier xuất hiện trong code của HazelcastNotificationTrigger |
| LoggingNotifier->AbstractStatusChangeNotifier | supported | quét trước | spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/notify/LoggingNotifier.java:33 | ✅ | tên AbstractStatusChangeNotifier xuất hiện trong code của LoggingNotifier |
| MailNotifier->AbstractStatusChangeNotifier | supported | quét trước | spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/notify/MailNotifier.java:44 | ✅ | tên AbstractStatusChangeNotifier xuất hiện trong code của MailNotifier |
| MicrosoftTeamsNotifier->AbstractStatusChangeNotifier | supported | quét trước | spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/notify/MicrosoftTeamsNotifier.java:55 | ✅ | tên AbstractStatusChangeNotifier xuất hiện trong code của MicrosoftTeamsNotifier |
| OpsGenieNotifier->AbstractStatusChangeNotifier | supported | quét trước | spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/notify/OpsGenieNotifier.java:50 | ✅ | tên AbstractStatusChangeNotifier xuất hiện trong code của OpsGenieNotifier |
| PagerdutyNotifier->AbstractStatusChangeNotifier | supported | quét trước | spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/notify/PagerdutyNotifier.java:45 | ✅ | tên AbstractStatusChangeNotifier xuất hiện trong code của PagerdutyNotifier |

## Quan hệ gián tiếp

| Quan hệ | Kết luận | Bởi | Bằng chứng | Khớp | Lý do |
|---|---|---|---|---|---|

## Quan hệ bị bỏ

| Quan hệ | Kết luận | Lý do |
|---|---|---|
