# Chạy lại artifact bằng subscription: CIAO, Code2UML, R2ABench (2026-12-23)

[← Tóm tắt domain](../00-tom-tat.md) · Trạng thái: `Exploring` · Người làm: agent (Claude), theo yêu cầu người dùng 2026-12-23

Ba việc WP02 trước đây ghi là "bị chặn vì cần API" hoặc "chưa làm". Tất cả đều chạy bằng subscription (`claude -p` / Claude Agent SDK đăng nhập CLI), không dùng API trả phí. Chi phí ghi bên dưới là số "USD quy đổi" do CLI báo, không phải tiền thật đã trả.

## Tóm tắt

| Việc | Kết quả | Ý nghĩa cho đề tài |
|---|---|---|
| CIAO chạy bằng `claude -p` (2 section × 2 dự án) | Chạy được. Mũi tên mức component: MediaStore P 1.00 / R 0.85, TeaStore P 1.00 / R 1.00 (so với GT verified, phạm vi alias) | Giống B1: dự án nhỏ, đưa cả repo vào context là gần trần |
| Code2UML generation (multi-agent "full") trên shopping-cart | Chạy được qua Agent SDK; kết quả gần như trùng lượt của tác giả | Tái lập được hệ multi-agent của người khác bằng subscription |
| Kiểm lại cạnh association "not_found" của Code2UML | 55/66 (83%) cạnh "not_found" ở shopping-cart **thật ra có dùng trong code**. Bộ kiểm của họ chỉ xét kiểu của field | Bộ kiểm tất định của họ yếu theo chiều âm tính giả; tỉ lệ "21.5% xác nhận" đánh giá thấp LLM |
| R2ABench (người dùng tải tay) | Phân tích thống kê tái lập được (165 phép kiểm, sai lệch ≤ 7e-15); 110 test qua | G-R2A có 51 repo GitHub **ghim commit + SRS + sơ đồ tham chiếu**: một nguồn dữ liệu đúng loại đề tài cần |

## 1. CIAO bằng subscription

**Cách làm** ([script](scripts/run_ciao_subscription.py)): chép `main.py`, `prompt.json`, `repomix.config.json` gốc vào thư mục tạm, chỉ thay hàm `call_openai_with_retry` bằng `claude -p --model sonnet --tools ""`. Phần dựng prompt dùng nguyên hàm `generate_section` của CIAO.

**Khác bản gốc (ghi trong `meta.json` của mỗi lượt):**
- Model: GPT-5 → Claude Sonnet.
- Repomix gốc chỉ lấy py/html/css/js; thêm `**/*.java` vì hai dự án là Java.
- CLI không có assistant prefill, nên `assistant_payload` được đặt ở đầu user message.
- Chỉ chạy section 3.1 (Component Diagram) và 4 (Components), không chạy cả 11 section.

**Kết quả** (n = 1 lượt mỗi dự án; [chấm điểm](scripts/score_ciao.py), ánh xạ alias → component GT viết tay trong script):

| Dự án | Token repo | Thời gian (cộng 2 lượt), chi phí quy đổi | Pred | P | R | Ghi chú |
|---|---|---|---|---|---|---|
| MediaStore | 38K | 160 s, $0.29 | 11 | 1.00 | 0.85 | 2 FN là `DB->MediaAccess`, `DB->UserDBAdapter`: chiều ngược do cách ánh xạ DB (artifact đã ghi ở [04](04-gt-kiem-chung.md)) |
| TeaStore | 270K | 225 s, $4.09 | 12 | 1.00 | 1.00 | CIAO chỉ vẽ 6 service; 9 cạnh GT giữa các thuật toán recommender nằm ngoài mức chi tiết này (không tính) |

Bằng chứng: `runs-ardoco/{mediastore,teastore}/CIAO-r1/` (documentation.md, meta.json, score.txt).

**Đọc kết quả:** CIAO về bản chất là "gọi LLM trực tiếp trên repo đã làm phẳng" với prompt arc42, tức cùng loại với B1. Trên dự án nhỏ, cả hai đều gần trần. CIAO không gắn evidence file/dòng cho mũi tên.

