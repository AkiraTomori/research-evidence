# Chạy lại artifact bằng subscription: CIAO, Code2UML, ArchView, R2ABench, SARIF, Code of Theseus (2026-12-23)

[← Tóm tắt domain](../00-tom-tat.md) · Trạng thái: `Exploring` · Người làm: agent (Claude), theo yêu cầu người dùng 2026-12-23

Các việc WP02 trước đây ghi là "bị chặn vì cần API" hoặc "chưa làm". Các bước gọi LLM đều chạy bằng subscription (`claude -p`, Claude Agent SDK đăng nhập CLI, hoặc proxy cục bộ chuyển request OpenAI sang `claude -p`), không dùng API trả phí. Chi phí ghi bên dưới là "USD quy đổi" do CLI báo, không phải tiền đã trả. Code do LLM sinh (ArchView) và binary tải về (SARIF) đều chạy trong Docker, `--network none`.

> **Cập nhật 2026-12-23 (quy ước chiều mũi tên):** sau khi người dùng chốt "DB chỉ tính X → DB", GT MediaStore còn 11 mũi tên verified. Chấm lại MediaStore: CIAO P 1.00 / **R 1.00**, ArchView P 0.67 / **R 0.73**, Code of Theseus P 0.50 / **R 0.55** (file `score*.txt` đã cập nhật). Các số MediaStore bên dưới là trước khi chốt quy ước; TeaStore không đổi.

## Tóm tắt

| Việc | Kết quả | Ý nghĩa cho đề tài |
|---|---|---|
| CIAO (2 section × 2 dự án) | MediaStore P 1.00 / R 0.85, TeaStore P 1.00 / R 1.00 so với GT verified | Gọi LLM trực tiếp trên repo nhỏ là gần trần, giống B1 |
| ArchView (pipeline đầy đủ: tóm tắt → sinh code → render, sửa ≤ 3 lần) | MediaStore P 0.67 / R 0.62, TeaStore P 1.00 / R 0.58 | **Case fail mới:** bước tóm tắt trung gian làm mất cấu hình thật, bước sinh tự "điền" một cấu hình hợp lý nhưng sai |
| Code2UML generation (multi-agent "full") | Chạy được; gần trùng lượt của tác giả; 5/5 sơ đồ compile | Tái lập được hệ multi-agent của người khác |
| Kiểm lại "not_found" của audit Code2UML (4 corpus, 697 cạnh) | **438 cạnh (63%; 78% trong số kiểm được) có dùng trong code** | Bộ kiểm tất định của họ âm tính giả nhiều; "21.5% xác nhận" đánh giá thấp LLM |
| R2ABench | Thống kê tái lập được; sinh view chạy được qua proxy; **đổi judge ghép node làm Edge F1 đổi tới 3 lần** trên cùng sơ đồ | Điểm mũi tên của benchmark phụ thuộc judge LLM: lý lẽ cho GT tất định (G-c) |
| SARIF (binary Linux) | Chạy được, tất định giữa 2 lượt, nhưng **không trùng kết quả công bố** (17 vs 15 cụm) | Output là cụm file, không có mũi tên: không dùng làm baseline cho đề tài |
| Code of Theseus (Arcan → đồ thị package → LLM sinh C4) | TeaStore P 1.00 / R 1.00; MediaStore P 0.50 / R 0.46 | **Cùng loại case fail với ArchView:** đầu vào nén (đồ thị phụ thuộc tĩnh) không có wiring qua `ejbconfig`, LLM đoán Facade gọi thẳng 6 EJB |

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

Sơ đồ PlantUML của CIAO đều compile (MediaStore 4/4, TeaStore 9/9; [kết quả](code2uml/plantuml_syntax_check.txt)). Bằng chứng: `runs-ardoco/{mediastore,teastore}/CIAO-r1/`.

**Đọc kết quả:** CIAO về bản chất là "gọi LLM trực tiếp trên repo đã làm phẳng" với prompt arc42, cùng loại với B1. Trên dự án nhỏ, cả hai đều gần trần. CIAO không gắn evidence file/dòng cho mũi tên.

## 2. ArchView bằng subscription

**Cách làm** ([script](scripts/run_archview_subscription.py)): nạp nguyên `Summary_extraction.py` và `viewGeneration.py` (cấu hình `ArchView/Claude_3.5_Sonnet`). Giữ hàm đọc repo, chia chunk, 2 prompt tóm tắt, `prompt_builder` và vòng sửa lỗi tối đa 3 lần.

