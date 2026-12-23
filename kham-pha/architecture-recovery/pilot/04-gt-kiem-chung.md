# Dựng GT mũi tên có kiểm chứng (verified-merge)

[← Tóm tắt domain](../00-tom-tat.md) · Trước đó: [03-phat-hien-lech](03-phat-hien-lech.md) · Ngày: 2026-12-23 · Trạng thái: `Exploring`, do agent dựng, **chưa có người duyệt**

> **Cập nhật 2026-12-23 (quy ước chiều mũi tên do người dùng chốt):** A → B nghĩa là A gọi hoặc phụ thuộc B; với DB chỉ tính X → DB. MediaStore bỏ `DB→MediaAccess` và `DB→UserDBAdapter` (gắn nhãn `excluded_convention_sink`), nên số mũi tên verified là **11** thay vì 13. Các số liệu MediaStore bên dưới viết trước khi chốt quy ước; số mới nằm trong `gt/out/mediastore/report.txt`. TeaStore, TEAMMATES, JabRef không đổi. Kiểm mù trên dự án mới: [07](07-g-r2a-kiem-mu.md).

## Vì sao làm

[03-phat-hien-lech](03-phat-hien-lech.md) cho thấy trên các dự án này, chỗ yếu nằm ở đáp án dùng để chấm, không phải ở LLM:
- PCM lệch code.
- Đáp án do người dựng thì thiếu (8 "đề xuất ngoài đáp án" ở TeaStore hóa ra đúng).
- Kiểm tra evidence chỉ theo file/dòng không bắt được trường hợp trích đúng chỗ nhưng sai chủ thể.

Thí nghiệm này thử hai việc:
1. Dựng GT mũi tên **tất định**, không để LLM phán.
2. Kiểm **nội dung** evidence.

## Cách dựng

Script: [gt/build_gt.py](gt/build_gt.py). Cấu hình: [gt/config.json](gt/config.json).

1. **Gán file cho component** theo gold standard SAM→code của ArDoCo (khớp tiền tố dài nhất).
2. **Bộ kiểm chứng.** Mũi tên A→T được tính là *verified* nếu trong code main của A có ít nhất một tham chiếu tới T, thuộc một trong các loại sau:
   - `import`: import một type khai báo trong file thuộc T.
   - `use`: dòng dùng type của T.
   - `var_use`: gọi qua biến hoặc field có kiểu của T.
   - `channel`: marker kênh viết tay, mỗi marker ghi lý do. TeaStore: enum `Service.X`, `RegistryClient`, các lớp bọc `LoadBalanced*Operations`. TEAMMATES: import thư viện Datastore.
   - `config`: `ejbconfig.xml` nối required interface của A tới EJB cung cấp T (MediaStore).

   Có hai nhãn phụ:
   - `weak_exception_only`: mũi tên chỉ dựa vào việc import Exception.
   - `verified_test_only`: chỉ có hit trong code test. Không áp dụng cho component vốn là code test (Test Driver, E2E).
3. **Ứng viên** gồm mọi cặp có hit, cộng với các mũi tên do PCM, đáp án cũ và 16 lượt LLM đề xuất (8 drift + 8 recovery).
4. **Kiểm nội dung evidence của LLM.** Ba câu hỏi: file trích có thuộc A không? Trong cửa sổ ±3 dòng có hit tới T không? Hay đó là đúng chỗ nối trong config?

Định nghĩa "mũi tên" ở đây là **phụ thuộc tĩnh có hướng: A dùng B**. Nó bao gồm kế thừa, gọi REST và đăng ký với Registry. Đây không phải data flow như microSecEnD. Quy ước chiều mũi tên vẫn chờ người dùng chốt.

## Quy ước chấm R1–R8

R1 (A → B = A gọi hoặc phụ thuộc B) và R2 (với DB chỉ tính X → DB) là quy ước chiều mũi tên, người dùng chốt 2026-12-23. R3–R8 do agent đề xuất từ các lỗi lệch khi chấm baseline. Người dùng chốt 2026-12-23: **báo cả hai điểm**, điểm chặt (chỉ R1, R2) và điểm theo quy ước (R1–R8).