## 2. Code2UML generation bằng subscription

**Cách làm** ([wrapper](scripts/run_code2uml_subscription.py)): gọi `_generate_one` của `experiments/run_experiment.py`, đặt `APP_USE_BEDROCK=false`, không đặt `ANTHROPIC_API_KEY`. Agent SDK dùng đăng nhập của `claude` CLI. Model ghim theo gói: `claude-sonnet-4-6`.

| | Lượt của mình (`full_subscription`) | Lượt của tác giả (`full` rep1) | Tác giả `single_view` rep1 |
|---|---|---|---|
| Sơ đồ / phiên agent | 5 / 11 | 5 | 1 |
| Thời gian, chi phí | 259 s, $2.95 quy đổi | — | — |
| Cạnh có hai đầu mút trong repo | 69 | 68 | 12 |
| Có căn cứ trong code ([kiểm](scripts/check_puml_edges.py)) | 60 (54 assoc + 6 inherit) | 59 | 12 |
| Không có căn cứ | 9 | 9 (đúng 9 cạnh đó) | 0 |

- 9 cạnh không có căn cứ đều là quan hệ "khái niệm" giữa các bean (ví dụ `CartBean → UserBean`): trong code, `CartBean` chỉ giữ `String userId`, không tham chiếu kiểu `UserBean`. Đây là liên kết miền suy từ tên field, không phải phụ thuộc trong code.
- Không kiểm compile vì máy chưa cài PlantUML (manifest ghi `partial`, `checked: 0`).
- Bằng chứng: [code2uml/](code2uml/) (puml, run_manifest.json, edge_check_shopping-cart.txt).

**Phát hiện phụ khi đọc gói replication (commit `fac9fa8`, 2026-10-30), chưa có trong arXiv v1:**
- Có so sánh multi-agent ("full", 8 case) với single-agent ("single_view"): entity recall 0.571 vs 0.365, relationship precision (IR) **0.35 vs 0.671**, chi phí **$2.70 vs $0.15 mỗi case** (khoảng 18 lần), 16.5 vs 1 phiên agent (`experiments/results/tables/revised_full.csv`).
- Có thêm baseline plain LLM (cả IR, 1M context) và reverse engineering tất định.
- Như vậy dòng "Code2UML không so với single-agent" trong [06](../06-khao-sat-multi-agent-diagram.md) chỉ đúng với paper v1. Bản sửa: multi-agent tăng recall nhưng giảm precision quan hệ, và đắt hơn nhiều.

## 3. Kiểm lại cạnh "not_found" trong audit của Code2UML

Script audit gốc (`release/audits/audit_relations.py`) **không chạy nguyên trạng được**: nó import module `independent_verification` không có trong gói, và trỏ vào thư mục Desktop của tác giả. Vì vậy mình kiểm lại trực tiếp trên source ghim commit.

**Cách làm** ([script](scripts/recheck_code2uml_notfound.py)): với mỗi cạnh association `not_found` của shopping-cart (commit `30fcead`, đúng pin của họ), tìm tên kiểu đích trong thân file nguồn (bỏ comment, import, package). Đây là cùng loại hit `use` trong bộ kiểm của nhóm ([04](04-gt-kiem-chung.md)).

| Kết quả | Số cạnh |
|---|---|
| Có dùng trong thân class nguồn (biến cục bộ, `new`, gọi static, tham số) | **55 / 66** |
| Không dùng: 10 cạnh bean qua ID kiểu String + `OrderServiceImpl → IDUtil` | 11 / 66 |

Ví dụ cạnh bị đánh "not_found" nhưng có thật: `ShipmentServlet → OrderServiceImpl` (`new OrderServiceImpl().shipNow(...)`), `UserServiceImpl → DBUtil` (`DBUtil.provideConnection()`). Bằng chứng: [code2uml/recheck_notfound_shopping-cart.txt](code2uml/recheck_notfound_shopping-cart.txt).

