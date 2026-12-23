# Kiểm mù bộ kiểm trên G-R2A và đo sơ đồ tham chiếu với code (2026-12-23)

[← Tóm tắt domain](../00-tom-tat.md) · Trạng thái: `Exploring` · Người làm: agent (Claude), theo yêu cầu người dùng (WP03 việc #2 và #3)

**Hai câu hỏi:**
1. (#2) Bộ kiểm deterministic đã được chỉnh khi nhìn dữ liệu MediaStore/TeaStore/TEAMMATES. Chạy nguyên trạng trên repo chưa từng nhìn thì có cần chỉnh không, và hỏng ở đâu?
2. (#3) Sơ đồ kiến trúc do tác giả repo tự vẽ (sơ đồ tham chiếu của R2ABench G-R2A) có khớp code không? Hiện tượng "mô hình tham chiếu lệch code" đã thấy ở ArDoCo có lặp lại không?

**Quy ước chiều quan hệ** (người dùng chốt 2026-12-23): A → B nghĩa là A phụ thuộc hoặc gọi B, quan hệ đi từ bên gọi sang bên bị gọi; với DB chỉ tính X → DB.

> **Hai bộ số:** lượt kiểm mù (cấu hình đóng băng) cho 14 khớp chiều, 9 không bằng chứng, 23 cạnh chỉ có trong code. Lượt này lộ lỗi default package của bộ kiểm; sau khi sửa (không còn là kiểm mù), lỗi gây **2 cạnh sai**, không phải 1 (cạnh thứ hai `SecureApi → Lwm2mServer` của lwm2m bị bỏ sót vì lúc kiểm tay chỉ xem 4 mẫu). Số sau khi sửa: 13 khớp chiều, 10 không bằng chứng, 22 cạnh chỉ có trong code. Phần kết luận dùng số sau khi sửa; các bảng chi tiết bên dưới giữ số của lượt kiểm mù, số sau khi sửa ở `gt_r2a/analysis_after_fix.txt`.

## Kết luận nhanh

- **Sơ đồ tham chiếu khớp code kém.** Trong 65 quan hệ tham chiếu của 6 repo, chỉ 33 (51%) nối hai thành phần có code Java. Trong 33 cạnh đó, **13 khớp chiều**, 10 chỉ có trong code **theo chiều ngược** (sơ đồ vẽ luồng dữ liệu, không vẽ phụ thuộc), và 10 không có bằng chứng tĩnh. Code có thêm 22 phụ thuộc mà sơ đồ không vẽ.
- **Bộ kiểm chạy nguyên trạng được** (không thêm marker, không chỉnh sau khi chạy). Lộ ra **1 lỗi thật**: trùng tên kiểu ở default package giữa hai module (file Maven wrapper) gây 2 cạnh sai; đã sửa. Ngoài ra lộ ra 3 giới hạn đã biết: không thấy giao tiếp giữa tiến trình, không thấy phụ thuộc khai báo trong file build, không thấy phụ thuộc gián tiếp qua thành phần không được ánh xạ.
- **Hệ quả cho dataset:** sơ đồ tham chiếu của G-R2A **không dùng trực tiếp làm GT quan hệ** được. Nó dùng được làm *đặc tả có lỗi* để nghiên cứu lệch tài liệu↔code. Chỉ khoảng 3/8 repo Java (jseats, QAPM, gpslogger) có sơ đồ ở mức thành phần bên trong code.

## Cách làm

**Chọn repo:** 8 repo G-R2A có code chủ yếu là Java (ước lượng theo evidence pack). Loại `lowes/auditor` (repo không còn, HTTP 404) và `airflow-spark` (chủ yếu Python, sơ đồ chỉ vẽ hạ tầng Docker). Còn 6 repo, clone đúng commit trong `candidate_scores.csv`.

| Mẫu | Repo | Commit | File Java (main+test) | License |
|---|---|---|---|---|
| s000001 | pau-minoves/jseats | `3e4c068` | 42 | LGPL-3.0 |
| s000003 | kryptokrauts/ae-prediction-cards | `99dae56` | 14 | không ghi |
| s000007 | lvyahui8/http-proxy | `9d52311` | 36 | không ghi |
| s000045 | qunarcorp/m_adr_qapm_open_source | `5e46e74` | 61 | không ghi |
| s000091 | ertis-research/lwm2m-blockchain | `caea581` | 55 | MIT |
| s000095 | mendhak/gpslogger | `ab89422` | 73 | NOASSERTION |

**Chốt trước khi chạy** ([prereg_sha256.txt](gt_r2a/prereg_sha256.txt), 2026-12-23T08:37Z): `build_gt.py` (đã có quy ước sink), [ref_from_puml.py](gt_r2a/ref_from_puml.py), `config.json`, ánh xạ `*_map.csv`, cạnh tham chiếu `*_ref.json`.
- **Ánh xạ node → code** chỉ dựa vào tên thư mục/tên file khớp rõ với tên node, viết trước khi chạy bộ kiểm. Node không có code Java (frontend JS, smart contract, dịch vụ ngoài, hạ tầng) không được gán. Hai node cùng một code (2 client LwM2M) được gộp bằng alias.
- **Tách cạnh từ sơ đồ:** `-->`, `..>`, `<--`, `<-->` (hai chiều thành hai cạnh), bỏ nhãn. Node con không có code mà package cha có code thì cạnh được nâng lên package cha.
- **Bộ kiểm:** `channels: []`, chỉ dùng import/use/var_use như với JabRef.

Phân tích: [analyze.py](gt_r2a/analyze.py) → [analysis.txt](gt_r2a/analysis.txt). Mỗi cạnh tham chiếu được xếp vào: có bằng chứng; chỉ có chiều ngược; không có bằng chứng; không có code (một đầu không có code Java).

## Kết quả (#3): sơ đồ tham chiếu so với code

| Mẫu | Cạnh tham chiếu | Kiểm được | Khớp chiều | Chỉ chiều ngược | Không bằng chứng | Không có code | Có trong code, sơ đồ không vẽ |
|---|---|---|---|---|---|---|---|
| s000001 jseats | 9 | 6 | 1 | 5 | 0 | 3 | 8 |
| s000003 prediction-cards | 6 | 0 | 0 | 0 | 0 | 6 | 1 (*sai, xem dưới*) |
| s000007 http-proxy | 14 | 2 | 2 (*đều do nâng cạnh*) | 0 | 0 | 12 | 0 |
| s000045 QAPM | 6 | 5 | 3 | 0 | 2 | 1 | 3 |
| s000091 lwm2m | 12 | 6 | 1 | 0 | 5 | 6 | 0 |
| s000095 gpslogger | 18 | 14 | 7 | 5 | 2 | 4 | 11 |
| **Tổng** | **65** | **33** | **14** | **10** | **9** | **32** | **23** |

**Đọc từng nhóm:**
- **Chỉ có chiều ngược (10):**
  - jseats vẽ luồng dữ liệu `Tally → Processor`, `SeatAllocationMethod → Processor`…, trong khi code là `SeatAllocatorProcessor` dùng các thành phần đó.
  - gpslogger vẽ `EventBus → View` (chiều giao sự kiện), trong khi code là các view đăng ký và dùng lớp sự kiện.
  - Không phải sơ đồ sai, mà sơ đồ dùng **quy ước luồng dữ liệu**, khác quy ước phụ thuộc nhóm đã chốt. Đây cũng là rủi ro khi đem sơ đồ người vẽ làm GT.
- **Không có bằng chứng (9), kiểm tay bằng grep:**

| Cạnh | Kết quả kiểm tay |
|---|---|
| QAPM `Application → QapmPlugin` | App chỉ khai báo `implementation project(':qapm')`; không thấy Gradle plugin QAPM được áp dụng ở commit này. Sơ đồ vẽ thứ không có trong repo tại commit này |
| QAPM `QapmSdk → QapmReport` | Có, nhưng **gián tiếp**: `QAPM` → `WorkHandlerManager` (schedule, không có trong sơ đồ) → `DefaultSender` |
| lwm2m: 5 cạnh giữa Server, Client, BootstrapServer, SecureApi | Giao tiếp **giữa tiến trình** (CoAP, HTTP); ví dụ client có `coaps://localhost:5684`. Phân tích tĩnh mức import không thấy được. Không xác nhận, cũng không bác bỏ |
| gpslogger `LocationListeners → EventBus` | Gián tiếp: listener gọi `GpsLoggingService`, service mới phát sự kiện. `GpsLoggingService`, thành phần trung tâm, **không có trong sơ đồ** |
| gpslogger `Loggers → NmeaEncoder` | `NmeaFileLogger` do `GpsLoggingService` tạo, không do `FileLoggerFactory`. Không đúng như sơ đồ vẽ |

- **Không có code (32):** phần lớn là hạ tầng hoặc dịch vụ ngoài (Kafka, Redis, IPFS, blockchain, Dropbox). Sơ đồ http-proxy vẽ cả một nền tảng (Openresty, Redis, Kafka, CGI Portal, User Center…), trong khi repo chỉ có một proxy server Netty. Sơ đồ prediction-cards có mọi cạnh đi qua smart contract hoặc frontend JS.
- **Có trong code, sơ đồ không vẽ (23):** kiểm 4 mẫu thì 3 đúng (`ProcessorConfig` dùng `Tally`; các fragment xác thực OSM/Dropbox import `GpsMainActivity`; `BaseTracer` dùng plugin), 1 sai (xem lỗi bộ kiểm bên dưới).

## Kết quả (#2): bộ kiểm trên repo chưa từng nhìn

**Không chỉnh gì sau khi chạy.** Những gì lộ ra:

| Loại | Chi tiết | Hướng xử lý (chưa làm) |
|---|---|---|
| **Lỗi** | `PredictionProcess → OracleService` (s000003) bị đánh verified vì cả hai module có file `.mvn/wrapper/MavenWrapperDownloader.java` ở **default package**; luật "cùng package thì nhận tên kiểu" khớp nhầm giữa hai module độc lập | Bỏ file công cụ build (`.mvn/`, wrapper); không áp luật cùng package khi tên kiểu thuộc nhiều component |
| Giới hạn | Không thấy giao tiếp giữa tiến trình (lwm2m) | Cần marker kênh (URL, endpoint), nhưng như vậy không còn là kiểm mù |
| Giới hạn | Không thấy phụ thuộc khai báo trong file build (Gradle) | Đọc thêm `build.gradle`/`pom.xml` |
| Giới hạn | Phụ thuộc gián tiếp qua thành phần không được ánh xạ bị đánh "không bằng chứng" | Báo riêng nhóm "gián tiếp", hoặc tính bắc cầu qua thành phần không ánh xạ |
| Nhiễu do nâng cạnh | http-proxy: 2 cạnh "khớp" chỉ là quan hệ chứa giữa package cha và con; QAPM: 1 cạnh tới package không có code | Không nâng cạnh thành cạnh cha↔con |

So với JabRef (bộ kiểm không cần chỉnh, 6/6 cạnh chỉ quét code tìm ra đều đúng), lần này bộ kiểm **cần một sửa lỗi**. Lỗi đó chỉ lộ ra trên repo nhiều module có file trùng tên ở default package, loại repo không có trong 4 dự án trước.

## Giới hạn

- Ánh xạ node → code do agent đặt theo tên, có chỗ phải phán đoán: `QapmCollect` → `tracing/` + `network/instrumentation/`; `QapmPlugin` → `plugin/` (plugin lúc chạy, trong khi sơ đồ có thể nói tới Gradle plugin). Chưa có người thứ hai duyệt.
- Kiểm mù ở đây chỉ kiểm bộ kiểm và sơ đồ tham chiếu, **chưa chạy LLM** trên các repo này (chưa có phần kiểm nội dung evidence như JabRef).
- 6 repo nhỏ (14–73 file Java), một commit mỗi repo. Sơ đồ tham chiếu có thể được vẽ cho một phiên bản khác commit đã ghim.
- Nhóm "không có code" phụ thuộc vào việc chỉ xét Java; frontend JS và smart contract không được kiểm.
