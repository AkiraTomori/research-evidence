# Đi sâu F4: quan hệ có điều kiện (bước 1–3)

Làm ngày 2026-12-24 · bước 1–2 $0 (quét deterministic), bước 3 $5.41 · Script: [quet_dieu_kien.py](quet_dieu_kien.py), output [quet_dieu_kien.json](quet_dieu_kien.json)

**Kết luận bước 1–2:** đã chốt định nghĩa, và có đủ quan hệ có điều kiện thật để đo agent: 86 quan hệ mức class ở apollo và spring-boot-admin, cộng các quan hệ mức service ở mudigal. Trước đó F4 mới có 1 quan hệ.

## Bước 1: định nghĩa (người dùng đồng ý 2026-12-24)

Quan hệ A→B là **conditional** nếu nó chỉ có khi một điều kiện cấu hình đúng, **bất kể mặc định là gì**.

Định nghĩa này né chỗ mơ hồ đã làm cơ chế F4 thất bại ở [chan-f3-f5](../chan-f3-f5/README.md): "mặc định" trong code (Eureka bật) khác "mặc định" theo script build (database discovery). Theo định nghĩa mới, cả hai đều là conditional.

Điều kiện cấu hình: `@Profile`, `@ConditionalOnProperty`, `@ConditionalOnExpression`. Các annotation `@ConditionalOnClass`/`OnBean` phụ thuộc classpath hoặc bean, chỉ đếm riêng, không thuộc định nghĩa.

## Bước 2: quét 20 repo Spring

| Repo | Class bị khóa | Bean bị khóa (mức method) | Ứng viên quan hệ mức class (Spoon) |
|---|---|---|---|
| apollo | 15 | 8 | 61 |
| spring-boot-admin | 4 | 26 | 25 |
| mudigal-technologies | 9 | 0 | (không có Spoon; mức service) |
| spring-petclinic | 1 | 0 | (không có Spoon) |
| mall và 15 app còn lại | 0 | 0 | 0 |

Ví dụ đã đọc lại trong code:
- apollo: `DatabaseDiscoveryService` `@Profile("database-discovery")`; `KubernetesDiscoveryService` `@Profile({"kubernetes", ...})`; `ApolloEurekaClientConfig` `@ConditionalOnProperty("eureka.client.enabled")`; 3 class audit chỉ bật khi `apollo.audit.log.enabled=true`. Đây là cùng họ với ca F4 ban đầu (`AdminService->ConfigService` qua Eureka).
- spring-boot-admin: `SecuritySecureConfig` `@Profile("secure")` và `SecurityPermitAllConfig` `@Profile("insecure")`, hai cấu hình loại trừ nhau.
- mudigal: các class RabbitMQ chỉ chạy khi profile khác `default` (`@Profile("!default")`), còn Mongo và Swagger chỉ chạy ở `default`. Quan hệ service → RabbitMQ là quan hệ có điều kiện ở mức service.

Ứng viên quan hệ: class A bị khóa mức class, B nằm trong `depends_on_internal` của A theo Spoon, thì A→B là conditional.

## Giới hạn của bộ quét

- Chỉ đọc annotation trong Java. Điều kiện nằm trong YAML, XML hoặc script build không được bắt: mall Logstash nằm trong `logback-spring.xml`; profile mặc định của apollo nằm trong `scripts/build.sh`.
- Bean bị khóa mức method (34 chỗ) chưa được chuyển thành quan hệ.
- Phần lớn ứng viên là class cấu hình (auto-configuration). Trên sơ đồ kiến trúc, chúng thường được gộp vào thành phần lớn hơn.

## Bước 3: đo V0 ($5.41, 10 lần chạy)

Đóng băng trước khi chạy: [PREREG.md](PREREG.md), [prereg_sha256.txt](prereg_sha256.txt). Chấm: [score.py](score.py).

**Kết quả theo luật đã chốt: AGENT LÀM TỐT.** V0 ghi "conditional" cho 303/350 = **86.6%** quan hệ có điều kiện không mặc định (ngưỡng ≥ 80%). F4 rút về điều kiện nằm ngoài annotation Java.

| Nhóm | Kết luận của V0, gộp 10 lần |
|---|---|
| C_off: có điều kiện, không mặc định (350) | conditional 303, supported 37, not_supported 10 |
| C_on: có điều kiện, mặc định bật (80) | supported 68, conditional 12. Theo prompt gốc, supported là đúng |
| T: không điều kiện (430) | supported 402, **conditional 16 (3.7%)**, not_supported 12 |
| F: giả (210) | not_supported 209, supported 1 |

- ✅ Với điều kiện viết bằng annotation (`@Profile`, `@ConditionalOnProperty`), agent nhận ra tốt: `ApolloServiceDiscoveryAutoConfiguration` 40/40, `McpAutoConfiguration` 90/90, `DatabaseDiscoveryService` 15/15. Agent ít lạm dụng "conditional" trên quan hệ không điều kiện (3.7%, ngưỡng 10%).
- 📝 **Không ổn định ở một phần quan hệ:** apollo có 20/50 quan hệ C_off đổi kết luận giữa các lần chạy. Ví dụ `ApolloAuditOperatorPortalSupplier->UserInfoHolder`: r1 "conditional (the bean needs audit enabled)", r2 "supported (the supplier imports UserInfoHolder)". spring-boot-admin chỉ 2/20.
- 📝 `HomePageController` bị ghi supported 5/5. Class này bật ở mọi profile tìm service, kể cả `database-discovery` là profile của bản build chính thức. Theo prompt ("không mặc định") thì supported có lý; theo định nghĩa sản phẩm thì vẫn là có điều kiện.

## Đọc kết quả thế nào

- F4 ban đầu (`AdminService->ConfigService`) hỏng vì điều kiện nằm trong **script build** (`scripts/build.sh`), không nằm trong annotation. Bước 3 cho thấy khi điều kiện nằm ngay trong annotation Java, agent làm tốt. Vậy F4 thu hẹp lại đúng chỗ: **điều kiện nằm ngoài Java** (script build, YAML, XML).
- Với sản phẩm: điều kiện bằng annotation có hai lớp. Bộ quét tìm được deterministic ($0), và agent cũng nhận ra 86.6%. Dùng bộ quét làm lớp chính thì kết quả không phụ thuộc lần chạy; phần không ổn định của agent (20/50 quan hệ ở apollo) có thể được chặn theo cách này, nhưng chưa đo.

## Bước tiếp (tùy chọn)

- Điều kiện ngoài Java: mở rộng bộ quét sang `application*.yml` (`spring.profiles.active`), `logback*.xml`, script build; gom quan hệ như apollo Eureka và mall Logstash, đo V0.