**Khác bản gốc (ghi trong `meta.json`):**
- Gemini 2.0 Flash (tóm tắt) và Claude 3.5 Sonnet (sinh view) → `claude -p --model sonnet`; không đặt được temperature 0.7 / max_tokens 1024.
- Metadata của view (Concern, Granularity, Notation…) trong paper lấy từ chú thích ảnh GT; MediaStore/TeaStore không có, nên dùng **một bộ metadata cố định** "component view, boxes_and_arrows" cho cả hai.
- Code Python do LLM sinh chạy trong Docker ([Dockerfile](scripts/docker/archview-render/Dockerfile)) thay vì chạy trực tiếp trên máy.

**Kết quả** ([chấm điểm](scripts/score_archview.py), chấm chặt, không tính bắc cầu qua node trung gian):

| Dự án | Lượt gọi, thời gian, chi phí quy đổi | Render | Pred | P | R | FP / FN chính |
|---|---|---|---|---|---|---|
| MediaStore | 4, 77 s, $2.31 | Lần 1 thành công | 12 | 0.67 | 0.62 | FP: chuỗi `MediaManagement→Cache→Reencoding→TagWatermarking→AudioWatermarking`. FN: `Cache/Reencoding/TagWatermarking→MediaAccess` (+ 2 FN chiều DB như CIAO) |
| TeaStore | 8, 192 s, $6.16 | Lần 1 lỗi, lần 2 thành công | 7 | 1.00 | 0.58 | FN: 5 cạnh `X→Registry`; ArchView vẽ các service đi qua node thư viện `registryclient` rồi mới tới Registry |

**Case fail ở MediaStore:** bản tóm tắt viết đúng rằng "Cache, Reencoder, TagWatermarking, AudioWatermarking đều implement `IDownload`… thứ tự đặt hoàn toàn trong `ejbconfig.xml`". Bước sinh view (chỉ thấy bản tóm tắt, không thấy code) đã **tự chọn một thứ tự nối chuỗi**. Còn `ejbconfig.xml` thật (file duy nhất trong repo) nối từng bean thẳng vào MediaAccess. CIAO đọc code trực tiếp nên vẽ đúng và còn ghi chú điều này. Đây là lỗi do thông tin bị mất khi qua bản tóm tắt trung gian, không phải do LLM "bịa" tên component.

Bằng chứng: `runs-ardoco/{mediastore,teastore}/ArchView-r1/` (summary.md, view.py, ảnh, meta.json, score.txt).

## 3. Code2UML generation bằng subscription

**Cách làm** ([wrapper](scripts/run_code2uml_subscription.py)): gọi `_generate_one` của `experiments/run_experiment.py`, đặt `APP_USE_BEDROCK=false`, không đặt `ANTHROPIC_API_KEY`. Agent SDK dùng đăng nhập của `claude` CLI. Model ghim theo gói: `claude-sonnet-4-6`.

| | Lượt của mình (`full_subscription`) | Lượt của tác giả (`full` rep1) | Tác giả `single_view` rep1 |
|---|---|---|---|
| Sơ đồ / phiên agent | 5 / 11 | 5 | 1 |
| Thời gian, chi phí | 259 s, $2.95 quy đổi | — | — |
| Compile (PlantUML 1.2026.8, `-syntax` như validator của họ) | 5/5 | 5/5 | — |
| Cạnh có hai đầu mút trong repo | 69 | 68 | 12 |
| Có căn cứ trong code ([kiểm](scripts/check_puml_edges.py)) | 60 (54 assoc + 6 inherit) | 59 | 12 |
| Không có căn cứ | 9 | 9 (đúng 9 cạnh đó) | 0 |

- 9 cạnh không có căn cứ đều là quan hệ "khái niệm" giữa các bean (ví dụ `CartBean → UserBean`): trong code, `CartBean` chỉ giữ `String userId`. Đây là liên kết miền suy từ tên field, không phải phụ thuộc trong code.
- Bằng chứng: [code2uml/](code2uml/) (puml, run_manifest.json, edge_check_shopping-cart.txt, plantuml_syntax_check.txt).

**Phát hiện phụ khi đọc gói replication (commit `fac9fa8`, 2026-10-30), chưa có trong arXiv v1:**
- Có so sánh multi-agent ("full", 8 case) với single-agent ("single_view"): entity recall 0.571 vs 0.365, relationship precision (IR) **0.35 vs 0.671**, chi phí **$2.70 vs $0.15 mỗi case** (khoảng 18 lần), 16.5 vs 1 phiên agent (`experiments/results/tables/revised_full.csv`).
- Có thêm baseline plain LLM (cả IR, 1M context) và reverse engineering tất định.

