# WP03: Data card các dự án và kích thước so với context (2026-12-23)

[← Tóm tắt domain](../00-tom-tat.md) · Trạng thái: `Exploring` · Người làm: agent (Claude), theo yêu cầu người dùng (WP03 việc #5 và #7)

Mỗi dự án nhóm đã chạy hoặc đã dựng GT có một dòng dưới đây. Số đo lấy từ [measure_projects.py](../pilot/scripts/measure_projects.py) → [project_sizes.json](project_sizes.json). Quy ước chiều quan hệ (người dùng chốt 2026-12-23): A → B = A gọi hoặc phụ thuộc B; DB chỉ X → DB.

## 1. Kích thước so với context (#5)

**Cách đo:**
- `flat` = chuỗi làm phẳng kiểu B1 ([flatten.py](../pilot/scripts/flatten.py): có số dòng, bỏ test/build), đếm bằng tokenizer `cl100k_base`.
- **Quy đổi sang token Claude ≈ ×1.7.** Hệ số lấy từ 2 lượt CIAO có cả hai số: MediaStore 38.3K cl100k → 70.4K token Claude; TeaStore 270.4K → 467.5K. Sau khi trừ phần prompt hệ thống (vài nghìn token), cả hai ra khoảng 1.7. Đây là ước lượng; số đếm thật có thể lệch vài phần trăm.
- **Ngưỡng context:** lượt CIAO TeaStore gửi 467K token Claude trong một request và chạy thành công, nên cấu hình `claude -p --model sonnet` hiện dùng có context ít nhất 467K. Mốc 1M là giới hạn theo tài liệu model, **chưa kiểm trực tiếp**. Mốc 200K là context của nhiều model khác.

| Dự án | File Java main | LOC Java main | Token Java main (cl100k) | `flat` (cl100k) | **Ước lượng token Claude** | Vượt 200K | Vượt 1M |
|---|---|---|---|---|---|---|---|
| jseats | 36 | 2,014 | 11.9K | 19.5K | 33K | | |
| http-proxy | 32 | 1,628 | 11.2K | 24.3K | 41K | | |
| prediction-cards | 9 | 1,094 | 9.0K | 25.1K | 43K | | |
| QAPM | 61 | 6,038 | 38.0K | 54.8K | 93K | | |
| MediaStore | 97 | 6,804 | 52.4K | 98.3K | 167K | | |
| lwm2m | 42 | 3,887 | 52.5K | 99.2K | 169K | | |
| shopping-cart | 37 | 3,595 | 20.3K | 149.2K | 254K | ✅ | |
| TeaStore | 160 | 18,923 | 135.2K | 275.6K | 469K | ✅ | |
| gpslogger | 69 | 11,847 | 82.4K | 345.8K | 588K | ✅ | |
| **TEAMMATES** | 588 | 69,609 | 522.8K | 696.0K | **1.18M** | ✅ | ✅ |
| **BigBlueButton** | 359 | 30,324 | 224.0K | 794.8K | **1.35M** | ✅ | ✅ |
| **JabRef** | 1,458 | 157,812 | 1.25M | 1.63M | **2.77M** | ✅ | ✅ |
| Mindustry\* | 809 | 172,284 | 1.33M | 1.74M | ≥ 2.96M | ✅ | ✅ |
| debezium\* | 1,693 | 225,037 | 1.77M | 2.33M | ≥ 3.97M | ✅ | ✅ |

\* Mindustry và debezium chỉ checkout file `.java` (partial clone), nên `flat` là cận dưới.

**Kết luận #5:**
- **TEAMMATES, JabRef và BigBlueButton** (đều có GT kiểm chứng) **vượt 1M token** theo ước lượng. Riêng phần Java main của JabRef đã khoảng 2.1M token Claude.
- Vậy tiêu chí "≥ 1 dự án vượt context, có GT" **đã đạt** với 3 dự án, theo ước lượng. Hai repo lớn dùng làm dev (apollo khoảng 448K, mall khoảng 542K token Java) ở mục 2c. Trên hai dự án này chỉ chạy được kiểu agent (B2); B1 và CIAO (đưa cả repo vào một request) không chạy được nguyên trạng.
- Với model context 200K, cả TeaStore và gpslogger cũng đã vượt.

## 2. Data card (#7)

Ký hiệu cột "Dùng cho": **E** = đánh giá sinh quan hệ (có GT kiểm chứng); **S** = có đặc tả NL để kiểm phần "đặc tả ↔ code"; **D** = nghiên cứu lệch tài liệu↔code; **—** = chưa dùng được.

### 2a. ArDoCo benchmark (nguồn: [ardoco/benchmark](https://github.com/ardoco/benchmark) commit `e60ddb2`, MIT; truy cập 2026-12-23)

| Dự án | Code (commit, license) | Đặc tả NL | Tham chiếu | GT quan hệ của nhóm | Kiểm mù? | Dùng cho | Ghi chú |
|---|---|---|---|---|---|---|---|
| MediaStore | `94c398f`; license: không thấy (GitHub không ghi) | SAD 2016 | PCM 2016 (lệch code) | 11 verified, 2 loại theo quy ước DB, 2 chỉ exception, 2 không bằng chứng, 1 không có code | Không (bộ kiểm chỉnh khi nhìn dữ liệu) | E, S, D | Wiring qua `ejbconfig.xml`; dùng để phát hiện lỗi do mất cấu hình (ArchView, Code of Theseus) |
| TeaStore | `bdc4902`; Apache-2.0 (file LICENSE) | SAD 2020 | PCM 2020/2022 | 21 verified, 3 không bằng chứng | Không | E, S, D | Giao tiếp REST qua client library; marker kênh thêm sau khi nhìn evidence LLM |
| TEAMMATES | `b24519a`; GPL-2.0 (GitHub) | SAD 2021 | PCM 2021/2023 | 20 verified, 2 chỉ exception, 1 không bằng chứng | Không | E, S, D | **Vượt 1M token.** SAD 2021, code 2023: lệch thời gian |
| JabRef | `6269698`; MIT (GitHub); sparse clone | SAD 2021 | PCM 2021/2023 | 25 verified, 3 không bằng chứng; 9 quy tắc cấm rút từ SAD | **Có** (chốt SHA-256 trước khi chạy) | E, S, D | **Vượt 1M token.** Code vi phạm 6/9 quy tắc SAD; test ArchUnit tương ứng đang tắt |
| BigBlueButton | `8fa2507`; LGPL-3.0 (GitHub) | SAD 2021 | PCM 2021/2023 | **12 verified** (v2: gold standard + `ownership_extra` do agent thêm; thêm 2 cạnh HTML5 từ kiểm JS, [02](02-js-bbb-va-lam-sach-microsecend.md)); 2 không có code | Không | E, S, D | Vượt 1M token; Java/Scala/Groovy/JS; giao tiếp qua Redis pub/sub. Gold standard ArDoCo thiếu code Scala và `api/`, `api2/`. Xem [01](01-sua-bo-kiem-va-bbb.md) |

### 2c. Repo lớn dùng làm dev (thêm 2026-12-23)

| Repo | Commit, license | Đặc tả NL | Tham chiếu | GT quan hệ của nhóm | Kiểm mù? | Dùng cho | Ghi chú |
|---|---|---|---|---|---|---|---|
| apolloconfig/apollo | `3e4d152`, Apache-2.0 | README, AGENTS.md | Sơ đồ chủ repo (2018) | 6 quan hệ mức service/DB, kiểm với code bằng grep; 1 chỉ đúng ở chế độ Eureka | Không | E, D | Sơ đồ cũ so với bản build mặc định (database discovery từ 03/2026). [README](../pilot/runs-dev-large/apollo/README.md) |
| macrozheng/mall | `dcaa93b`, Apache-2.0 | README | Sơ đồ chủ repo (mức hạ tầng) | 12 quan hệ service → kho; 3 tới Logstash có điều kiện | Không | E, D | 414K token là code MyBatis tự sinh. [README](../pilot/runs-dev-large/mall/README.md) |

### 2b. R2ABench G-R2A (nguồn: gói R2ABench người dùng tải tay, SHA-256 `b4b8ccc6…0575a6`; code clone theo `source_ref`)

| Mẫu / Repo | Commit, license | Đặc tả NL | Tham chiếu | GT quan hệ của nhóm | Kiểm mù? | Dùng cho | Ghi chú |
|---|---|---|---|---|---|---|---|
| s000001 jseats | `3e4c068`, LGPL-3.0 | SRS (LLM sinh, người duyệt) | Sơ đồ luồng dữ liệu | 14 verified (ánh xạ 7 node) | Có | E (nhỏ), S, D | Sơ đồ vẽ luồng dữ liệu: 5/6 cạnh kiểm được chỉ khớp theo chiều ngược |
| s000003 prediction-cards | `99dae56`, không ghi | SRS | Sơ đồ hệ thống | 0 verified (1 cạnh sai do lỗi default package, đã sửa) | Có | — | Mọi cạnh tham chiếu đi qua smart contract hoặc frontend JS |
| s000007 http-proxy | `9d52311`, không ghi | SRS | Sơ đồ nền tảng | 2 (đều do nâng cạnh) | Có | D | Sơ đồ vẽ cả nền tảng không có trong repo |
| s000045 QAPM | `5e46e74`, MIT (file LICENSE) | SRS | Sơ đồ module SDK | 8 verified | Có | E (nhỏ), S, D | Ánh xạ có 2 chỗ phán đoán (Collect, Plugin) |
| s000091 lwm2m | `caea581`, MIT | SRS | Sơ đồ nhiều tiến trình | 0 verified (1 cạnh sai do lỗi default package, đã sửa) | Có | D | Giao tiếp CoAP/HTTP giữa tiến trình, phân tích tĩnh không thấy |
| s000095 gpslogger | `ab89422`, GPL-2.0 (file LICENSE.md; GitHub: NOASSERTION) | SRS | Sơ đồ thành phần app | 27 verified (ánh xạ 13 node) | Có | E, S, D | Sơ đồ thiếu `GpsLoggingService` (thành phần trung tâm) |
| s000060 auditor | — | SRS | — | — | — | — | Repo không còn (404) |
| s000033 airflow-spark | — | SRS | Sơ đồ hạ tầng | — | — | — | Chủ yếu Python, sơ đồ chỉ vẽ Docker |

### 2c. Khác (đã chạy nhưng không có đặc tả NL)

| Dự án | Commit, license | Dùng ở đâu | Dùng cho | Ghi chú |
|---|---|---|---|---|
| shopping-cart | `30fcead`, Apache-2.0 (file LICENSE) | Code2UML (generation + audit) | — | Không có đặc tả; GT là audit của Code2UML (yếu) |
| Mindustry | `837aa17`, GPL-3.0 | Audit Code2UML | — | Chỉ checkout `.java` |
| debezium | `1d381a8`, Apache-2.0 | Audit Code2UML | — | Chỉ checkout `.java` |
| microSecEnD (17 app) | xem [wp02](../wp02/00-bao-cao-wp02.md) | Code2DFD | — | Không có đặc tả NL. Đã làm sạch và định chiều lại theo quy ước bằng luật (162/385 cặp đảo chiều), tập phụ ([02](02-js-bbb-va-lam-sach-microsecend.md)). Bộ kiểm Spring xác nhận bằng code 196/326 cạnh ở 14 app test; 9 cạnh petclinic ngược chiều với code ([spring-verifier](../spring-verifier/README.md)) |

## 3. Tổng hợp so với tiêu chí hoàn thành WP03 (đề xuất trước đó)

| Tiêu chí | Hiện trạng |
|---|---|
| ≥ 5–6 dự án có đủ code + đặc tả + GT quan hệ kiểm chứng | **5 dự án ArDoCo** (MediaStore, TeaStore, TEAMMATES, JabRef, BigBlueButton; mọi cạnh PCM có code của BBB đã kiểm được). Có thể thêm jseats, QAPM, gpslogger (G-R2A) nhưng GT dựa trên ánh xạ do agent đặt và đặc tả do LLM sinh |
| ≥ 2 dự án kiểm mù | JabRef + 6 repo G-R2A (lần kiểm mù G-R2A lộ 1 lỗi bộ kiểm gây 2 cạnh sai; đã sửa, [01](01-sua-bo-kiem-va-bbb.md)) |
| ≥ 1 dự án vượt context, có GT | **TEAMMATES, JabRef, BigBlueButton** (ước lượng) |
| Mỗi dự án có data card | ✅ (file này) |
| Người thứ hai kiểm một mẫu GT | ❌ Chưa. Người dùng cho WP03 **Conditional** (2026-12-23): coi như xong với điều kiện còn nợ việc này |
| Chia tập dev/test | ✅ Người dùng chốt: dev MediaStore, TeaStore; test TEAMMATES, JabRef, BBB; phụ G-R2A, microSecEnD ([02 §3](02-js-bbb-va-lam-sach-microsecend.md#3-tập-dữ-liệu-chính-thức-người-dùng-chốt)) |

## Giới hạn

- Hệ số ×1.7 rút từ 2 điểm (cùng loại nội dung: repo Java làm phẳng); với nội dung khác (JS, XML) hệ số có thể khác.
- Với app có repo config riêng (Spring Cloud Config), kết quả phụ thuộc cả commit của repo phụ; commit đã dùng nằm ở `artifacts/config_repos/manifest.json` (SHA-256 trong [spring-verifier/prereg_sha256.txt](../spring-verifier/prereg_sha256.txt)). Riêng petclinic dùng 127272c, khác 5b18d48 của paper; repo config của jferrater không còn trên GitHub ([03](03-code2dfd-fn-va-tai-lap.md)).
- Mục 1 và bảng BBB ở trên ghi trạng thái trước khi kiểm JS; số mới nằm ở [02](02-js-bbb-va-lam-sach-microsecend.md).
- License "không ghi" nghĩa là GitHub API không trả về license và thư mục gốc không có file LICENSE; khi công bố dữ liệu cần kiểm lại.
- Số GT của G-R2A phụ thuộc ánh xạ node → code do agent đặt; chưa có người thứ hai duyệt.