**Ý nghĩa:**
- Code2UML **có** một bộ kiểm quan hệ tất định trên code, nhưng chạy sau (audit), không nằm trong vòng sinh, và chỉ xét field. Phần adjudication của họ chỉ xử lý inheritance (97.7% xác nhận); association vẫn chưa phân xử.
- Trên shopping-cart, "not_found" chủ yếu là âm tính giả của bộ kiểm, không phải LLM bịa. Điều này **thu hẹp** gap G-b: không thể nói "không ai kiểm tất định quan hệ trên code". Phần vẫn còn trống là kiểm *nội dung evidence* từng mũi tên và đưa kết quả kiểm vào vòng sinh.
- Giới hạn: mới 1 dự án nhỏ (66 cạnh). Debezium (150 cạnh) và Mindustry (111 + 370) chưa kiểm vì repo lớn; cần báo dung lượng trước khi tải.

## 4. R2ABench (bản người dùng tải tay)

**File:** `artifacts/r2abench/R2ABench.zip` (52.8 MB, SHA-256 `b4b8ccc6…0575a6`). File ban đầu nằm ở gốc repo và không bị `.gitignore` nên mình chuyển vào `artifacts/` (đã ignore).

**Tái lập:**
- `analysis/paired_tests/analyze.py` chạy lại (Python 3.14, numpy 2.5, pandas 3.1, scipy 1.18, statsmodels 0.15; bản ghim 1.26.4 không cài được trên Python 3.14): 165 phép kiểm khớp file phát hành, chênh lệch số lớn nhất 7.1e-15, không đổi kết luận nào.
- `unittest` trong `evaluation_script/tests`: 110 test qua.
- Các bước sinh view và ghép node L1 cần API (OpenAI-compatible), chưa chạy.

**Những điểm đọc được từ dữ liệu:**

| Điểm | Chi tiết |
|---|---|
| Quy mô | 68 dự án (17 E-R2A + 51 G-R2A), 5 model × 4 cách chạy = 1,360 case; 1,128 view hợp lệ |
| Edge F1 | Bản phát hành dùng metric "hierarchy-aware": gộp lại 0.20; theo cấu hình 0.12–0.27. Con số "≤ 0.176" trong [06](../06-khao-sat-multi-agent-diagram.md) là theo bản paper đã đọc, khác metric phát hành |
| Ghép node L1 | Do LLM (`gpt-5.4-mini`) làm. Người duyệt 100 câu hỏi: chấp nhận 86% (matched 92.8%, unmatched 52.9%) |
| G-R2A | 51 repo GitHub, **mỗi repo có commit SHA** (`candidate_scores.csv`). SRS do LLM sinh từ "evidence pack" của repo rồi người duyệt. Sơ đồ tham chiếu vẽ lại từ ảnh kiến trúc có sẵn trong repo |
| Ngôn ngữ G-R2A (ước lượng theo đuôi file trong evidence pack) | JS 8, Java 7, Python 7, Go 6, TS 4, Kotlin 1, C# 1; 17 repo evidence không có file code |

**Ý nghĩa:** G-R2A là nguồn có đủ ba thứ đề tài cần (code ghim commit, đặc tả NL, sơ đồ tham chiếu), nhưng: (a) đặc tả do LLM sinh từ chính repo; (b) sơ đồ tham chiếu là sơ đồ tác giả repo tự vẽ, chưa ai kiểm nó khớp code; (c) chỉ ~7 repo Java, nên bộ kiểm hiện tại (chỉ Java) chỉ dùng được cho phần nhỏ. Chưa chọn dùng; đây là ứng viên dataset cho WP03.

## Giới hạn

- n = 1 lượt cho mỗi cấu hình; chưa đo dao động.
- Ánh xạ alias CIAO → component GT do mình viết tay (trong `score_ciao.py`).
- Kiểm "có dùng tên kiểu" là kiểm mức file, có thể dương tính giả (ví dụ tên chỉ xuất hiện trong chuỗi), chưa có người thứ hai đọc lại.
- Chạy bằng subscription đổi model của CIAO (GPT-5 → Sonnet), nên đây không phải tái lập số liệu paper CIAO.
