# Repository Understanding: bản đồ các nhánh (2026-12-11)

[← Về trang chính](RESEARCH_CONTEXT.md)

> Người dùng nêu muốn tìm hiểu domain này (2026-12-11). Đây **chưa phải** lựa chọn đề tài. Chưa chạy code nào. Nhận định về gap là **giả thuyết của agent**.

**Mức bằng chứng:** `[trang]` = đọc từ README/paper (một phần qua bản tóm tắt của công cụ fetch, cần đối chiếu lại trước khi trích dẫn); `[snippet]` = chỉ thấy qua kết quả tìm kiếm, `Not verified`.

## Có bao nhiêu nhánh?

Không có con số chuẩn: các lượt tìm kiếm chưa thấy survey nào định nghĩa taxonomy cho riêng domain này. Cách chia dưới đây là của agent, nhóm theo **dùng tín hiệu gì để đo "hiểu"**: **6 nhóm, 18 nhánh** (một số nằm ở rìa domain).

"Mac" = khả năng chạy phần đánh giá trên macOS arm64 với ngân sách API nhỏ, suy từ tài liệu, chưa chạy thử. `?` = chưa kiểm tra.

| # | Nhánh | "Hiểu" đo bằng | Đại diện | Code/data | Chấm | Mac |
|---|---|---|---|---|---|---|
| | **1. Định vị** | | | | | |
| 1 | Issue localization | Tìm đúng file/function cần sửa | LocAgent, SpIDER `[trang]` | Có | Khách quan | Có vẻ được |
| 2 | Feature localization / thêm feature | Từ yêu cầu tính năng, tìm chỗ cài đặt | [RACE-Bench](https://arxiv.org/html/2603.26337) `[snippet]` | ? | ? | ? |
| 3 | Context retrieval cho agent và code completion | Lấy đúng ngữ cảnh | [Agent Retrieval Bench](https://github.com/eyuansu62/agent-retrieval-bench) `[trang]`; RepoBench `[snippet]` | Có (ARB) | Khách quan | Lexical/BM25/RepoMap có vẻ được |
| 4 | Vulnerability localization | Tìm vị trí lỗ hổng | [VulnGym](https://arxiv.org/abs/2608.02001) `[trang]` | Không thấy | Khách quan | ? |
| | **2. Giải thích** | | | | | |
| 5 | Repository QA | Trả lời câu hỏi về codebase | [SWE-QA](https://github.com/peng-weihan/SWE-QA-Bench), [RepoProbe](https://github.com/Tencent-Hunyuan/RepoProbe) `[trang]` | Có | LLM judge | SWE-QA có vẻ được; RepoProbe cần Docker |
| 6 | Sinh tài liệu | Chất lượng wiki | [CodeWiki](https://github.com/FSoft-AI4Code/CodeWiki) `[trang]` | Có | LLM judge | Được, tốn tiền |
| 7 | Architecture recovery | Dựng lại sơ đồ kiến trúc | [ArchAgent](https://arxiv.org/abs/2601.13007) `[trang]` | Chỉ có data | 30 kỹ sư chấm | Khó tái lập cách chấm |
| 8 | Traceability | Nối requirement, tài liệu, issue với code | [LinkAnchor](https://arxiv.org/pdf/2508.12232), [ArDoCo](https://arxiv.org/pdf/2606.28064) `[snippet]` | ? (theo snippet là có) | Khách quan (theo snippet) | ? |
| | **3. Dự đoán hành vi và ảnh hưởng** | | | | | |
| 9 | Suy luận runtime/dataflow | Đoán điều xảy ra khi chạy | [SWE-Flux](https://github.com/HamedTaherkhani/SWE-Flux) `[trang]` | Có | Khách quan | Khó: cần Docker, image x86_64 |
| 10 | Dự đoán output và call chain | Đoán output, chuỗi gọi hàm | [RepoReasoner](https://github.com/DeepSoftwareAnalytics/RepoReasoner) `[trang]` | Có, **không có license** | Khách quan | ? (thí nghiệm gốc dùng GPU; qua API chưa kiểm tra) |
| 11 | Change impact analysis | Sửa một chỗ thì ảnh hưởng đâu | Xem mục D | ? | Khách quan (co-change) | ? |
| | **4. Lịch sử và tiến hóa** | | | | | |
| 12 | Tái dựng commit history | Tách một patch gộp thành các commit hợp lý | [AtomicCommitBench](https://github.com/mathieu0905/AtomicCommit) `[trang]` | Có | Khách quan | Có vẻ được |
| 13 | Memory qua lịch sử repository | Kiến thức cũ có giúp task mới không | [MemDev-Bench](https://arxiv.org/abs/2610.27524) `[trang]` | Không thấy | Khách quan | Cần Docker, chạy test |
| 14 | Hiểu repository theo thời gian | Trạng thái code ở các thời điểm | [SWE-Time](https://arxiv.org/pdf/2611.12083) `[snippet]` | ? | ? | ? |
| 15 | Tái sử dụng code có sẵn | Agent có dùng lại hay viết trùng | [RepoReuse](https://arxiv.org/abs/2609.35357) `[trang]` | Không thấy | Khách quan | Cần chạy test |
| | **5. Phạm vi và vận hành** | | | | | |
| 16 | Cross-repository | Sửa phối hợp nhiều repo | [CrossSWE](https://huggingface.co/datasets/CrossSWE/CrossSWE-Bench) `[trang]` | Chỉ thấy data | Khách quan | Khó: Docker linux/amd64 |
| 17 | Dựng môi trường chạy | Từ repo ra môi trường chạy được | [Multi-Docker-Eval](https://arxiv.org/pdf/2512.06915) `[snippet]` | ? | ? | ? |
| | **6. Con người** | | | | | |
| 18 | Program comprehension, onboarding | User study với developer | [CodeMap](https://gaojie058.github.io/code-map/) `[snippet]` | ? | Người tham gia | Cần tuyển người |

**Lớp phương pháp** (cắt ngang các nhánh, không tính là nhánh): `grep`/lexical, embedding, code graph, context file (AGENTS.md), đầu vào ảnh.

## Lọc theo D2, D4 và máy hiện có

| Kết quả lọc | Nhánh |
|---|---|
| **Giữ lại** | 1 + 3 (gộp thành mục A), 5 (mục B), 12 (mục F) |
| **Giữ lại có điều kiện** | 10 (mục E): repo không có license, cần tác giả cho phép |
| Vướng điều kiện chạy | 9, 16: cần x86 |
| Vướng cách chấm hoặc chi phí | 6, 7 |
| Không thấy code/data công khai (D2) | 4, 13, 15 |
| Chưa đủ bằng chứng, không phải `Rejected` | 2, 8, 11, 14, 17, 18 |

Chữ cái A–F dưới đây chỉ là nhãn mục, không phải thứ hạng.

## A. Localization và context retrieval (nhánh 1, 3)

- Benchmark và baseline: LocAgent, Loc-Bench (xem [09, mục 1](09-khao-sat-2026-12-11.md)).
- [SpIDER](https://github.com/amazon-science/SpIDER) (Apache-2.0) và [SpIDER-Bench](https://huggingface.co/datasets/AmazonScience/SpIDER-Bench): Python, Java, JavaScript, TypeScript; đường chạy qua API không cần GPU, mặc định 5 lần gọi LLM mỗi instance; kết hợp dense retrieval với cạnh đồ thị, [paper](https://arxiv.org/html/2512.16956) báo cáo Recall@20 tăng ít nhất 13% (tương đối) với cạnh `contains` `[trang]`.
- SpIDER-Bench: license dữ liệu theo từng repo gốc. Bản đầy đủ khoảng 7 GB parquet và 73 GB file pickle dựng lại, nên chỉ tải một subset. **File pickle thực thi code khi load**; dựng lại từ parquet trên máy mình `[trang]`.
- [Agent Retrieval Bench](https://arxiv.org/abs/2607.24882) (code MIT): 427 mẫu, 25 repo, 6 ngôn ngữ, mức file; không họ retrieval nào thắng tuyệt đối, RepoMap tốt nhất ở chỉ số theo ngân sách 8k token. Không thấy công bố embedding tính sẵn `[trang]`.
- TypeScript: một bảng trong paper SpIDER cho recall@20 của TS là 0.29, JS là 0.52 `[snippet]`. Hai tập repo khác nhau nên chưa thể kết luận do ngôn ngữ.

**Kết quả chưa khớp nhau (khác setup, nên chưa phải mâu thuẫn trực tiếp):**

| Nghiên cứu | Setup | Nhận định |
|---|---|---|
| [SpIDER](https://arxiv.org/html/2512.16956) | Dense retrieval + LLM chọn node lân cận | Cấu trúc đồ thị giúp `[trang]` |
| [Pre-registered, model nhỏ](https://arxiv.org/abs/2610.33958) | Agent Qwen3/Gemma có thêm tool | Embedding index tạo ra phần cải thiện, code graph thì không `[trang]` |
| [Small Agents + Semantic Search](https://arxiv.org/abs/2610.05099) | Model dưới 2B, `grep` so với semantic search | Semantic search tốt hơn; không thấy link code `[trang]` |

**Giả thuyết gap:** ở mức function, từng loại cạnh đồ thị đóng góp bao nhiêu khi LLM chọn node lân cận, theo ngôn ngữ và ngân sách token? (Agent Retrieval Bench so các họ retrieval ở mức file.) Điểm tựa từ tác giả: SpIDER mới báo cáo cạnh `invokes` trên SWE-PolyBench, và nêu việc thử các loại cạnh trên SWE-bench Verified và Multi-SWE-bench là future work `[trang]`. Đây là khoảng trống **hẹp**.

- **Bước 1, tái lập baseline (D1):** chạy đường API của SpIDER (điểm embedding tính sẵn) trên khoảng 50 instance của một subset SWE-PolyBench; so dense retrieval không dùng cạnh, `contains`, `invokes`; đo Recall@K, Acc@K, token.
- **Bước 2, kiểm tra gap:** chạy `invokes` trên một phần SWE-bench Verified hoặc Multi-SWE-bench. Chưa kiểm tra SpIDER-Bench có sẵn cạnh `invokes` cho các phần này không; nếu không thì phải tự dựng.
- **Kill criterion đề xuất:** chênh lệch nằm trong dao động giữa các lần chạy; hoặc pipeline không chạy được trên máy không GPU; hoặc SpIDER bản mới, nghiên cứu pre-registered hay Agent Retrieval Bench đã làm đúng ablation này.
- **D4:** chấm bằng cách so với patch gốc, không chạy test, nên vấn đề test yếu của SWE-bench nêu ở [09](09-khao-sat-2026-12-11.md) không áp dụng trực tiếp.

## B. Repository QA (nhánh 5)

- [SWE-QA](https://github.com/peng-weihan/SWE-QA-Bench) (Apache-2.0), [paper](https://arxiv.org/abs/2509.14635): bản v2 có 720 câu hỏi trên 15 repo Python (bản v1: 576 câu, 11 repo). Không cần chạy test. README yêu cầu OpenAI API, thêm Voyage AI cho các phương pháp RAG `[trang]`.
- [Deep Agentic Search](https://arxiv.org/html/2608.01507) trên SWE-QA: semantic search pass 65.2%, deep agentic 46.2%; tổng chi phí API khoảng 1.591 USD; không công bố code. Future work: so sánh cùng lượng compute, hybrid router, ngôn ngữ ngoài Python `[trang]`.
- [RepoProbe](https://github.com/Tencent-Hunyuan/RepoProbe): 500 câu, 50 repo, 15 ngôn ngữ; chấm bằng LLM judge theo checklist; agent chạy trong Docker; điểm tổng cao nhất 62.7 `[trang]`.
- **Cách chấm:** SWE-QA dùng LLM judge, có đánh giá của người nhưng không thấy báo cáo độ đồng thuận. Deep Agentic có kiểm định judge của họ trên SWE-QA (800 câu trả lời, kappa 0.74, r 0.83) `[trang]`. Vì vậy kiểm định judge là **bước phương pháp bắt buộc**, tự nó chưa chắc là đóng góp mới.
- **Giả thuyết gap:** khi ép cùng ngân sách token, direct, `grep` agent và semantic search khác nhau thế nào theo loại câu hỏi (What/Why/Where/How)?
- **Cheap experiment:** 3 repo (144 câu), 3 phương pháp; 2 người chấm tay khoảng 50 câu trả lời để so với judge.
- **Kill criterion đề xuất:** judge lệch người chấm đến mức không tin được; hoặc chênh lệch giữa các phương pháp nằm trong dao động giữa các lần chạy; hoặc chi phí ngoại suy vượt ngân sách; hoặc công trình đã có (Deep Agentic, hay "Is Grep all you need?" mới thấy tên `[snippet]`) đã so cùng ngân sách theo loại câu hỏi. Deep Agentic so semantic search với deep agentic, không phải với `grep` agent đơn.

## E. Dự đoán output và call chain (nhánh 10)

- [RepoReasoner](https://github.com/DeepSoftwareAnalytics/RepoReasoner), [paper](https://arxiv.org/abs/2607.25996): 858 mẫu dự đoán output và 169 mẫu call chain, 14 repo Python; chấm exact match và F1; phần chấm không cần chạy test. Pass@1 cao nhất 69.1% dù được cho đúng ngữ cảnh; call chain có precision cao nhưng recall thấp `[trang]`.
- **Vì sao đáng chú ý:** đo "hiểu" mà không cần LLM judge, khắc phục điểm yếu của B.
- **Rủi ro:** repo không có license, cần hỏi tác giả trước khi dùng lại data hay code `[trang]`. Thí nghiệm gốc dùng GPU; chạy bằng model API chưa kiểm tra.
- **Giả thuyết gap (`Needs investigation`):** thêm thông tin call graph có cải thiện recall của call chain không?
- **Cheap experiment:** khoảng 50 mẫu call chain, có và không có call graph tĩnh.
- **Kill criterion đề xuất:** không xin được quyền dùng; hoặc không dựng lại được cách chấm; hoặc đã có công trình làm đúng ablation này.
- [SWE-Flux](https://arxiv.org/abs/2609.28449) (nhánh 9, MIT) gần với E: 480 instance, model tốt nhất đạt 37%, nhưng sinh câu trả lời cần Docker với image x86_64 `[trang]`.

## F. Tái dựng commit history (nhánh 12)

- [AtomicCommitBench](https://github.com/mathieu0905/AtomicCommit) (MIT), [paper](https://arxiv.org/abs/2607.03332): 800 episode từ 10 project Python; chấm khách quan; chỉ một chỉ số (TCR, trên 151 episode) cần chạy test; không thấy yêu cầu Docker/GPU. Chất lượng nhóm thay đổi (ARI) chỉ đạt 0.03–0.46 `[trang]`.
- **Tác giả nêu:** không có đáp án duy nhất cho "commit hợp lý", nên ARI chỉ so sánh tương đối `[trang]`.
- **Giả thuyết gap (`Needs investigation`):** thông tin quan hệ giữa các file/function có cải thiện việc nhóm thay đổi không? Tách commit rối là bài toán có từ trước; phần này **chưa khảo sát**.
- **Việc đầu tiên:** đọc tài liệu về tách commit rối (commit untangling), trước mọi thí nghiệm.
- **Cheap experiment:** khoảng 50 episode, so chỉ đưa diff với diff kèm quan hệ phụ thuộc; đo ARI.
- **Kill criterion đề xuất:** công trình về tách commit đã làm; hoặc chênh lệch nằm trong dao động giữa các lần chạy.

## C. Sinh tài liệu repository (nhánh 6)

- [CodeWiki](https://github.com/FSoft-AI4Code/CodeWiki) (MIT), [paper](https://arxiv.org/abs/2510.24428): benchmark 7 repo, 7 ngôn ngữ. README ghi một lần build repo `svelte` tốn 21.48 USD `[trang]`.
- Điểm số trong paper (68.79%) và trong README hiện tại (82.23, bản 2.0) thuộc hai pipeline, không so được `[trang]`.
- Tác giả nêu: yếu với C/C++, rubric chưa được người kiểm đầy đủ, human study nhỏ `[trang]`.
- **Đánh giá:** khó đáp ứng D4 và dễ thành làm sản phẩm (D8). Có thể hợp làm sản phẩm Internship hơn là lõi Thesis; chưa xét kỹ.

## D. Change impact analysis (nhánh 11)

Toàn bộ mục này là `[snippet]`, phần lớn trên Java:

- [From Seed to Scope](https://aashishyadavally.github.io/assets/pdf/pub-icse2026-(2).pdf) (ICSE 2026).
- [Alexandria](https://arxiv.org/pdf/2607.23355), [CONSTANTINOPLE](https://arxiv.org/pdf/2611.10958): dataset impact set.
- [CAPRESE](https://arxiv.org/pdf/2611.14937): JavaScript, mức function, dựa trên lịch sử co-change.

## Đề xuất của agent

Shortlist đề xuất: **A, B, F**, và **E** nếu xin được quyền dùng. Thử **A** trước (có code, data và đường chạy qua API rõ nhất), kèm **F** làm phương án thứ hai (license MIT, chấm khách quan, không thấy yêu cầu Docker/GPU, ARI còn thấp). Người dùng chưa phê duyệt.
