# Sơ đồ có kiểm chứng: `de.codecentric.boot.admin.server.notify`

- 23 class; đề xuất 23 quan hệ; **giữ 23** (13 trực tiếp, 10 gián tiếp), bỏ 0 (không có bằng chứng).
- Quét trước xác nhận 13; quét kế thừa 10; agent xác nhận 0; bằng chứng agent dẫn không khớp tên đích: 0.
- Chi phí theo giá API $0.00; không gọi agent.

Ký hiệu: `-->` trực tiếp, `-.->` có điều kiện, `--o` gián tiếp (qua class cha/interface).

```mermaid
flowchart LR
  AbstractEventNotifier -->|implements| Notifier
  AbstractStatusChangeNotifier -->|extends; filters events down to status c| AbstractEventNotifier
  CompositeNotifier -->|implements and delegates to a list of no| Notifier
  RemindingNotifier -->|extends| AbstractEventNotifier
  RemindingNotifier -->|wraps a delegate and re-sends reminders | Notifier
  NotificationTrigger -->|passes instance events to the notifier| Notifier
  HazelcastNotificationTrigger -->|extends; only the cluster leader trigger| NotificationTrigger
  HazelcastNotificationTrigger -->|calls the notifier| Notifier
  LoggingNotifier -->|extends| AbstractStatusChangeNotifier
  MailNotifier -->|extends| AbstractStatusChangeNotifier
  MicrosoftTeamsNotifier -->|extends| AbstractStatusChangeNotifier
  OpsGenieNotifier -->|extends| AbstractStatusChangeNotifier
  PagerdutyNotifier -->|extends| AbstractStatusChangeNotifier
  DingTalkNotifier --o|gián tiếp qua DingTalkNotifier| AbstractStatusChangeNotifier
  DiscordNotifier --o|gián tiếp qua DiscordNotifier| AbstractStatusChangeNotifier
  FeiShuNotifier --o|gián tiếp qua FeiShuNotifier| AbstractStatusChangeNotifier
  HipchatNotifier --o|gián tiếp qua HipchatNotifier| AbstractStatusChangeNotifier
  LetsChatNotifier --o|gián tiếp qua LetsChatNotifier| AbstractStatusChangeNotifier
  MattermostNotifier --o|gián tiếp qua MattermostNotifier| AbstractStatusChangeNotifier
  RocketChatNotifier --o|gián tiếp qua RocketChatNotifier| AbstractStatusChangeNotifier
  SlackNotifier --o|gián tiếp qua SlackNotifier| AbstractStatusChangeNotifier
  TelegramNotifier --o|gián tiếp qua TelegramNotifier| AbstractStatusChangeNotifier
  WebexNotifier --o|gián tiếp qua WebexNotifier| AbstractStatusChangeNotifier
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
| DingTalkNotifier->AbstractStatusChangeNotifier | supported | quét kế thừa | spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/notify/DingTalkNotifier.java:47<br>spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/notify/filter/AbstractContentNotifier.java:72 | ✅ | DingTalkNotifier kế thừa AbstractStatusChangeNotifier qua DingTalkNotifier |
| DiscordNotifier->AbstractStatusChangeNotifier | supported | quét kế thừa | spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/notify/DiscordNotifier.java:42<br>spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/notify/filter/AbstractContentNotifier.java:72 | ✅ | DiscordNotifier kế thừa AbstractStatusChangeNotifier qua DiscordNotifier |
| FeiShuNotifier->AbstractStatusChangeNotifier | supported | quét kế thừa | spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/notify/FeiShuNotifier.java:56<br>spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/notify/filter/AbstractContentNotifier.java:72 | ✅ | FeiShuNotifier kế thừa AbstractStatusChangeNotifier qua FeiShuNotifier |
| HipchatNotifier->AbstractStatusChangeNotifier | supported | quét kế thừa | spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/notify/HipchatNotifier.java:42<br>spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/notify/filter/AbstractContentNotifier.java:72 | ✅ | HipchatNotifier kế thừa AbstractStatusChangeNotifier qua HipchatNotifier |
| LetsChatNotifier->AbstractStatusChangeNotifier | supported | quét kế thừa | spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/notify/LetsChatNotifier.java:43<br>spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/notify/filter/AbstractContentNotifier.java:72 | ✅ | LetsChatNotifier kế thừa AbstractStatusChangeNotifier qua LetsChatNotifier |
| MattermostNotifier->AbstractStatusChangeNotifier | supported | quét kế thừa | spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/notify/MattermostNotifier.java:43<br>spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/notify/filter/AbstractContentNotifier.java:72 | ✅ | MattermostNotifier kế thừa AbstractStatusChangeNotifier qua MattermostNotifier |
| RocketChatNotifier->AbstractStatusChangeNotifier | supported | quét kế thừa | spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/notify/RocketChatNotifier.java:41<br>spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/notify/filter/AbstractContentNotifier.java:72 | ✅ | RocketChatNotifier kế thừa AbstractStatusChangeNotifier qua RocketChatNotifier |
| SlackNotifier->AbstractStatusChangeNotifier | supported | quét kế thừa | spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/notify/SlackNotifier.java:43<br>spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/notify/filter/AbstractContentNotifier.java:72 | ✅ | SlackNotifier kế thừa AbstractStatusChangeNotifier qua SlackNotifier |
| TelegramNotifier->AbstractStatusChangeNotifier | supported | quét kế thừa | spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/notify/TelegramNotifier.java:35<br>spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/notify/filter/AbstractContentNotifier.java:72 | ✅ | TelegramNotifier kế thừa AbstractStatusChangeNotifier qua TelegramNotifier |
| WebexNotifier->AbstractStatusChangeNotifier | supported | quét kế thừa | spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/notify/WebexNotifier.java:45<br>spring-boot-admin-server/src/main/java/de/codecentric/boot/admin/server/notify/filter/AbstractContentNotifier.java:72 | ✅ | WebexNotifier kế thừa AbstractStatusChangeNotifier qua WebexNotifier |

## Quan hệ bị bỏ

| Quan hệ | Kết luận | Lý do |
|---|---|---|
