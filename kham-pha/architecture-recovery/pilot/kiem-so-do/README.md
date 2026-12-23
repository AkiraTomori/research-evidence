# Kiểm sơ đồ chủ repo bằng 3 cách: V0 (nhờ agent), V1 (chỉ import), V2 (bộ kiểm Spring của nhóm)

[← Tóm tắt nhanh](../../../../TOM-TAT-NHANH.md) · Chạy ngày 2026-12-23 · Trạng thái: thăm dò, n = 1, 28 quan hệ

## Câu hỏi

Người dùng muốn kiểm một sơ đồ kiến trúc có sẵn với code thì hiện có những cách nào, và bộ kiểm của nhóm (V2) có tốt hơn không?

| | Đại diện cho | Cách chạy |
|---|---|---|
| V0 | Nhờ coding agent kiểm | Claude Code headless (sonnet), chỉ Read/Grep/Glob, cùng cờ với B2 ([run_v0.sh](run_v0.sh), [prompt_v0.txt](prompt_v0.txt)) |
| V1 | Arrowproof, archproof: chỉ đọc import | [v1_import.py](v1_import.py). Arrowproof không chạy được trên Java nên viết lại theo README của nó; kho (DB, cache, broker) gắn với tên gói thư viện |
| V2 | Bộ kiểm của nhóm | [spring_verifier.py](../../spring-verifier/scripts/spring_verifier.py) và rules.json **nguyên trạng**, luật đóng băng từ microSecEnD; [v2_spring.py](v2_spring.py) chỉ trỏ đường dẫn và đặt tên node |

## Dữ liệu

- Sơ đồ đưa vào ([diagrams.json](diagrams.json)): sơ đồ chủ repo apollo (`3e4d152`, 7 quan hệ) và mall (`dcaa93b`, 21 quan hệ; sơ đồ gốc vẽ cả khối backend nối tới từng kho, ở đây tách thành từng service nối tới từng kho).
- Nhãn đáp án ([labels.json](labels.json)) lấy từ `gt_owner.json` đã dựng bằng grep trước thí nghiệm, không cho bộ kiểm thấy. 28 quan hệ: 14 đúng (T), 9 không có trong code (F), 4 chỉ đúng khi bật chế độ không mặc định (C: Eureka ở apollo, Logstash ở mall), 1 không có code trong repo (N: Client của apollo).
- Đóng băng: [prereg_sha256.txt](prereg_sha256.txt) ghi SHA-256 của sơ đồ, nhãn, 3 bộ kiểm và prompt trước lần chạy đầu tiên. `score.py` viết sau khi có kết quả V1, V2 (chỉ sửa lỗi đọc file, không đổi cách quy đổi).

## Kết quả ([score.py](score.py))

| | Đúng | T (14) | F (9) | C (4) | N (1) | Chi phí, thời gian |
|---|---|---|---|---|---|---|
| **V0 nhờ agent** | **27/28** | 14 | 9 | 3 | 1 | $0.32 quy đổi, 66 giây (2 lượt) |
| V1 chỉ import | 14/28 | 4 | 9 | 0 | 1 | 0, dưới 1 giây |
| V2 bộ kiểm Spring | 15/28 | 9 | 6 | 0 | 0 | 0, dưới 1 giây |

Từng quan hệ: chạy `python3 -I score.py .`; output thô ở `runs/`.

**V0** chỉ sai 1 quan hệ: apollo AdminService→ConfigService (đăng ký Eureka). V0 kết luận "supported" bằng `application.yml:51`, không thấy bản build mặc định (`scripts/build.sh`, từ 2026-03-21) đã tắt Eureka. Đây đúng là chỗ sơ đồ chủ repo lỗi thời. V0 nhận ra 3 quan hệ Logstash chỉ bật khi `logstash.enableInnerLog=true` (dẫn `logback-spring.xml:17`), và bắt được mall-search loại trừ Redis trong pom. 62/64 trích dẫn là file:dòng có thật; 2 trích dẫn chỉ có tên file. V0 tự ghi khi chưa mở file xác nhận tên schema DB.

**V1** đúng mọi quan hệ F, nhưng bỏ qua 10/14 quan hệ đúng: gọi REST giữa service (apollo), DB qua JPA/MyBatis của module dùng chung, Redis qua mall-security. Đây là giới hạn mà README của Arrowproof tự nêu.

**V2** (kiểm mù trên repo mới, luật không chỉnh):
- Thấy được DB, Redis, Mongo, RabbitMQ, Elasticsearch qua `application-dev.yml` ở mall, và Portal→ConfigService qua `apollo-env.properties` ở apollo.
- Lỗi thật: **MallSearch→Redis "verified" sai** vì đọc nhầm `<exclusion>` trong `mall-search/pom.xml:27` là dependency.
- Không có luật cho object storage (OSS/MinIO), nên 3 quan hệ không kiểm được.
- Không thấy DB của apollo (URL nằm trong `scripts/build.sh`, không nằm trong file cấu hình Spring), không thấy REST Portal→AdminService (địa chỉ lấy động qua `/services/admin`).
- Không có khái niệm "có điều kiện": cả 4 quan hệ C đều thành "verified" (Logstash có host trong yml; Eureka có `defaultZone`). Client thiếu code bị ghi `no_evidence`, không phân biệt với "không có quan hệ".

## Đọc kết quả thế nào

- Trên 2 sơ đồ này, **nhờ agent kiểm tốt hơn hẳn cả hai bộ kiểm deterministic**, rẻ (khoảng $0.16 mỗi sơ đồ) và nhanh (khoảng 30 giây). Giả thuyết "V2 tốt hơn V0" **không đứng được** ở mức service với sơ đồ nhỏ.
- Chỗ V0 còn sai trùng với chỗ khó nhất: biết bản build mặc định là gì (apollo đổi sang database-discovery). V2 cũng sai chỗ này.
- V1 và V2 có ưu điểm khác V0: chạy lại ra y hệt, không tốn tiền. Nhưng ở đây độ đúng thấp hơn nhiều, nên ưu điểm đó chưa đủ.

## Giới hạn

- n = 1 cho V0; chưa đo V0 chạy lại có ra cùng kết luận không.
- 28 quan hệ ở mức service/kho, 2 repo Java/Spring. Sơ đồ nhỏ (7 và 21 quan hệ); chưa thử sơ đồ cấp class hàng trăm quan hệ, nơi agent có thể không đọc hết.
- Nhãn do agent (Claude) dựng bằng grep, chưa có người thứ hai duyệt. Cách tách sơ đồ mall thành từng service là một cách đọc sơ đồ gốc.
- V1 là bản viết lại theo README của Arrowproof, không phải Arrowproof.
- Chưa thử V0 trên sơ đồ có quan hệ bịa ra (tên thành phần không có trong code).