## 4. Kiểm lại cạnh "not_found" trong audit của Code2UML

Script audit gốc (`release/audits/audit_relations.py`) **không chạy nguyên trạng được**: nó import module `independent_verification` không có trong gói, và trỏ vào thư mục Desktop của tác giả. Mình kiểm lại trực tiếp trên source.

**Source:** đúng commit "archival cutoff" trong `pinned_revisions.csv`, là commit mà thư mục `corpus/repos` của audit được ghim tới: shopping-cart `30fcead`, Debezium `1d381a8`, Mindustry `837aa17`. Debezium và Mindustry clone kiểu partial, chỉ lấy file `.java` (67 MB tổng). Corpus `mindustry-block` cũng được kiểm trên `837aa17`; gói còn ghi một commit khác (`a4178e4`) trong `corpus_resolved.json`, chưa rõ block này sinh ở commit nào.

**Cách làm** ([script](scripts/recheck_code2uml_notfound.py)): với mỗi cạnh association `not_found`, chuẩn hóa tên (bỏ generic, lấy phần sau dấu chấm), rồi tìm tên kiểu đích trong thân file nguồn (bỏ comment, import, package). Đây là cùng loại hit `use` trong bộ kiểm của nhóm ([04](04-gt-kiem-chung.md)).

| Corpus | Tổng | Có dùng trong code | Không dùng | Lỗi parse của audit gốc (`0..*`, `1`, `many`…) | Không thấy file nguồn | Khác |
|---|---|---|---|---|---|---|
| shopping-cart | 66 | 55 | 11 | 0 | 0 | 0 |
| Debezium | 150 | 113 | 8 | 20 | 9 | 0 |
| Mindustry (archived) | 111 | 56 | 12 | 24 | 15 | 4 |
| Mindustry (block) | 370 | 214 | 89 | 22 | 37 | 8 |
| **Tổng** | **697** | **438 (63%)** | 120 | 66 | 61 | 12 |

"Khác" gồm chỉ có chiều ngược (6) và tự trỏ / lớp lồng (6). Trong 564 cạnh kiểm được (có dùng + không dùng + chiều ngược), **78% có dùng trong code**.

Nhóm "không dùng" vẫn còn phụ thuộc thật mà kiểm theo tên kiểu không thấy:
- `NetClient → Net`: dùng qua field static `Vars.net` (`import static mindustry.Vars.*`), tên kiểu `Net` không xuất hiện.
- 58/101 cạnh "không dùng" của Mindustry là `XComp → YComp` theo quy ước annotation của Mindustry (ví dụ `HealthComp implements Posc`, `Posc` là interface sinh từ `PosComp`).

Vậy 63% là **cận dưới**. Bằng chứng: [code2uml/recheck_notfound_*.txt](code2uml/).

**Ý nghĩa:**
- Code2UML **có** một bộ kiểm quan hệ tất định trên code, nhưng chạy sau (audit), không nằm trong vòng sinh, chỉ xét field, và parse nhầm nhãn bội số thành tên lớp. Adjudication của họ chỉ xử lý inheritance (97.7% xác nhận).
- "not_found" chủ yếu là âm tính giả của bộ kiểm. Điều này **thu hẹp** gap G-b: không thể nói "không ai kiểm tất định quan hệ trên code". Phần còn trống là kiểm *nội dung evidence* từng mũi tên và đưa kết quả kiểm vào vòng sinh.

## 5. R2ABench

**File:** `artifacts/r2abench/R2ABench.zip` (52.8 MB, SHA-256 `b4b8ccc6…0575a6`), người dùng tải tay. File ban đầu nằm ở gốc repo và không bị `.gitignore` nên mình chuyển vào `artifacts/` (đã ignore).

### 5a. Tái lập phần offline

- `analysis/paired_tests/analyze.py` (Python 3.14, numpy 2.5, pandas 3.1, scipy 1.18, statsmodels 0.15; bản ghim 1.26.4 không cài được trên Python 3.14): 165 phép kiểm khớp file phát hành, chênh lệch số lớn nhất 7.1e-15, không đổi kết luận nào.
- `unittest` trong `evaluation_script/tests`: 110 test qua.

### 5b. Sinh view và chấm L1 bằng subscription