| Rule | Nội dung | Lấy từ ca nào |
|---|---|---|
| R3 | A dùng interface `IFoo` do B cài đặt thì tính A → B, không tính A → module chứa interface | MediaStore (interface nằm trong `basic`, wiring trong `ejbconfig.xml`) |
| R4 | Thư viện dùng chung (utils, entities) không phải component. Thư viện kết nối (registry client, REST client) tính bắc cầu: X → client → Service thành X → Service | TeaStore: ArchView mất 5 cạnh vì vẽ qua registryclient |
| R5 | Wiring qua cấu hình (DI, ejbconfig) được tính khi cấu hình đó có thật trong repo | Lỗi của ArchView và Code of Theseus |
| R6 | Quan hệ chỉ ở mức khái niệm (ví dụ giữ `String userId`) không tính là phụ thuộc | 9 cạnh của Code2UML |
| R7 | Sơ đồ vẽ thô hơn GT thì cạnh nằm dưới mức chi tiết đó ghi là ngoài phạm vi, không tính FN; node chi tiết hơn GT quy về component chứa nó | TeaStore: CIAO và ArchView chỉ vẽ 6 service |
| R8 | Bỏ cạnh tự trỏ và code test; quan hệ hai chiều tính thành 2 cạnh | Bộ kiểm đã làm sẵn |
| Exception-only | A chỉ import hoặc bắt exception do B khai báo: điểm chặt **tính** là cạnh, điểm theo quy ước **không tính** (người dùng chốt 2026-12-23). Bộ kiểm hiện gắn `weak_exception_only` và không tính, tức là đang theo điểm quy ước | MediaStore `Facade→DB`, `UserManagement→DB`; TEAMMATES `E2E→GAE Datastore`, `UI→GAE Datastore` |

Bộ chấm hiện chỉ cho điểm chặt (R8 đã nằm sẵn trong bộ kiểm). Chế độ chấm theo quy ước chưa cài.

## Kết quả GT

| Dự án | File Java | Ứng viên | verified | Không có bằng chứng | Khác |
|---|---|---|---|---|---|
| MediaStore | 97 | 18 | 13 | 2 (`MediaManagement→TagWatermarking`, `TagWatermarking→Reencoding`) | 2 weak (import Exception), 1 không có code (`FileStorage`) |
| TeaStore | 200 | 24 | 21 | 3 (`Registry→Auth/Persistence/Recommender`: PCM ngược chiều) | — |
| TEAMMATES | 605 | 23 | 20 | 1 (`E2E→UI`: qua trình duyệt, chỉ thấy lúc chạy) | 2 weak (`UI→GAE Datastore`, `E2E→GAE Datastore`) |

- Các mũi tên *không có bằng chứng* trùng với nhãn `not_in_code`/`excluded` của đáp án cũ, và được dựng độc lập.
- Kiểm tay 9 mũi tên verified có ≤ 4 hit: cả 9 đều là import, `extends` hoặc lời gọi thật.

## Chấm lại theo GT mới (P/R có hướng)

| Dự án | PCM | B1 drift | B2 drift (r1 / r2) | Recovery B1/B2 (4 cấu hình) |
|---|---|---|---|---|
| MediaStore | 0.73 / 0.62 | 0.92 / 0.85 | 0.92 / 0.85 cả hai | 1.00 / 0.69 cả 4 |
| TeaStore | 0.50 / **0.14** | 1.00 / 1.00 | 1.00 / 0.57 · 1.00 / 0.71 | 1.00 / 0.33 cả 4 |
| TEAMMATES | 0.90 / 0.45 | — | 1.00 / 0.70 · 1.00 / 0.90 | — |

- **PCM là đáp án tệ nhất trong bảng**, nhất là TeaStore với R 0.14.
- LLM gần như không đề xuất mũi tên sai. FP duy nhất là `MediaAccess→FileStorage`, và mũi tên này không kiểm được vì không có code.
- Recall dao động giữa các lượt chạy (TeaStore B2: 0.57 → 0.71; TEAMMATES: 0.70 → 0.90).
- Recovery bỏ sót mũi tên tới Registry và tới các recommender con. Ở MediaStore, nó bỏ sót các mũi tên tới DB.

