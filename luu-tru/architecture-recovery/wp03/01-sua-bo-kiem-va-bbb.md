# WP03: Sửa bộ kiểm sau kiểm mù và dựng GT cho BigBlueButton (2026-12-23)

[← Tóm tắt domain](../00-tom-tat.md) · [Data card](00-data-cards.md) · Trạng thái: `Exploring` · Người làm: agent (Claude), theo yêu cầu người dùng

## Tóm tắt

| Việc | Kết quả |
|---|---|
| Sửa lỗi default package, chạy lại 10 dự án | Lỗi gây **2 cạnh sai**, không phải 1 như đã ghi ở [pilot/07](../pilot/07-g-r2a-kiem-mu.md). Cạnh thứ hai (`SecureApi → Lwm2mServer`, lwm2m) bị bỏ sót khi kiểm tay vì chỉ kiểm 4 mẫu. 4 dự án ArDoCo và 4 repo G-R2A khác không đổi |
| Output deterministic | Phát hiện thứ tự ví dụ evidence thay đổi giữa các lần chạy (duyệt `set`); đã sắp xếp lại. Trạng thái các cạnh vốn không bị ảnh hưởng |
| Mở rộng sang Scala/Groovy | Có cấu hình `languages` (mặc định chỉ Java). 4 dự án ArDoCo cho kết quả giống từng byte sau khi vá |
| GT BigBlueButton | **10 quan hệ verified** sau khi bổ sung ánh xạ. Gold standard ArDoCo cho BBB **không đủ**: bỏ sót code Scala dùng Redis và thư mục `api/`, `api2/` của bbb-common-web. Mới có hai lượt B2 cũ được chấm: P 0.86 / R 0.60 và P 0.88 / R 0.70 |

## 1. Sửa lỗi default package

**Nguyên nhân** (lộ ra khi kiểm mù G-R2A): hai module độc lập cùng có `.mvn/wrapper/MavenWrapperDownloader.java` ở default package. Bộ kiểm lưu một FQN cho mỗi tên kiểu, nên bản khai báo sau ghi đè bản trước, và luật "cùng package thì nhận tên kiểu" khớp nhầm giữa hai module.

**Sửa trong [build_gt.py](../pilot/gt/build_gt.py)** (sau kiểm mù, nên lần chạy lại này **không còn là kiểm mù**):
1. Bỏ file công cụ build (`.mvn/`, `gradle/wrapper/`).
2. FQN khai báo ở nhiều component được coi là mơ hồ và không gán cho component nào.
3. Sắp xếp hit trong cùng dòng để output deterministic.

**Chạy lại 10 dự án** (so với lần chạy trước khi sửa):

| Dự án | Verified trước → sau | Thay đổi |
|---|---|---|
| MediaStore, TeaStore, TEAMMATES, JabRef | 11, 21, 20, 25 → không đổi | Không |
| jseats, http-proxy, QAPM, gpslogger | không đổi | Không |
| prediction-cards (s000003) | 1 → 0 | `PredictionProcess → OracleService` biến mất (bằng chứng cũ: `process-predicition-service/.mvn/wrapper/MavenWrapperDownloader.java:21`) |
| lwm2m (s000091) | 1 → 0 | `SecureApi → Lwm2mServer`: verified → không bằng chứng (bằng chứng cũ: `mainApp/MainAppBackEnd/.mvn/wrapper/MavenWrapperDownloader.java:21`) |

Kết quả #3 của pilot/07 sau khi sửa ([analysis_after_fix.txt](../pilot/gt_r2a/analysis_after_fix.txt)): trong 33 cạnh tham chiếu kiểm được, **13 khớp chiều** (trước 14), 10 chỉ chiều ngược, 10 không bằng chứng (trước 9). Code có 22 phụ thuộc sơ đồ không vẽ (trước 23).

**Bài học:** kiểm tay chỉ 4/23 cạnh "chỉ có trong code" đã bỏ sót 1 cạnh sai nằm trong các cạnh tham chiếu "khớp". Muốn tin con số "khớp" thì phải kiểm **toàn bộ** cạnh verified của repo mới, hoặc có người thứ hai kiểm.

## 2. Mở rộng bộ kiểm sang Scala/Groovy

- Thêm `languages` vào config (mặc định `["java"]`).
- Scala: `package` không cần dấu chấm phẩy; khai báo `class/object/trait` (kể cả `case`, `sealed`); import dạng `a.b.C`, `a.b.{C, D => E}`, `a.b._`.
- Groovy: cú pháp như Java, dấu chấm phẩy tùy chọn.
- Java giữ nguyên regex cũ. Hồi quy: 4 dự án ArDoCo và 6 repo G-R2A cho kết quả giống từng byte.
- Chưa hỗ trợ: biến khai báo kiểu Scala (`val x: T`), giao tiếp qua chuỗi tên kênh Redis. JS (Meteor) được thêm sau, ở [02](02-js-bbb-va-lam-sach-microsecend.md).

## 3. GT BigBlueButton

**Không phải kiểm mù:** mình đã xem marker của BBB ở [pilot/02](../pilot/02-ardoco.md). Có 2 phiên bản, đều lưu lại để so:

| | v1: chỉ gold standard ArDoCo | v2: thêm ánh xạ bổ sung (bản dùng) |
|---|---|---|
| Ánh xạ | Gold standard `sam_2021-code_2023` + 1 marker: import `org.bigbluebutton.common2.redis.*` → Redis PubSub | Bỏ marker; thêm `ownership_extra`: `RedisStorageProvider.scala` → Redis DB; các file Scala còn lại trong `common2/redis/` → Redis PubSub; `bbb-common-web/.../api/` và `.../api2/` → BBB web |
| Verified | 5 | **10** |
| Hit vào file không thuộc component nào | 84 | 23 |
| Evidence B2-r1 đúng nội dung | 0/17 | 8/17 |
| Evidence B2-r2 đúng nội dung | 4/15 | 11/15 |
| File | `gt_edges_v1_goldstandard_only.json`, `report_v1_goldstandard_only.txt` | `gt_edges.json`, `report.txt` |

**Vì sao cần v2 (kiểm tay v1):**
- `Apps → Redis DB` có thật: `RedisRecorderActor.scala` kế thừa `RedisStorageProvider` (Scala, `common2.redis`). Gold standard chỉ gán 3 file Java cho Redis DB; marker của v1 lại gán nhầm class này cho PubSub.
- `BBB web → Redis DB / PubSub` có thật: `bbb-common-web/.../api/MeetingService.java` import `RedisStorageService`; `api2/BbbWebApiGWApp.scala` import `MessageSender`. Gold standard chỉ gán `.../web/` của bbb-common-web cho BBB web.

**Kết quả v2** ([report.txt](../pilot/gt/out/bigbluebutton/report.txt)):

| Cạnh | Trạng thái | Trong PCM? | Ghi chú |
|---|---|---|---|
| Apps → Redis DB | verified | ✅ | |
| Apps → Redis PubSub | verified | ✅ | |
| BBB web → Presentation Conversion | verified | ❌ | Chỉ quét code tìm ra |
| BBB web → Recording Service | verified | ❌ | Chỉ quét code tìm ra |
| BBB web → Redis DB | verified | ❌ | B2 cả hai lượt đều đề xuất |
| BBB web → Redis PubSub | verified | ✅ | |
| FSESL → FreeSWITCH | verified | ✅ | |
| FSESL → Redis PubSub | verified | ✅ | |
| Presentation Conversion → BBB web | verified | ✅ | |
| Recording Service → BBB web | verified | ❌ | Chỉ quét code tìm ra |
| HTML5 Client → HTML5 Server | verified (sau khi quét JS, [02](02-js-bbb-va-lam-sach-microsecend.md)) | ✅ | Gold standard gán Client và Server **cùng thư mục** |
| HTML5 Server → Redis PubSub | verified (sau khi quét JS) | ✅ | |
| WebRTC-SFU → Redis PubSub | không có code | ✅ | Repo chỉ có `bbb-webrtc-sfu.placeholder.sh` và script đóng gói |
| kurento → WebRTC-SFU | không có code | ✅ | |
| Presentation Conversion → Redis PubSub | không bằng chứng trực tiếp | ✅ | Gián tiếp: Presentation gọi `IBbbWebApiGWApp` (BBB web), BBB web mới publish |
| Recording Service → Redis DB | không bằng chứng | ✅ | Không thấy Redis; recording dùng Hibernate/SQL. Có thể PCM sai |

(WebRTC-SFU không có code trong repo nên bộ kiểm báo `no_evidence`; bảng trên ghi đúng bản chất.)

**Chấm các nguồn so với 10 cạnh verified trước khi quét JS** (sau khi quét JS còn 12 cạnh verified, và cả hai lượt B2 có P = 1.00, [02](02-js-bbb-va-lam-sach-microsecend.md)):

| Nguồn | P | R | Ghi chú |
|---|---|---|---|
| PCM | 0.50 | 0.60 | 6 "FP" gồm 2 cạnh HTML5 (chưa kiểm được), 2 cạnh không có code, 1 gián tiếp, 1 có thể sai |
| B2-r1 (drift, pilot 03) | 0.86 | 0.60 | FP duy nhất: `HTML5 Server → Redis PubSub` (thực ra chưa kiểm được) |
| B2-r2 | 0.88 | 0.70 | Như trên |

"Chưa kiểm được" ở bảng này là hai cạnh HTML5, nay đã verified.

## Giới hạn

- `ownership_extra` của BBB do agent thêm **sau khi** xem kết quả v1; ghi rõ trong `config.json`, chưa có người duyệt.
- JS (HTML5, khoảng 1,100 file) được quét ở [02](02-js-bbb-va-lam-sach-microsecend.md): cả 2 cạnh HTML5 verified; B2 P = 1.00.
- Giao tiếp qua Redis được kiểm qua việc import thư viện pub/sub, không kiểm tên kênh. "A dùng thư viện PubSub" chưa chứng minh A gửi tới đúng thành phần nhận.
- Trong `pilot/gt_r2a/`: `analysis.txt` giữ số của lượt kiểm mù; `analysis_after_fix.txt` và `summary.json` là số sau khi sửa.
- Các lượt B2 trên BBB là lượt cũ của thí nghiệm phát hiện lệch (n = 2), không chạy mới.