Code của họ gọi endpoint OpenAI-compatible qua HTTP. Mình dựng một [proxy cục bộ](scripts/openai_compat_claude_proxy.py) chuyển request sang `claude -p` (system message → `--system-prompt`, `response_format` → `--json-schema`), nên **không sửa code R2ABench**. Proxy bỏ qua temperature; mọi request ghi vào [proxy_calls.jsonl](r2abench/proxy_calls.jsonl). Tổng 8 lượt gọi, $0.70 quy đổi, 0 lỗi.

- **Sinh view (`generation/direct.py`)** cho `AwesomeMusic` (E-R2A) và `s000001` jseats (G-R2A): cả hai qua kiểm cú pháp PlantUML. Bằng chứng: [r2abench/direct/](r2abench/direct/).
- **Độ nhạy theo judge ghép node** ([script](scripts/r2abench_judge_sensitivity.py), seed 7): lấy view đã phát hành (`claude-sonnet-4-6`, `direct`), chấm L1 protocol v2 hai lần trên **cùng cặp sơ đồ**: (1) cache `gpt-5.4-mini` đã phát hành; (2) judge Claude Sonnet mới. Chỉ giữ case có cạnh tham chiếu so được; **8 case bị loại vì sơ đồ tham chiếu không có cạnh có hướng nào** (Edge F1 khi đó bằng 0 một cách hiển nhiên).

| Case | Node coverage (GPT → Claude) | Edge F1 (GPT → Claude) |
|---|---|---|
| E-R2A modelevolution | 1.00 → 0.70 | 0.075 → 0.074 |
| E-R2A prompthub | 1.00 → 0.96 | 0.000 → 0.000 |
| E-R2A asp | 0.96 → **0.52** | 0.140 → **0.235** |
| G-R2A s000024 | 1.00 → 0.80 | 0.047 → 0.071 |
| G-R2A s000058 | 0.60 → 0.50 | 0.133 → 0.129 |
| G-R2A s000002 | 1.00 → 1.00 | 0.121 → **0.381** |

Bằng chứng: [r2abench/judge_sensitivity/](r2abench/judge_sensitivity/) (summary.json, cache alignment mới, output từng lượt).

**Đọc kết quả:** cùng một sơ đồ, chỉ đổi judge ghép node, Edge F1 có case tăng hơn 3 lần (0.12 → 0.38) và node coverage có case giảm gần một nửa. n = 6 nên không đủ để kết luận chiều lệch, nhưng đủ cho thấy điểm mũi tên của R2ABench **không tách được khỏi judge LLM**. Đây là bằng chứng cụ thể cho G-c (cần GT mũi tên tất định). Lưu ý: so sánh dùng protocol v2, không phải metric hierarchy-aware trong bảng phát hành.

### 5c. Những điểm đọc được từ dữ liệu

| Điểm | Chi tiết |
|---|---|
| Quy mô | 68 dự án (17 E-R2A + 51 G-R2A), 5 model × 4 cách chạy = 1,360 case; 1,128 view hợp lệ |
| Edge F1 | Bản phát hành dùng metric "hierarchy-aware": gộp lại 0.20; theo cấu hình 0.12–0.27. Con số "≤ 0.176" trong [06](../wp01/06-khao-sat-multi-agent-diagram.md) là theo bản paper đã đọc |
| Ghép node L1 | Do LLM (`gpt-5.4-mini`). Người duyệt 100 câu hỏi: chấp nhận 86% (matched 92.8%, unmatched 52.9%) |
| G-R2A | 51 repo GitHub, mỗi repo có commit SHA (`candidate_scores.csv`). SRS do LLM sinh từ "evidence pack" rồi người duyệt. Sơ đồ tham chiếu vẽ lại từ ảnh kiến trúc có sẵn trong repo. `jseats` có mặt cả trong ArchView |
| Ngôn ngữ G-R2A (ước lượng theo đuôi file trong evidence pack) | JS 8, Java 7, Python 7, Go 6, TS 4, Kotlin 1, C# 1; 17 repo evidence không có file code |

**Ý nghĩa:** G-R2A có đủ ba thứ đề tài cần (code ghim commit, đặc tả NL, sơ đồ tham chiếu), nhưng: (a) đặc tả do LLM sinh từ chính repo; (b) sơ đồ tham chiếu chưa ai kiểm với code; (c) chỉ ~7 repo Java. Ứng viên dataset cho WP03, chưa chọn.

## 6. SARIF