## Kiểm nội dung evidence (328 trích dẫn, 16 lượt)

| | Số lượng |
|---|---|
| Đúng vị trí (file có thật, dòng nằm trong file) | 328 (100%) |
| Đúng nội dung (đúng chủ thể, có marker tới T) | 297 (90.5%) |
| **Sai chủ thể**: trích file không thuộc A | 22 (6.7%) |
| Đúng chủ thể nhưng không có marker | 9 (2.7%), phần lớn là `FileStorage` (không có code) |

Ví dụ trích sai chủ thể:
- `WebUI→Auth` trích `LoadBalancedStoreOperations.java:56`, một file của thư viện `registryclient`. Dòng đó đúng là kênh gọi Auth, nhưng không chứng minh WebUI là bên gọi.
- MediaStore recovery B2-code: 9/19 trích dẫn rơi vào `Main.java` của client, không thuộc Facade.
- `Recommender→Registry` trích `RecommenderStartup.java:1`, tức dòng license.

Nếu chỉ kiểm vị trí như các bước trước, cả 31 trích dẫn này đều được tính là hợp lệ.

## Cảnh báo (đọc trước khi dùng số liệu)

1. **Thiên lệch khi dựng.** 3 marker lớp bọc TeaStore và luật `var_use` được thêm *sau khi* xem evidence của LLM: lúc đầu bộ kiểm báo sai ở các trích dẫn đó. Mỗi marker đều được kiểm bằng grep, nhưng bộ kiểm đã được chỉnh có nhìn dữ liệu.
2. **R = 1.00 của B1 TeaStore không chứng minh LLM hoàn hảo.** Ứng viên lấy từ cả LLM lẫn bước quét code. Ở TeaStore, mọi mũi tên verified đều đã được ít nhất một nguồn đề xuất, nên không có mũi tên nào chỉ bước quét code tìm ra để kiểm recall độc lập. Riêng MediaStore có 4 mũi tên như vậy (DB↔MediaAccess/UserDBAdapter, và 2 weak).
3. **Cách gán file phụ thuộc gold standard ArDoCo.** Ví dụ `DB` gồm `DbManager.java` nằm trong module mediaaccess, vì vậy sinh ra mũi tên ngược `DB→MediaAccess`. Đây là phụ thuộc thật trong code, nhưng có tính là "kiến trúc" hay không thì cần người xem.
4. Bộ kiểm chỉ xét **tĩnh** và chỉ cho **Java**. BBB đa ngôn ngữ và có kênh websocket/Redis, chưa làm. Kênh chỉ thấy lúc chạy (`E2E→UI`, `FileStorage`) chỉ được đánh dấu, không chấm.
5. Quy mô: 3 dự án, mỗi cấu hình 1–2 lượt.

## Ý nghĩa cho gap

Hướng **G2 + G1a** (GT có kiểm chứng + kiểm tất định nội dung evidence) làm được, với chi phí thấp: không tốn token, mỗi dự án chạy dưới 1 giây. Thí nghiệm cho thấy ba điều đo được mà PCM hoặc kiểm vị trí không thấy:
- PCM bỏ sót nhiều mũi tên.
- Khoảng 7% trích dẫn sai chủ thể.
- Recall dao động giữa các lượt chạy.

Điểm yếu là marker kênh phải viết tay cho từng dự án (cảnh báo 1). Muốn tổng quát hóa, cần một luật tự suy marker, ví dụ đi qua các lớp thư viện một bước. Đây vẫn là giả thuyết, chưa phải kết luận.

## Chạy lại

```bash
cd kham-pha/architecture-recovery/pilot/gt
python3 -I build_gt.py config.json teastore out/teastore   # tương tự: mediastore, teammates
```

Mỗi dự án sinh ra `out/<dự án>/gt_edges.json` (GT kèm vị trí hit và nguồn đề xuất) và `out/<dự án>/report.txt`. Code dự án nằm ở `artifacts/ardoco_code` (gitignored, xem [02-ardoco](02-ardoco.md)).