- Binary trong repo chỉ là con trỏ Git LFS. Tải bản thật (109 MB) qua LFS batch API của GitHub; SHA-256 khớp con trỏ (`98efcbf6…a8dfa`).
- README ghi chạy trên Ubuntu 18.04, nhưng binary đòi **GLIBC 2.35** nên phải dùng Ubuntu 22.04 ([Dockerfile](scripts/docker/sarif/Dockerfile)). `ctags` đi kèm mất bit thực thi khi clone, phải `chmod +x`.
- Chạy demo Distributed Camera (C/C++, khoảng 25 s mỗi lượt, giả lập amd64), 2 lượt:

| | Lượt 1 | Lượt 2 | Công bố (`Data/…/SARIF Default/distributed_camera`) |
|---|---|---|---|
| Số cụm | 17 | 17 (cùng phân hoạch) | 15 |
| MoJoFM | 0.909 | 0.909 | 0.904 |
| a2a | 0.907 | 0.907 | 0.902 |
| c2c_cvg | 0.00 | 0.00 | 0.33 |

- Tất định giữa các lượt của mình nhưng **không trùng kết quả công bố**, trái với README ("should be identical"). Chưa rõ nguyên nhân: môi trường khác, hoặc binary khác bản dùng cho paper.
- SARIF cho ra **cụm file** (module view), không có mũi tên giữa thành phần, nên không chấm được bằng GT mũi tên của nhóm. Bằng chứng: [sarif/](sarif/).

## 7. Code of Theseus

Người dùng duyệt tải image Arcan (2026-12-23).

**Cách làm:**
1. **Phân tích tĩnh:** build `reverse-se-collector` từ `collect-kit/Dockerfile.collector` trên image `ghcr.io/arcan-tech/arcan-2-cli-trial` (tải 1.2 GB, 3.7 GB sau giải nén, amd64 chạy giả lập; Arcan là mã đóng, bản trial). Chạy `--network none`. Arcan cần lịch sử git của chính repo: thư mục `ardoco_code` không có, nên lần đầu Arcan báo "0 versions" và không ra output. Mình chép code ra thư mục tạm, tạo repo git một commit, rồi chạy lại: MediaStore 7 s, TeaStore 11 s.
2. **Sinh C4:** `reverse_se.generation.inference_litellm --tasks c4` (prompt gốc), model `openai/...` trỏ vào proxy ở mục 5b. 2 lượt gọi, $0.30 quy đổi, 0 lỗi.
3. **Chấm** ([script](scripts/score_theseus.py)): lấy `Rel(a, b)` trong sơ đồ C4 Container, ánh xạ alias viết tay.

| Dự án | Đồ thị package (Arcan) | Pred | P | R | FP / FN |
|---|---|---|---|---|---|
| MediaStore | 26 node, 68 cạnh | 12 | 0.50 | 0.46 | FP: `Facade→{Cache, MediaAccess, Reencoding, AudioWatermarking, TagWatermarking, Packaging}`. FN: các `X→MediaAccess` của chuỗi download, `MediaManagement→Packaging` (+ 2 FN chiều DB) |
| TeaStore | 50 node, 114 cạnh | 12 | 1.00 | 1.00 | — |

**Vì sao MediaStore sai:** trong đồ thị package của Arcan **không có cạnh EJB→EJB nào**; mọi EJB chỉ phụ thuộc vào `basic.*` (interface, DTO, exception dùng chung). Wiring thật nằm trong `ejbconfig.xml`, mà phân tích tĩnh mức import không thấy. LLM chỉ còn mô tả chữ, nên đoán "Facade điều phối mọi EJB". Bộ kiểm của nhóm có đọc `ejbconfig` ([04](04-gt-kiem-chung.md)) nên lấy lại được các cạnh này. TeaStore thì quan hệ REST hiện ra trong code nên đồ thị đủ thông tin.

Bằng chứng: [theseus/](theseus/) (`collect/*.jsonl` đầu ra Arcan, log, id image; `llm_results/` tài liệu C4; `score_*.txt`; `proxy_calls.jsonl`).

## Giới hạn

- n = 1 lượt cho mỗi cấu hình sinh (CIAO, ArchView, Code2UML); chưa đo dao động.
- Ánh xạ tên component → GT do mình viết tay (`score_ciao.py`, `score_archview.py`).
- Metadata view của ArchView là bộ cố định do mình đặt, không phải metadata từ GT như trong paper.
- Kiểm "có dùng tên kiểu" là kiểm mức file, có thể dương tính giả (tên chỉ xuất hiện trong chuỗi) và âm tính giả (dùng qua field static, quy ước annotation); chưa có người thứ hai đọc lại.
- Chạy bằng subscription đổi model của CIAO và ArchView, nên đây không phải tái lập số liệu của paper.
