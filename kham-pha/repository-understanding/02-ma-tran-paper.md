# Ma trận paper (Research Matrix)

[← Tổng quan khám phá](00-tom-tat.md) · [← Trang chính](../../RESEARCH_CONTEXT.md)

> **Phạm vi:** giai đoạn DISCOVER, domain Repository Understanding. Truy cập tất cả nguồn ngày **2026-12-11**.
> **Cách xác minh:** metadata (tên, tác giả, ngày, comment về venue) lấy từ arXiv API; venue ACL lấy từ ACL Anthology; license và hoạt động repo lấy từ GitHub API. Nội dung đọc từ bản HTML/PDF đầy đủ của paper, hỏi riêng phần Method, Experiments, Ablation, Limitations, và yêu cầu trích số liệu kèm số bảng/mục.
> **Lưu ý về công cụ đọc:** bản HTML được tóm tắt qua một model trung gian. Số liệu dưới đây đã được yêu cầu trích nguyên văn kèm vị trí, nhưng **trước khi đưa vào báo cáo chính thức phải mở lại bảng gốc để đối chiếu**. Mọi số liệu ở đây là **số liệu công bố trong paper**, nhóm chưa tự chạy lại.

## Quy ước

- **Mức đọc:** `Đọc sâu` = đã đọc method, experiments, limitations từ full text. `Đọc một phần` = có full text nhưng bị cắt hoặc chỉ đọc vài mục. `Chỉ metadata` = mới xác minh paper tồn tại và đọc abstract hoặc snippet tìm kiếm.
- **Venue:** ghi đúng trạng thái đã xác minh. "Preprint" nghĩa là chưa thấy bằng chứng được bình duyệt. "Under review"/"Submitted" theo comment của tác giả trên arXiv.
- Nhãn `[Suy luận]` đánh dấu nhận xét của người khảo sát, không phải nội dung paper.
- **Trường Follow-up:** paper nào không có dòng Follow-up nghĩa là **chưa tìm thấy công trình tiếp nối** trong đợt này. Chưa chạy citation graph (Semantic Scholar) nên điều đó không có nghĩa là không có. Đa số paper ở đây mới công bố 2026.
- Mã nhánh: **A** Exploration · **B** Context Retrieval · **C** Dependency · **D** Comprehension/QA · **E** Change Impact · **F** Architecture & Evolution.

## Bảng tra nhanh

| ID | Paper | Năm | Venue (đã xác minh) | Nhánh | Mức đọc | Artifact |
|---|---|---|---|---|---|---|
| P01 | Agent Retrieval Bench (ARB) | 2026 | Preprint | B, A, E | Đọc sâu | Code MIT + dataset HF |
| P02 | RepoGraph | 2024/2025 | ICLR 2025 | C, B | Đọc sâu | Code Apache-2.0 |
| P03 | Aider RepoMap | — | Tài liệu + source code tool | A, B | Đọc source | Apache-2.0 |
| P04 | Cost-Effective Repository Exploration (IssueLoc-Bench) | 2026 | Preprint (có DOI ACM, chưa rõ venue) | A, B | Đọc sâu | Code MIT |
| P05 | SWE-QA | 2025/2026 | Findings of ACL 2026 | D | Đọc sâu | Code Apache-2.0, dataset HF Apache-2.0 |
| P06 | RepoProbe | 2026 | ASE 2026 (accepted, theo arXiv comment) | D | Đọc sâu | Code Apache-2.0, data CC BY 4.0 |
| P07 | SWE-QA-Pro | 2026 | ACL 2026 (theo README repo; chưa đối chiếu Anthology) | D | Đọc sâu | Code MIT |
| P08 | DependEval | 2025 | Findings of ACL 2025 | C, D | Đọc một phần (PDF: task, metric, thống kê) | Code + data GitHub (license chưa xác định) |
| P09 | StackRepoQA (Beyond Code Snippets) | 2026 | Preprint | D, C | Đọc sâu | Zenodo |
| P10 | RepoShapley | 2026 | Findings of ACL 2026 | B | Đọc sâu (PDF) | Code Apache-2.0 |
| P11 | CODEFILTER | 2025 | Preprint | B | Đọc sâu | Không thấy link code |
| P12 | FeatLens | 2026 | Preprint, "under review" | C, B | Đọc sâu | Nhắc replication package, không có URL |
| P13 | When Retrieval Hurts Code Completion (stale context) | 2026 | Submitted to IST (Elsevier) | F | Đọc sâu | Chưa có URL công khai |
| P14 | AOCI | 2026 | Preprint | F, D, A | Đọc sâu | Zenodo |
| P15 | Deep Agentic Search for Repo-level Code QA | 2026 | Under review (journal) | A, D | Đọc sâu | Chưa xác nhận |
| P16 | LocAgent | 2025 | ACL 2025 (long) | A, C | Chỉ metadata + snippet | Code Apache-2.0 |
| P17 | Exploration Structure for Multi-File Change Localization | 2026 | Preprint | A, E | Đọc sâu | Nhắc replication package, không có URL |
| P18 | Practical Code RAG at Scale (task-aware design choices) | 2025 | Preprint | B | Đọc sâu | Không thấy code |
| P19 | Skip the Compressor | 2026 | Preprint | B, A | Đọc sâu | Hứa phát hành |
| P20 | DeepRepoQA | 2026 | Preprint | D, A | Đọc sâu | Code Apache-2.0 + Zenodo |
| P21 | RepoEviAgent / RepoEviQA | 2026 | Preprint | D | Đọc sâu | Không thấy link |
| P22 | TDAD | 2026 | Submitted to AIWare 2026 | E | Đọc sâu | Code (paper nói MIT; GitHub API không nhận diện license) |
| P23 | Code Isn't Memory | 2026 | Preprint | A, F | Đọc sâu | Code MIT (một phần) |
| P24 | Revision-Consistent Code Context | 2026 | Preprint | F | Đọc sâu | Code MIT |
| P25 | Does the Agent's Map Match the Territory? | 2026 | Submitted to EMSE | F | Đọc sâu (65% văn bản) | Nhắc replication package |
| P26 | SemRef (LLM refinement of architecture recovery) | 2026 | ICSE 2026 (theo arXiv comment) | F | Đọc sâu | Zenodo + website |
| P27 | ArchAgent | 2026 | ICASSP 2026 (theo arXiv comment) | F | Đọc sâu | Benchmark CC0-1.0 |

Các paper chỉ xác minh metadata, chưa đọc: xem [cuối file](#các-paper-mới-xác-minh-metadata-chưa-đọc).

---

## Nhánh B: Repository Context Retrieval

### P01. Agent Retrieval Bench: Evaluating Repository Context Retrieval for Coding Agents

| Field | Nội dung |
|---|---|
| Bibliographic | Bowen Qin, Yi Xie. arXiv [2607.24882](https://arxiv.org/abs/2607.24882) v1, 2026-07-27. Preprint, không có venue. |
| Problem | Giai đoạn *context acquisition* trước khi sinh patch: agent nên đọc file nào tiếp theo. Relevance được định nghĩa theo **bước tiếp theo của workflow**, không theo độ giống văn bản giữa query và file (Sec. 1, 3). |
| Motivation | Benchmark semantic code search thông thường dùng relevance kiểu tương đồng; trong workflow thật, file cần đọc có thể là implementation gốc trong khi trace chỉ lộ ra test. |
| Approach | Benchmark gồm 4 task dương: `code2test` (tìm test liên quan), `comment2context` (file bổ sung ngoài file đang review), `trace2code` (file gây lỗi từ failure output), `edit2ripple` (file khác bị ảnh hưởng bởi một thay đổi). Thêm track **selective retrieval**: 50 mẫu no-gold tự nhiên và 32 mẫu counterfactual (sai repository), mong đợi retriever từ chối (Sec. 4). |
| Dataset | 427 mẫu (345 dương), 25 repository, 6 ngôn ngữ (13 Python, 3 Go, 3 Rust, 3 TS, 2 Java, 1 JS). Corpus snapshot tại base commit; 271 snapshot được dùng (Table 2, Sec. 5.1). |
| Baseline | Lexical (TF-IDF có path, tác giả nhấn mạnh **không phải BM25 chuẩn**), BM25, RepoMap kiểu Aider, embedding (Qwen3-Embedding-4B/8B, jina-code-embeddings-0.5b, pplx-embed-v1-4b, nomic-embed-code), RRF (Qwen3-8B + RepoMap). Track agent có log: GPT-5.4-mini, Codex CLI GPT-5.4/5.5 (Sec. 8). |
| Metrics | Recall@k, MRR, **BCY@B** (Budgeted Context Yield: tỉ lệ gold file lọt vào ngân sách token B khi đóng gói file theo thứ hạng; B = 4k/8k/16k/32k, chính là 8k), PES@k, **selective success@20** (từ chối đúng ở mẫu no-gold, hoặc có gold trong top-20 ở mẫu được chấp nhận) (Sec. 3). |
| Main results | Table 4: MRR cao nhất Qwen3-4B 0.2379; R@20 cao nhất Qwen3-8B 0.7029; BCY@8k cao nhất RepoMap 0.3788; BM25 thấp nhất mọi metric (MRR 0.1520, R@20 0.4452, BCY@8k 0.2051). Table 6: **mỗi task có phương pháp thắng khác nhau** (code2test: Qwen3-4B; comment2context: jina; trace2code: RepoMap; edit2ripple: pplx). Table 5: xếp hạng đổi khi tính macro theo repository. |
| Kết quả âm | Selective retrieval (Table 19): theo protocol chỉ dùng no-gold tự nhiên, ngưỡng điểm làm **giảm** selective success (lexical 0.499→0.294, jina 0.489→0.334, BM25 0.463→0.220). README: "Raw retrieval confidence is not yet a reliable repository-independent abstention signal." |
| Limitations | Sec. 11: phân bố repo lệch (Gin 25.5% mẫu dương, 4 repo lớn nhất 58.8%); chỉ file-level (51.8% gold file > 500 dòng, evidence trung vị 4.7% file); không đo patch/end-to-end; corpus cố định tại base commit; gold có thể thiếu file hữu ích; kết quả theo loại relevance bị trộn với thành phần task; seed pilot chạy 1 lần. |
| GitHub | [eyuansu62/agent-retrieval-bench](https://github.com/eyuansu62/agent-retrieval-bench) (MIT, push gần nhất 2026-10-27). Dataset [HF eyuansu71/agent_retrieval_bench](https://huggingface.co/datasets/eyuansu71/agent_retrieval_bench) (license "other", có `DATA_LICENSE.md`). |
| Reproducibility | README có lệnh `arb download-benchmark`, `arb eval-baseline` cho lexical/BM25; embedding là extra tùy chọn. Ngày 2026-10-22 repo sửa RepoMap thành deterministic và **ghi rõ điểm RepoMap đã công bố có trước bản sửa, chạy lại có thể khác**. Chi phí GPU cho embedding trên corpus 7.9M chunk: `Unknown`. |
| Follow-up | Chưa tìm thấy paper trích dẫn (paper mới 4 tháng). Repo có "community results" (Oko). |
| Open Questions | Chiến lược retrieval nên chọn theo task thế nào? Tín hiệu nào thay thế được raw score để từ chối? Retrieval miss có thật sự làm hỏng patch không? |

### P18. Practical Code RAG at Scale: Task-Aware Retrieval Design Choices under Compute Budgets

| Field | Nội dung |
|---|---|
| Bibliographic | Timur Galimzyanov et al. (JetBrains Research). arXiv [2510.20609](https://arxiv.org/abs/2510.20609) v1, 2025-10-23. Preprint. |
| Problem | Lựa chọn chunking, scorer, budget cho code RAG theo từng task, dưới ràng buộc compute. |
| Approach | Khảo sát có kiểm soát: chunker (whole file, cửa sổ 8–128 dòng, splitter theo cú pháp), splitter (line/word/BPE), scorer (IoU, BM25, E5, Voyager-3, DraCo, path distance). |
| Dataset | Long Code Arena: code completion (Kotlin, Python, EM) và bug localization (Java, Kotlin, Python, NDCG). |
| Main results | **Phương pháp tốt nhất khác nhau theo task**: code completion (PL→PL) thì BM25 + word split tốt nhất, hơn dense khoảng 10 điểm EM khi context > 2k token (Sec. 4.1.1); bug localization (NL→PL) thì Voyager-3-code tốt nhất (NDCG 0.717 so với BM25 0.574, Table 1). BM25 nhanh hơn dense hàng chục đến hàng trăm lần (Table 1–2). |
| Limitations | Chỉ hai task; một model sinh nhỏ (DeepSeek-Coder-1.3B); tìm kiếm theo giai đoạn thay vì grid; không thấy code phát hành; số liệu timing giữa Table 1 và 2 không khớp. |
| Reproducibility | Paper only (dữ liệu LCA công khai nhưng không thấy code của study). |
| Ý nghĩa | Bằng chứng độc lập với P01 rằng chiến lược retrieval tối ưu phụ thuộc loại task. |

### P19. Skip the Compressor: Coding Agents Fix More Issues When They Pick Whole Files

| Field | Nội dung |
|---|---|
| Bibliographic | Xiaocong Yang et al. arXiv [2610.21073](https://arxiv.org/abs/2610.21073) v1, 2026-10-15. Preprint. |
| Problem | Ở cùng token budget, cách nén repository nào giúp giải được nhiều issue nhất? |
| Approach | CQ2-CARE: model tự nêu file cần sửa hai lần độc lập, giữ giao của hai lần, đưa nguyên văn cả file, thêm đoạn evidence tìm bằng grep. So với 3 compressor (LLMLingua-2, LongLLMLingua, LongCodeZip), 3 retriever (chunk BM25, CodeRankEmbed, file BM25), 2 method có huấn luyện (SWE-Pruner, SweRank), oracle gold file. |
| Dataset | 300 issue SWE-rebench (Python), mỗi repo một issue. Model GPT-5.6 và Claude Opus 5. |
| Main results | Table 1 (resolved %): CQ2-CARE 43.7/46.7; retriever tốt nhất 34.3/34.0; SweRank 43.0/45.0; oracle 49.3/46.3; không source 8.7/13.0. **Context của chunk BM25 và dense không chứa file cần sửa nào ở 26.2% và 27.5% issue** (Table 2). Compressor thay đổi văn bản làm patch không apply được. |
| Limitations | Một lần gọi patch, không phải agent nhiều lượt; lấy mẫu patch lần hai đảo 8.7–18.9% kết quả; một số baseline thêm sau, không pre-register; chi phí API khoảng $830 + $1,438. |
| Reproducibility | Code hứa phát hành; chi phí cao so với sinh viên. |

### P11. Impact-driven Context Filtering for Cross-file Code Completion (CODEFILTER)

| Field | Nội dung |
|---|---|
| Bibliographic | Yanzhou Li, Shangqing Liu, Kangjie Chen, Tianwei Zhang, Yang Liu. arXiv [2508.05970](https://arxiv.org/abs/2508.05970) v1, 2025-08-08. Preprint. |
| Problem | Retrieved chunk có thể giúp, trung tính hoặc gây hại cho code completion. |
| Approach | Nhãn theo thay đổi tương đối log-likelihood của đáp án khi thêm chunk: positive > 10%, negative < −5%, còn lại neutral (Sec. 3.2). Huấn luyện model sinh token điều khiển `<EC>/<MC>` (đủ context/cần thêm) và `<pos>/<neg>/<neu>`. |
| Dataset | Huấn luyện ~43k instance từ ~6k repo Python (The Stack); đánh giá RepoEval và CrossCodeLongEval. |
| Main results | Trên top-10 chunk của RepoEval-API, khoảng 15% positive, 5.6% negative, ~79% neutral; chunk negative xuất hiện ở 19.81% instance (Sec. 3.2). Bỏ chunk negative nâng EM 47.27→49.96 (StarCoderBase-3B). CODEFILTER 47.27→50.59, cắt ~80% context. |
| Limitations | Chỉ Python; chủ yếu metric tham chiếu; chưa thử cho generation/repair/QA; thời gian suy luận +23–51%. Huấn luyện 4×A100. |
| Reproducibility | Paper only (không thấy link code). |
| Follow-up | Là baseline trong RepoShapley (P10); số liệu tái hiện trong P10 khác số gốc. |

### P10. RepoShapley: Shapley-Enhanced Context Filtering for Repository-Level Code Completion

| Field | Nội dung |
|---|---|
| Bibliographic | Yu Huo, Kun Zeng, Siyu Zhang, Yuquan Lu, Cheng Yang, Yifu Guo, Xiaoying Tang. *Findings of ACL 2026*, tr. 10390–10412. [Anthology](https://aclanthology.org/2026.findings-acl.505/). |
| Problem | Giá trị của chunk **phụ thuộc tương tác**: có chunk chỉ hữu ích khi đi cùng chunk bổ trợ (interface + implementation), có chunk tưởng liên quan nhưng gây hại khi mâu thuẫn với chunk khác (Sec. 3.2). |
| Approach | ChunkShapley (offline): (a) đo hiệu ứng từng chunk bằng teacher-forced log-likelihood; (b) surrogate game logistic mô phỏng bão hòa và xung đột; (c) tính Shapley chính xác trên 2^K tập con của surrogate (K=10); (d) hậu kiểm có giới hạn với generator. Sau đó distill quyết định `<KEEP>/<DROP>` và trigger `<NEED>/<DONE>` vào một model (Sec. 3.3). |
| Dataset | 50k instance từ 7.5k repo Python; đánh giá RepoEval, CrossCodeEval, CrossCodeLongEval. |
| Baseline | No-Retrieve, Full-Retrieve, RepoFormer, CODEFILTER. |
| Main results | Table 1, StarCoderBase-7B, RepoEval-API EM: Full 50.38, RepoFormer 51.31, CODEFILTER 53.62, RepoShapley 58.79. Latency 1053 ms/req (CODEFILTER 947). Hình 4: trên RepoEval-API, 7% chunk điểm cao bị bỏ và 24% chunk được giữ đến từ đuôi điểm thấp. Ablation: thay coalition bằng đo từng chunk riêng làm giảm kết quả. |
| Limitations | Tác giả tự nêu: surrogate dựng từ đo từng chunk nên có thể bỏ sót tương tác bậc cao; 2^K tăng theo hàm mũ; granularity chunk cố định; gắn với greedy decoding và ES/EM; chi phí offline lớn. Huấn luyện 8×H100. |
| GitHub | [yuhuo03/RepoShapley](https://github.com/yuhuo03/RepoShapley) (Apache-2.0, 1 star). |
| Reproducibility | Code available but expensive (huấn luyện trên H100). |
| Quan sát | Số liệu CODEFILTER trong Table 1 của RepoShapley (StarCoderBase-3B API EM 51.97) **khác** số trong paper CODEFILTER (50.59). Có thể do cài đặt lại trên dữ liệu khác; paper không giải thích. |
| Open Questions | Tương tác giữa các context có quan trọng ngoài code completion (QA, localization, repair) không? |

### P02. RepoGraph: Enhancing AI Software Engineering with Repository-level Code Graph

| Field | Nội dung |
|---|---|
| Bibliographic | Siru Ouyang et al. arXiv [2410.14684](https://arxiv.org/abs/2410.14684) v2. **ICLR 2025**. |
| Problem | Cung cấp cấu trúc repository cho các framework sửa issue. |
| Approach | Node là **dòng code** có định nghĩa hoặc tham chiếu (tree-sitter), cạnh `invoke` và `contain`, lọc bỏ builtin và thư viện ngoài. Truy xuất ego-graph k-hop quanh một search term, chèn dạng phẳng hoặc tóm tắt bằng LLM; agent framework có thêm action `search_repograph` (Sec. 3). Trung bình 1,419 node và 26,392 cạnh mỗi repo (Table 4). |
| Dataset | SWE-bench Lite (300), CrossCodeEval Python (2,665). |
| Main results | Table 2: Agentless (GPT-4o) 27.33→29.67; SWE-agent 18.33→20.33; AutoCodeRover 19.00→21.33. CrossCodeEval GPT-4o code EM 10.5→28.7. |
| Kết quả âm | Table 4: **2-hop dạng phẳng đạt 26.00, thấp hơn baseline 27.33** với ~10.5k token. Context nhiều hơn làm kết quả kém đi. |
| Limitations | Chỉ Python; chỉ Lite; mức tăng 2–3 điểm trên 300 mẫu, không có kiểm định thống kê; không báo cáo chi phí dựng graph; không cập nhật tăng dần. Phân tích lỗi: "contextual misalignment" phổ biến nhất. |
| GitHub | [ozyyshr/RepoGraph](https://github.com/ozyyshr/RepoGraph) (Apache-2.0; push cuối 2025-04-01). |
| Reproducibility | Partially reproducible: chạy trên SWE-bench cần Docker và API GPT-4o. |
| Follow-up | Là baseline trong FeatLens (P12); RepoGraph được StackRepoQA (P09) dùng ý tưởng tương tự (Graph-RAG). |

### P03. Aider RepoMap (công cụ, không phải paper)

| Field | Nội dung |
|---|---|
| Nguồn | [Tài liệu](https://aider.chat/docs/repomap.html), source [aider/repomap.py](https://github.com/Aider-AI/aider/blob/main/aider/repomap.py) (Apache-2.0). |
| Cơ chế (đọc từ source) | Dùng tree-sitter (qua `grep_ast`) để rút tag định nghĩa/tham chiếu. Graph có node là file, cạnh nối file tham chiếu tới file định nghĩa một identifier, có trọng số (tăng ×10 cho identifier được nhắc trong chat, giảm ×0.1 cho tên private, ×50 cho tham chiếu từ file đang trong chat). Xếp hạng bằng `networkx.pagerank` có personalization theo file đang chat hoặc được nhắc. Tìm nhị phân số tag để vừa `max_map_tokens` (tài liệu: mặc định 1k token; nhân 8 khi chưa có file nào trong chat). Cache tag theo mtime của file, tức là cập nhật tăng dần ở mức file. |
| Khác semantic retrieval | Không dùng embedding. Xếp hạng theo cấu trúc tham chiếu và ngữ cảnh hội thoại, không theo độ giống ngữ nghĩa với câu hỏi. |
| Bằng chứng định lượng | Trong ARB (P01), RepoMap có BCY@8k cao nhất (0.3788) và thắng task `trace2code`. |
| Reproducibility | Fully reproducible ở mức công cụ (CPU, không cần API để dựng map). |

---

## Nhánh A: Repository Exploration

### P04. Cost-Effective Repository Exploration for Agentic Issue Localization

| Field | Nội dung |
|---|---|
| Bibliographic | Mohammad Nour Al Awad, Sergey Ivanov. arXiv [2608.29675](https://arxiv.org/abs/2608.29675) v1, 2026-08-30. Paper có DOI 10.1145/3843282.3844422 nhưng **chưa xác định venue**. |
| Problem | Với cùng giao diện chỉ đọc, explorer model nào cho trade-off chất lượng/chi phí tốt nhất khi định vị file từ issue? |
| Approach | Runner kiểu mini-SWE-agent, chỉ được dùng `ls, find, grep, cat, nl, sed -n`, timeout 600s. Output là danh sách file có thứ tự. |
| Dataset | Hai nhánh: 499 instance lấy từ SWE-bench Verified (12 repo, trung bình 1.24 gold file) và 500 instance từ 153 repo ngẫu nhiên (trung bình 2.27 gold file) (Table 1). |
| Baseline | 5 model chạy local qua vLLM trên 4×RTX 6000 Ada: GLM-4.7-Flash, Gemma-4-E4B, Qwen3-30B-A3B, Qwen3-Coder-30B-A3B, Qwen3-4B. |
| Metrics | Hit@1/3/5, MRR, Recall@3, macro F1, exact match; thời gian, token, số bước. |
| Main results | Table 2 (SWE): GLM Hit@3 0.7756, F1 0.6965, 233k token; Qwen3-4B Hit@3 0.6453, 15k token. Table 5: model rẻ hơn giữ 78–94% Hit@3, giảm 84–95% token. Khi bootstrap theo cụm repository, nhiều khác biệt chất lượng trên nhánh SWE **không còn rõ ràng** (chỉ 12 repo). |
| Limitations | Gold là footprint lịch sử của commit, không phải tập file nhân quả tối thiểu; có thể nhiễm dữ liệu huấn luyện; chạy một lần; không đo repair. |
| GitHub | [mohammad-nour-alawad/IssueLoc-bench](https://github.com/mohammad-nour-alawad/IssueLoc-bench) (MIT, 0 star, một lần push 2026-07-24). README có lệnh build dataset, chạy agent, export thống kê; cần endpoint LLM tương thích OpenAI. |
| Reproducibility | Code available but expensive nếu tự host model 30B; có thể rẻ hơn với Qwen3-4B hoặc API. |
| Follow-up | Cùng tác giả: Loc2Repair ([2606.30963](https://arxiv.org/abs/2606.30963), GeCoIn 2026 workshop) đo ảnh hưởng của localization tới repair. |

### P17. Exploration Structure in LLM Agents for Multi-File Change Localization

| Field | Nội dung |
|---|---|
| Bibliographic | Akeela Darryl Fattha et al. arXiv [2606.11976](https://arxiv.org/abs/2606.11976) v2, 2026-06-10. Preprint. |
| Problem | Thành phần nào của cấu trúc exploration quan trọng khi định vị **nhiều file** cần sửa, với model nhỏ? |
| Motivation | 85.6% trong 731 instance SWE-bench Pro sửa từ 2 file trở lên, so với 14.2% ở SWE-bench Verified (Sec. IV-B). |
| Dataset | 105 issue từ Ansible, Open Library, qutebrowser (SWE-bench Pro); 83/105 có ≥ 2 gold file; 18% gold file không phải Python. |
| Baseline | LLM không truy cập repo; RLM có REPL; các biến thể coordinator và domain agent; Codex CLI; Agentless, CoSIL, LocAgent, RRL; BM25, VSM, learning-to-rank. |
| Main results | Table V (pooled F1): LLM không repo (Haiku) 0.199; Agentless 0.395; LocAgent top-3 0.586; RLM Haiku 0.598; coordinator 0.695; Codex 0.751. **Phần lớn lợi ích đến từ việc cho model khám phá nhiều lượt** (REPL nâng 0.199→0.677); thêm công cụ repo +0.019 (không ý nghĩa); bắt buộc tham vấn multi-agent không giúp. |
| Phát hiện cho nhánh E | Thay đổi tài liệu đi kèm (documentation co-evolution) bị bỏ sót: Ansible, recall tài liệu 29% so với code 71% (coordinator); Agentless, CoSIL, RRL, LocAgent đạt 0% tài liệu (Table XIII). File mới: tốt nhất đoán đúng 30% đường dẫn file nguồn mới; các localizer dựa trên ranking không thể đề xuất file chưa tồn tại. LLM không truy cập repo bịa 36% đường dẫn. |
| Limitations | 105 issue, 3 repo Python; một họ model; nhiều biến thể chạy một lần; token budget không cân bằng giữa các biến thể. |
| Reproducibility | Nhắc replication package nhưng không thấy URL: `Needs investigation`. |

### P15. Deep Agentic Search for Repository-Level Code Question Answering: An Empirical Study

| Field | Nội dung |
|---|---|
| Bibliographic | Amirkia Rafiei Oskooei et al. arXiv [2608.01507](https://arxiv.org/abs/2608.01507) v1, 2026-08-02. "Under review at a journal". |
| Problem | So sánh semantic search (ReAct + vector index dựng trước) với deep agentic search (orchestrator lập kế hoạch + sub-agent, dùng grep/ls/glob/read). |
| Dataset | SWE-QA: 15 repo × 48 câu = 720 câu (12 repo SWE-bench + 3 SWE-bench-Live). |
| Models | Gemini 2.5 Flash, Gemini 2.5 Pro, Gemini 3 Flash, Qwen3-235B. Judge Claude Sonnet 4.6 (κ = 0.74 so với người trên 800 câu). |
| Main results | Pass gộp: Semantic 65.2% so với Deep 46.2%; Gemini 3 Flash 89.3% so với 39.7%. Deep chỉ thắng 1/15 repo (django). Lợi thế của Semantic giảm khi repo lớn hơn (ρ = −0.69) nhưng không đảo chiều. Chi phí mỗi câu đúng: $0.32 so với $0.74. |
| Failure | 1,621 lỗi. **Handoff (đứt gãy phối hợp giữa orchestrator và sub-agent) chiếm 41.8% lỗi của Deep; 91% trong số đó vẫn cho câu trả lời trôi chảy, tự tin** (Sec. 6.4). Retrieval miss chiếm 53.6% lỗi của Semantic. Vòng lặp không kết thúc 13.5% (Deep). |
| Limitations | Một benchmark, Python; mỗi paradigm một harness; snapshot cố định có lợi cho indexing; không có baseline cân bằng compute. Tác giả gợi ý router lai là hướng tiếp theo. |
| Reproducibility | Chưa xác nhận code/trace được phát hành: `Needs investigation`. |

### P23. Code Isn't Memory: A Structural Codebase Index Inside a Coding Agent

| Field | Nội dung |
|---|---|
| Bibliographic | Ishaan Bhola et al. (SuperAGI). arXiv [2606.22417](https://arxiv.org/abs/2606.22417) v1, 2026-06-21. Preprint. |
| Approach | Index gồm vector, graph (định nghĩa và call edge qua tree-sitter), BM25; cập nhật tăng dần bằng Merkle-tree diff. Agent có hai tool `codebase_search` và `codebase_graph`. |
| Dataset | 91 instance (SWE-PolyBench Verified + SWE-bench Pro; 34 Go, 20 Java, 37 Python), 3 seed, Claude Opus 4.7. |
| Main results | Cùng harness bật/tắt index: resolve 50.4% so với 41.9% (+7.9 điểm, p = 0.003); acc@5 localization 84.5 so với 44.3. So với OpenCode: +6.0 điểm, p = 0.087 (không ý nghĩa). |
| Limitations | Một model; mẫu nhỏ; tác giả là người làm sản phẩm (xung đột lợi ích); **incremental update không được kiểm tra** trong thí nghiệm ("not load-bearing", §3.2); staleness chỉ mô tả định tính. |
| GitHub | [TransformerOptimus/supercoder-eval](https://github.com/TransformerOptimus/supercoder-eval) (MIT); patch, trace và prompt không phát hành. |
| Reproducibility | Partially reproducible, chi phí cao (Claude Opus). |

### P16. LocAgent: Graph-Guided LLM Agents for Code Localization

| Field | Nội dung |
|---|---|
| Bibliographic | Zhaoling Chen et al. arXiv [2503.09089](https://arxiv.org/abs/2503.09089). **ACL 2025 (long)**, Anthology 2025.acl-long.426. |
| Approach (theo snippet, chưa đọc full) | Graph có hướng không đồng nhất (file, class, function; import, invoke, inherit), agent duyệt multi-hop. Loc-Bench 560 mẫu (242 bug, 150 feature, 29 security, 139 performance). |
| GitHub | [gersteinlab/LocAgent](https://github.com/gersteinlab/LocAgent) (Apache-2.0, 646 star). |
| Follow-up | Là baseline trong FeatLens (P12) và Exploration Structure (P17); được MM-IssueLoc dùng làm baseline. |
| Ghi chú | Trong P17, LocAgent cần thêm bước sửa tham số tool mới chạy ổn. Cần đọc full text. |

---

## Nhánh C: Dependency Understanding

### P12. FeatLens: Feature-Guided Dependency Retrieval for Repository-Level Code Generation

| Field | Nội dung |
|---|---|
| Bibliographic | Xutian Li et al. arXiv [2609.26480](https://arxiv.org/abs/2609.26480) v2 (2026-10-28). Comment: "under review". |
| Problem | Retrieval theo độ giống ngữ nghĩa bỏ sót helper không chia sẻ từ ngữ với yêu cầu; budget giới hạn khiến khó giữ dependency quan trọng. |
| Approach | Phân tích tĩnh (ENRE) lấy function/class/file/call/import; CodeT5 sinh mô tả; Leiden community detection gom file và function; LLM tóm tắt mỗi cụm thành "feature". Chọn top-3 feature làm hạt giống, mở rộng theo Call/Use/Contain/Define, chấm điểm, rồi personalized PageRank chọn Top-K (K = 15) (Sec. 3). |
| Dataset | DevEval (90 project, 1,430 task sinh code, 1,146 task retrieval), EvoCodeBench (5 project, 123 task, chỉ retrieval). Chỉ Python. |
| Baseline | No-context, BM25, UniXcoder, RepoGraph, RepoScope, LocAgent, CodexGraph, Oracle. |
| Metrics | DR@K (dependency recall), precision, F1, DIR (tỉ lệ gọi dependency), Pass@1. |
| Main results | DR@15: 0.527 (DevEval), 0.529 (Evo) so với UniXcoder 0.415, 0.355 (Table 2). **Nhưng Pass@1 trên DevEval (DeepSeek-V3.2): FeatLens 42.24, UniXcoder 41.40, Oracle 42.73; khác biệt với UniXcoder và RepoScope không có ý nghĩa thống kê** (Table 3). DIR: FeatLens ~53, Oracle ~77–81. |
| Failure | Boto `Table._put_item`: bước refinement loại interface cần thiết (giữ 15/42 node), code sinh ra dùng thuộc tính không tồn tại; BM25 và UniXcoder lại pass (Sec. 4.5). Trường hợp khó: runtime binding, quy ước framework ngầm, cấu hình ngoài. |
| Cost | Dựng index trung bình 269.4s và khoảng $0.21 mỗi task (DevEval). |
| Reproducibility | Paper nhắc replication package nhưng không có URL: Paper only / `Needs investigation`. |
| `[Suy luận]` | Recall dependency tăng rõ mà Pass@1 gần như không đổi, kể cả với Oracle. Pass@1 trên DevEval có thể không nhạy với chất lượng context, hoặc model không dùng được context đúng (DIR của Oracle chỉ khoảng 77–81%). |

### P08. DependEval: Benchmarking LLMs for Repository Dependency Understanding

| Field | Nội dung |
|---|---|
| Bibliographic | Junjia Du et al. *Findings of ACL 2025*, tr. 7150–7179. [Anthology](https://aclanthology.org/2025.findings-acl.373/). |
| Approach | Ba task (Sec. 3.4): **Dependency Recognition** (sắp xếp đúng chuỗi gọi giữa các file); **Repository Construction** (từ yêu cầu và mô tả file, sinh cấu trúc dependency); **Multi-file Editing** (thêm chức năng qua chuỗi file gọi nhau dài 2–4, sửa tại chỗ hoặc thêm file mới). Mẫu Multi-file Editing do GPT-4o sinh, người gán nhãn sửa (Sec. 3.4.3). |
| Dataset | 2,683 repository, 8 ngôn ngữ (C, C++, C#, Java, PHP, Python, JS, TS); 180 mẫu Dependency Recognition mỗi ngôn ngữ; tổng 403–455 mẫu mỗi ngôn ngữ (Table 2). |
| Metrics | Dependency Recognition: Exact Match Rate. Repository Construction: F1 node và cạnh của graph dependency, kết hợp 0.15/0.85. Multi-file Editing: **LLM judge** chấm 5 tiêu chí có trọng số (Sec. 4.3). |
| Main results (định tính, Sec. 4.4) | Model lớn hơn tốt hơn ở Dependency Recognition và Repository Construction; Multi-file Editing khó với mọi model; C# và Java khó hơn Python/JS. Số liệu chi tiết ở Table 3 (chưa trích). |
| GitHub | [ink7-sudo/DependEval](https://github.com/ink7-sudo/DependEval) (theo footnote của paper; GitHub API không nhận diện license; push cuối 2025-07-28). |
| Reproducibility | Partially reproducible: có code và data; Multi-file Editing cần LLM judge. |
| Mức đọc | Đọc task, dữ liệu, metric, kết quả định tính từ PDF. Chưa đọc limitations và Table 3 chi tiết. |
| `[Suy luận]` | Dependency Recognition dùng chuỗi file **đã cho sẵn**, nên đo khả năng sắp xếp quan hệ hơn là khả năng **tìm** dependency trong repo lớn. Khác với DR@K của FeatLens (P12). |

---

## Nhánh D: Repository Comprehension / QA

### P05. SWE-QA: Can Language Models Answer Repository-level Code Questions?

| Field | Nội dung |
|---|---|
| Bibliographic | Weihan Peng, Yuling Shi, Yuhang Wang, Xinyun Zhang, Beijun Shen, Xiaodong Gu. *Findings of ACL 2026*, tr. 8230–8245. arXiv [2509.14635](https://arxiv.org/abs/2509.14635) (v1 2025-09-18, v2 2026-04-26). |
| Problem | Benchmark code QA cũ chỉ ở mức snippet; chưa đo được khả năng trả lời câu hỏi cần hiểu cả repository. |
| Dataset construction | 77,100 issue từ 12 repo SWE-bench → 41,955 issue đủ dài → LLM rút 127,415 câu hỏi; hai người mã hóa mở 1,000 câu để dựng taxonomy hai mức, GPT-5 phân loại phần còn lại (Sec. 2.1). Câu hỏi được sinh theo template từ subgraph tree-sitter quanh một phần tử (Sec. 2.2). Đáp án tham chiếu do pipeline RAG (ngữ nghĩa + cấu trúc) + LLM mạnh sinh, có 4 chuyên gia hỗ trợ; hai chuyên gia trả lời độc lập, người thứ ba phân xử (Sec. 2.3–2.4). |
| Dataset | **720 câu, 15 repo Python** (12 SWE-bench + 3 SWE-Bench-Live), 48 câu mỗi repo; cân bằng What/Why/Where/How; 12 intention mức 2 (Table 1). **576 = 12 repo × 48 là phiên bản v1** (đây là con số SWE-QA-Pro P07 dùng). |
| Cross-file / multi-hop | Được định lượng: 77.6% câu cần kiến thức xuyên file; 90.9% có chuỗi suy luận sâu hơn 1; đáp án liên quan trung bình 8.71 function trên 3.19 file (Sec. 2.5). Không có điểm riêng cho từng loại này; chỉ phân tích theo intention. |
| Baseline | Direct; Sliding Window RAG và Function Chunking RAG (top-10); OpenHands; SWE-agent (tối đa 10 vòng); Tongyi Lingma, Cursor. Model: Kimi K2, Qwen3-Coder-30B/480B, GLM-4.6, Gemini 2.5 Pro, GPT-5.1. |
| Metrics | Judge Claude Sonnet 4.5, 5 chiều × 20 điểm = 100; chấm 5 lần, majority vote, ẩn danh, xáo thứ tự. Đánh giá người (3 kỹ sư, output GPT-5.1): tác giả nói xu hướng khớp nhưng **không có hệ số tương quan** (App. C.1, Table 7). |
| Main results | Table 3: direct 50.80–61.41; RAG (Kimi K2) 60.08–62.44; agent tốt nhất GPT-5.1 + OpenHands 70.79; Cursor 70.66. Agent tốn khoảng 100× token so với direct (Table 8). |
| Failure | Table 4: What thấp nhất (65.81), "architecture exploration" khó nhất (61.84). Table 5: repo SWE-Bench-Live trung bình 64.98 so với 68.59 của repo SWE-bench. `[Suy luận]` khoảng chênh này phù hợp với giả thuyết nhiễm dữ liệu ở repo cũ, nhưng paper không kiểm định. Case study (Table 9): GPT-5.1 + OpenHands nắm kiến trúc tổng quát nhưng bỏ sót chi tiết multi-hop (correctness 5/20). |
| Limitations | Chỉ Python; phụ thuộc LLM judge, kiểm chứng người hạn chế; **snapshot tĩnh, không phản ánh repo thay đổi**; 15 repo. |
| GitHub | [peng-weihan/SWE-QA-Bench](https://github.com/peng-weihan/SWE-QA-Bench) (Apache-2.0). Dataset [HF swe-qa/SWE-QA-Benchmark](https://huggingface.co/datasets/swe-qa/SWE-QA-Benchmark) (Apache-2.0). README có script direct, RAG (Voyage), SWE-agent_QA, OpenHands_QA, Cursor-Agent_QA và judge. |
| Reproducibility | Partially reproducible: cần OpenAI API cho mọi phương pháp, Voyage API cho RAG; README không có lệnh chạy evaluation cụ thể. |
| Follow-up | SWE-QA-Pro (P07, so sánh trực tiếp), Deep Agentic Search (P15, dùng làm benchmark), DeepRepoQA (P20, cùng nhóm tác giả). |
| Open Questions | Judge có đáng tin với câu hỏi kiến trúc không (chưa có số đồng thuận)? Hiệu năng thấp hơn ở repo mới là do độ khó hay do nhiễm dữ liệu? |

### P07. SWE-QA-Pro: A Representative Benchmark and Scalable Training Recipe for Repository-Level Code Understanding

| Field | Nội dung |
|---|---|
| Bibliographic | Songcheng Cai, ..., Wenhu Chen. arXiv [2603.16124](https://arxiv.org/abs/2603.16124) v1, 2026-03-17. README repo ghi ACL 2026; chưa đối chiếu trên Anthology. |
| Dataset | Gom cụm 1.69M issue từ 3,468 repo SWE-Rebench thành 48 nhóm; Claude Code sinh QA. Test 260 câu / 26 repo, **chỉ Python**. |
| Contamination | Chọn repo long-tail có môi trường chạy được; lọc câu mà 3 model trả lời tốt khi không có repo (ngưỡng không công bố) (Sec. 2.3). |
| Metrics | LLM judge, 5 chiều 1–10 (correctness, completeness, relevance, clarity, reasoning), chấm 3 lần. **Không báo cáo độ đồng thuận với người**. |
| Main results | Table 2 (tổng /50): Claude Sonnet 4.5 trả lời trực tiếp 27.69 → có agent 40.67; GPT-4o +6.50; Qwen3-8B +3.42; **Llama-3.3-70B giảm khi dùng agent** (24.32→23.73). Model 8B huấn luyện SFT+RL đạt 35.39, hơn GPT-4o agent (33.08). |
| Limitations | 260 câu; Python; rủi ro reward hacking vì cả RL và đánh giá đều dùng LLM judge. |
| GitHub | [TIGER-AI-Lab/SWE-QA-Pro](https://github.com/TIGER-AI-Lab/SWE-QA-Pro) (MIT). |
| Reproducibility | Evaluation: partially (cần API judge và sandbox). Training: expensive (A100). |

### P06. RepoProbe: Benchmarking Architecture-Aware Repository Comprehension with Checklists

| Field | Nội dung |
|---|---|
| Bibliographic | Yuexi Yang et al. (Tencent). arXiv [2608.04783](https://arxiv.org/abs/2608.04783) v2. Comment: **accepted ASE 2026**. |
| Dataset | Lấy từ GitHub Discussions (repo tạo từ 2024-01-01, ≥ 1,000 star). 5,233 thread → 500 cặp QA, 50 repo, 15 ngôn ngữ, trung bình ~1,200 file và 380k LOC mỗi repo (Table 2). Ba loại: Project Architecture, Business Logic, Implementation Details. |
| Đánh giá | Checklist do Claude Sonnet 4.5 sinh, chuyên gia kiểm tra một phần. Thang 10: các mục kiến thức có trọng số tổng 9, cộng 1 điểm Clarity. Judge cũng là Claude Sonnet 4.5. **Không báo cáo đồng thuận người–judge**. "Architecture-aware" không được định nghĩa hình thức. |
| Main results | Table 3 (20 model, cùng scaffold Claude Code): GPT-5.2 62.7%, Claude Opus 4.6 62.1%, Qwen3-Max 27.3%. Perfect solve cao nhất 27.5%. Theo ngôn ngữ: 38.4% (QML) đến 57.6% (TypeScript). |
| Failure | Table 7 (câu dưới 60%, phân loại bởi Gemini 3 Flash): Misinterpretation 32.7%, Shallow Explanation 28.2%, Context Miss 18.9%, Edit Bias 15.8% (model sửa code thay vì trả lời), Hallucination 3.7%. |
| Limitations | Cùng họ model sinh checklist và chấm điểm; một judge; không đo chi phí; threats chỉ nêu nguồn dữ liệu và độ phủ. Bản paper còn placeholder "TODO" cho URL replication. |
| GitHub | [Tencent-Hunyuan/RepoProbe](https://github.com/Tencent-Hunyuan/RepoProbe): README ghi code Apache-2.0, data CC BY 4.0 (GitHub API báo `NOASSERTION` do có nhiều license). Evaluator chạy agent trong Docker. |
| Reproducibility | Partially reproducible; chi phí API cho agent và judge: `Unknown`. |

### P09. Beyond Code Snippets: Benchmarking LLMs on Repository-Level Question Answering (StackRepoQA)

| Field | Nội dung |
|---|---|
| Bibliographic | Yoseph Berhanu Alebachew, Hunter Leary, Swanand Vaishampayan, Chris Brown. arXiv [2603.26567](https://arxiv.org/abs/2603.26567) v2. Preprint. |
| Dataset | Stack Overflow (dump đến 2025-04-03), Java; 1,318 QA gắn với 134 repo; tập đánh giá 482 câu / 49 repo; 249 câu không liên quan giữ làm control. |
| Baseline | Claude 3.5 Sonnet, GPT-4o; direct; File-RAG (Chroma, all-mpnet-base-v2, top-5); Graph-RAG (Neo4j từ AST: CALLS/CONTAINS/EXTENDS/USES, LLM sinh Cypher); multi-agent AutoGen. |
| Metrics | LLM judge 1–10, hai judge, κ người–LLM 0.77/0.87, ICC 0.93. |
| Main results | Graph-RAG 6.12 so với File-RAG 5.66 (p < 0.0002) trên câu liên quan. |
| **Bằng chứng memorization** | Điểm giảm với câu hỏi sau knowledge cutoff: Claude 6.59→5.44 (p = 0.0009), GPT-4o 6.97→5.97 (p = 0.0024). Khi bảo model bỏ qua kiến thức sẵn có, hệ multi-agent **thấp hơn baseline không retrieval**. Có các trường hợp gần như chép nguyên accepted answer (Sec. 5.3). Tác giả thừa nhận yếu tố gây nhiễu là ngày đặt câu hỏi. |
| Limitations | Chỉ Java; Stack Overflow không đại diện câu hỏi nội bộ; accepted answer chỉ là proxy; text và Table 3 có số không khớp (6.07 so với 6.95). |
| Artifact | Zenodo [10.5281/zenodo.18276514](https://doi.org/10.5281/zenodo.18276514). |
| Reproducibility | Partially reproducible (cần API). |

### P20. DeepRepoQA: Code Repository Question Answering with Deep Agent Exploration

| Field | Nội dung |
|---|---|
| Bibliographic | Weihan Peng et al. (nhóm SWE-QA). arXiv [2608.24221](https://arxiv.org/abs/2608.24221) v1, 2026-08-25. Preprint. |
| Approach | MCTS trên hành động của agent (FindClass, FindFunction, FindCodeSnippet, ViewCode, SemanticSearch, Finish); bốn agent Perception/Planning/Execution/Evaluation. Evidence được xếp hạng, khử trùng, trích kèm **file và khoảng dòng**; Finish yêu cầu ít nhất một code span. **Không có bước tự động kiểm tra span được trích có thật sự hỗ trợ câu trả lời** (Sec. 3.3.3, 3.4.5). |
| Dataset | SWE-QA 720 câu; thêm 30 câu Java. |
| Main results | Table 2: GPT-5.1 70.06 so với SWE-agent 65.39; với GLM-4.6 chỉ hơn OpenHands 0.88 điểm; Cursor 70.71; direct ~50–52. Bỏ Evaluation agent: −3.50. |
| Failure | Phụ lục E: F1 vị trí sai (nhầm khớp ngữ nghĩa với khớp chính xác, không có bước kiểm chứng); F2 khái niệm lân cận (mọi nhánh MCTS cùng xuất phát từ một retrieval sai); F3 chỉ khám phá theo keyword, không có fallback cấu trúc; F4 câu hỏi thiết kế mở bị phạt vì so với một đáp án tham chiếu. Không nêu cỡ mẫu. |
| Judge | Người–LLM r = 0.972; κ pairwise 0.725; Clarity kém tin cậy nhất (α 0.324). |
| GitHub | [peng-weihan/DeepRepoQA](https://github.com/peng-weihan/DeepRepoQA) (Apache-2.0), Zenodo 10.5281/zenodo.21063159. |
| Reproducibility | Partially reproducible; khoảng 79k token input mỗi câu. |

### P21. RepoEviAgent: Scalable Synthesis of Evidence-Grounded Repository-Level QA Tasks (RepoEviQA)

| Field | Nội dung |
|---|---|
| Bibliographic | Aoqi Hu et al. arXiv [2611.31873](https://arxiv.org/abs/2611.31873) v1, 2026-11-24. Preprint. |
| Approach | Lọc PR từ 8,477 repo; dựng môi trường chạy được; agent sinh QA có thể chạy code để kiểm chứng; verifier agent lọc. |
| Dataset | 334 task, 168 repo, 5 ngôn ngữ (Python, TS, Go, C++, C), 8 loại. |
| Đánh giá | Rubric dương/âm, pass khi đạt mọi mục bắt buộc; judge Claude Opus 4.6. **Không kiểm tra citation hoặc file/dòng.** |
| Main results | mini-SWE-Agent: GLM-5.3 76.35%, GPT-5.5 51.50%, Gemini-3.8-Flash 24.85%. Concurrency & Async trung bình 15.0%. |
| Limitations | Phụ thuộc nặng vào LLM judge; GLM-5.3 vừa là model tốt nhất vừa là model chuyên gia để distill; không có mục limitations; không thấy link artifact. |
| Reproducibility | Paper only. |

---

## Nhánh E: Change Impact Analysis

### P22. TDAD: Test-Driven Agentic Development via Graph-Based Impact Analysis

| Field | Nội dung |
|---|---|
| Bibliographic | Pepe Alonso et al. arXiv [2603.17973](https://arxiv.org/abs/2603.17973) v2. Submitted to ACM AIWare 2026 (Data and Benchmark Track). |
| Approach | Dùng `ast` của Python dựng graph code–test (File/Function/Class/Test; CONTAINS/CALLS/IMPORTS/TESTS/INHERITS); bốn chiến lược impact có trọng số; agent nhận `test_map.txt` và một SKILL.md 20 dòng. |
| Dataset | SWE-bench Verified: 100 instance đầu (Qwen3-Coder 30B Q4, chạy local bằng llama.cpp); 25 instance (Qwen3.5-35B-A3B). |
| Main results | Table 4: test regression rate Vanilla 6.08% (562 P2P failure), **TDD prompt 9.94% (tệ hơn)**, GraphRAG+TDD 1.82% (155). Resolution 31/31/29%. Phase 2: regression 0% ở cả hai nhánh, nên không thấy khác biệt. |
| Limitations | Mẫu nhỏ, không kiểm định thống kê; phân tích tĩnh bỏ sót dynamic dispatch; vòng tự cải tiến tune trên 10 instance. |
| GitHub | [pepealonso95/TDAD](https://github.com/pepealonso95/TDAD) (paper ghi MIT; GitHub API không nhận diện license, cần kiểm tra file LICENSE). |
| Reproducibility | Code available; model local cỡ 30B lượng tử hóa, khả thi nếu có GPU ~24GB (`Not verified`). |

Paper liên quan cho nhánh E nhưng mới xác minh metadata: TestPrune / "Can Old Tests Do New Tricks for Resolving SWE Issues?" ([2510.18270](https://arxiv.org/abs/2510.18270), FSE 2026), CoRanker co-change ([2411.19099](https://arxiv.org/abs/2411.19099), 2024). Xem thêm P17 (documentation co-evolution) và task `edit2ripple` của P01.

---

## Nhánh F: Architecture Recovery & Repository Evolution

### P13. When Retrieval Hurts Code Completion: A Diagnostic Study of Stale Repository Context

| Field | Nội dung |
|---|---|
| Bibliographic | Haojun Weng et al. arXiv [2605.14478](https://arxiv.org/abs/2605.14478) v1, 2026-05-14. Submitted to *Information and Software Technology*. |
| Định nghĩa | Stale context là snippet được retrieve từ một trạng thái repository đã lỗi thời. Thí nghiệm ghép chữ ký helper ở commit cha (stale) với chữ ký ở commit con (current) (§3.4). |
| Thiết lập | 5 repo Python (click, flask, httpx, requests, rich); 31 ứng viên → **17 mẫu**; chỉ thay đổi chữ ký, lệch một commit. Model Qwen2.5-Coder-7B-Instruct và gpt-4.1-mini; retrieval do oracle kiểm soát, 5 điều kiện. |
| Main results | Chỉ stale: stale-reference rate 15/17 (Qwen), 13/17 (gpt); chỉ current: 0/17, pass 17/17 và 15/17. Chênh lệch 88.2 và 76.5 điểm phần trăm (McNemar p = 6.1×10⁻⁵ và 2.44×10⁻⁴). Trộn current vào stale: SRR còn 23.5% và 29.4%; thứ tự không ảnh hưởng. |
| Failure | 28 sự kiện stale: bỏ tham số mới 22, giữ tham số đã xóa 5, dựng lại helper theo dạng cũ 1. |
| Limitations | n = 17, CI rộng; Qwen được dùng trong bước lọc chất lượng nên 17/17 pass của nó một phần là do cách xây dựng; oracle regex; **chỉ thay đổi chữ ký**, không có rename/remove/move/semantic refactor; một kiểu prompt. |
| Đề xuất của tác giả (chưa kiểm chứng) | Mở rộng lên 40–60 mẫu với rename/remove/move/refactor; dùng test chạy được làm oracle; header độ mới (commit hash) và invalidation index. |
| Reproducibility | Paper mô tả thư mục artifact nhưng **không có URL công khai**; DOI camera-ready chưa có. Chi phí rất thấp (17 mẫu, model 7B hoặc gpt-4.1-mini). |

### P24. Revision-Consistent Code Context for Agents That Edit Their Environment

| Field | Nội dung |
|---|---|
| Bibliographic | Meng Shi (tác giả độc lập). arXiv [2611.21616](https://arxiv.org/abs/2611.21616) v1. Preprint. Ngày nộp hiển thị 2026-08-20 không khớp mã 2611: chưa giải thích được. |
| Problem | Khi agent vừa sửa vừa truy vấn, context tổng hợp có thể trộn dữ kiện từ nhiều revision khác nhau ("mixed-revision context"). |
| Approach | Hợp đồng công bố: trước điểm công bố trả nguyên revision cũ, sau đó trả nguyên revision mới. Cài đặt Codetrip (Go). |
| Dataset | Gin v1.12.0, Cobra v1.10.2; 5 kịch bản sửa (rename, add caller, signature change, delete, move) × 30 lần. |
| Main results | Ghép source mới với graph cũ: 1 mixed và 1 invalid / 150. Cưỡng chế hợp đồng: 0/150. So sánh chéo: **CodeGraph 1.5.0 trả context trộn 30/30 lần (trong lúc tự refresh), codebase-memory-mcp 0.9.0 cũng 30/30 (trước khi reindex thủ công)**, Codetrip 0/30. |
| Limitations | Chỉ Go, một fixture cho so sánh chéo; tác giả tự thiết kế cả phương pháp và harness; số đếm chỉ cho thấy lỗi **có thể xảy ra**, không phải tần suất thực tế; không đo ảnh hưởng tới chất lượng câu trả lời của agent. |
| GitHub | [mengshi02/codetrip](https://github.com/mengshi02/codetrip) (MIT, 0 star). |

### P25. Does the Agent's Map Match the Territory? Architectural Claims in AI Agent Context Files

| Field | Nội dung |
|---|---|
| Bibliographic | Bachan Ghimire, Daniela Damian. arXiv [2611.29916](https://arxiv.org/abs/2611.29916) v1. Submitted to *Empirical Software Engineering*. |
| Problem | Các khẳng định về đường dẫn và quy tắc dependency trong AGENTS.md/CLAUDE.md có khớp với code không, và có còn đúng khi code thay đổi? |
| Dataset | 3,602 context file (1,463 AGENTS.md, 1,307 CLAUDE.md, 780 Copilot instructions) trong 3,346 project; 41,090 path claim; 184 dependency rule kiểm tra được; 7,480 commit. |
| Main results | Tỉ lệ lỗi thực ước tính 2.2% (context file) so với 3.5% (README). 2.6% claim bị stale, trung vị 20 ngày; 39% claim stale chưa được sửa. **29% (54/184) dependency rule có import vi phạm tại snapshot**, phần lớn vi phạm ngay từ khi viết (mô tả kiến trúc mục tiêu thay vì kiến trúc hiện tại). Commit có agent hỗ trợ vi phạm rule nhiều hơn 1.8 lần nhưng không có ý nghĩa thống kê (OR 2.6, p = 0.21). |
| Limitations | Checker chỉ xét import tĩnh (cận dưới); mẫu kiểm tra 300; chỉ 14 vi phạm có xác nhận từ commit có agent hỗ trợ. |
| Ý nghĩa | Bằng chứng định lượng về khoảng cách giữa **kiến trúc được tài liệu hóa** và **kiến trúc thực tế**. |

### P14. AOCI: Symbolic-Semantic Indexing for Practical Repository-Scale Code Understanding with LLMs

| Field | Nội dung |
|---|---|
| Bibliographic | Jinshi Liu et al. arXiv [2605.02421](https://arxiv.org/abs/2605.02421) v1, 2026-05-04. Preprint. |
| Approach | Index do LLM sinh ở **mức file**: `filename[ABCDE-tag]: F | R | A | S` (layer, module nghiệp vụ, độ quan trọng, đặc trưng, kích thước; R là quan hệ mức file). **Không trích symbol hay call graph**. Cập nhật tăng dần bằng cách sinh lại entry của file thay đổi ("O(1) mỗi file"), **không đo chi phí cập nhật**. |
| Dataset | 4 project web (Node/Go/TS), 30 câu Where/What/How mỗi project; 3 LLM × 6 điều kiện; judge Claude Opus 4.6 (ρ = 0.90 so với người, trên 10 câu). Thêm 19 task công nghiệp. |
| Main results | Table 6 overall: AOCI 65.00, Oracle 90.06, raw code 37.95, BM25 34.42, RepoMap 34.90. Ở câu What của P3, raw code hơn AOCI 10.52 điểm vì nén làm mất danh sách identifier nguyên văn. |
| Limitations | Tác giả có bằng sáng chế và quan hệ thương mại với nền tảng AOCI; task công nghiệp do chính tác giả chạy; judge cùng họ với model được đánh giá; ablation trên 1 project. |
| `[Suy luận]` | Cập nhật lại riêng file thay đổi **không** cập nhật quan hệ R của các file khác trỏ tới file đó. Paper không bàn trường hợp này. |
| Artifact | Zenodo 10.5281/zenodo.19677251 (một phần source công nghiệp không phát hành). |

### P26. Semantic-Enhanced Automatic Refinement of Architecture Recovery Results Using LLMs (SemRef)

| Field | Nội dung |
|---|---|
| Bibliographic | Yiran Zhang et al. arXiv [2607.23774](https://arxiv.org/abs/2607.23774) v1. Comment: **accepted ICSE 2026**. |
| Problem | Kiến trúc khôi phục bằng công cụ thường lệch với kiến trúc đã hiện thực; kiến trúc sư phải tinh chỉnh thủ công. |
| Approach | Dùng LLM (mặc định GPT-4o-mini) tinh chỉnh kết quả của 10 bản cài đặt từ 8 công cụ recovery (ACDC, Bunch, ARC, WCA, FCA, LIMBO, SADE, SARIF): tiền xử lý, tinh chỉnh mức file dựa trên độ mạnh dependency, dựng và tinh chỉnh cây phân cấp. |
| Dataset | 9 hệ thống có ground truth từ các nghiên cứu trước (ArchStudio, Bash, Chromium, Hadoop, ITK, OODT...). |
| Metrics | MoJoFM, a2a, c2c_cvg, ARI, a2a_adj, RDP. |
| Main results | MoJoFM trung bình 0.3935 → 0.6684 (Table 3); cải thiện cả 90 kết quả đầu vào trên cả 5 metric. Chromium tốn 18.16M token, khoảng $2.72. |
| Limitations | 9 hệ thống; có thể rò rỉ dữ liệu; hallucination không loại bỏ hoàn toàn. |
| Artifact | [Zenodo 16150876](https://zenodo.org/records/16150876), website dự án. |
| Reproducibility | Partially reproducible, chi phí API thấp (GPT-4o-mini). |

### P27. ArchAgent: Scalable Legacy Software Architecture Recovery with LLMs

| Field | Nội dung |
|---|---|
| Bibliographic | Rusheng Pan et al. arXiv [2601.13007](https://arxiv.org/abs/2601.13007) v1. Comment: ICASSP 2026. |
| Approach | Pipeline agent: tóm tắt file theo graph tham chiếu AST, chia repo thành nhóm cân bằng token, tìm entry point, sinh và gộp sơ đồ Mermaid. |
| Dataset | 8 project mã nguồn mở (1k–22k file); ablation trên 30 repo công nghiệp do người tham gia tự chọn. |
| Main results | F1 0.966 so với DeepWiki 0.860 (p = 0.0036). |
| Limitations | Benchmark nhỏ; ground truth từ tài liệu công khai và đánh giá chủ quan của người tham gia; chỉ một baseline. |
| Artifact | [panrusheng/arch-eval-benchmark](https://github.com/panrusheng/arch-eval-benchmark) (CC0-1.0). |

---

## Các paper mới xác minh metadata, chưa đọc

Đã xác minh tồn tại qua arXiv API ngày 2026-12-11. **Chưa đọc nội dung**, không dùng để kết luận.

| arXiv | Tên | Ghi chú venue | Liên quan |
|---|---|---|---|
| [2512.16956](https://arxiv.org/abs/2512.16956) | SpIDER: Spatially Informed Dense Embedding Retrieval for Software Issue Localization | EMNLP 2026 camera-ready | B: dense retrieval có dùng graph |
| [2509.25242](https://arxiv.org/abs/2509.25242) | A Benchmark for Localizing Code and Non-Code Issues (MULocBench) | Preprint | A/B: issue không nằm trong code |
| [2607.15205](https://arxiv.org/abs/2607.15205) | MM-IssueLoc | Preprint | A: issue có ảnh chụp màn hình |
| [2606.30963](https://arxiv.org/abs/2606.30963) | Loc2Repair | GeCoIn 2026 workshop | A/B: localization ảnh hưởng repair |
| [2611.38872](https://arxiv.org/abs/2611.38872) | What File-Level Hits Hide in Bug Localization | Preprint | B: file-level hit và repair |
| [2603.29067](https://arxiv.org/abs/2603.29067) | Beyond Localization: Recoverable Headroom in Repository-Level RAG-APR | Preprint | B |
| [2512.07022](https://arxiv.org/abs/2512.07022) | Reformulate, Retrieve, Localize | BoatSE 2026 | B: query reformulation + BM25 |
| [2507.18319](https://arxiv.org/abs/2507.18319) | Gotta catch 'em all! File Localisation from Issues at Large | Preprint | A/B |
| [2510.18270](https://arxiv.org/abs/2510.18270) | Can Old Tests Do New Tricks for Resolving SWE Issues? | FSE 2026 | E: chọn regression test |
| [2411.19099](https://arxiv.org/abs/2411.19099) | CoRanker: Learning to Rank for Co-changed Method Identification | Preprint (2024) | E: co-change |
| [2603.27277](https://arxiv.org/abs/2603.27277) | Codebase-Memory: Tree-Sitter-Based Knowledge Graphs via MCP | Preprint | F: incremental bằng content hash |
| [2607.25431](https://arxiv.org/abs/2607.25431) | CodeNib: Multi-View Data System for Repository Context | Preprint | A/F |
| [2501.03447](https://arxiv.org/abs/2501.03447) | CoReQA | Preprint | D |
| [2611.05512](https://arxiv.org/abs/2611.05512) | SlackBench | Preprint | D: có câu không trả lời được/sai tiền đề |
| [2605.05657](https://arxiv.org/abs/2605.05657) | Retrieval-Conditioned Topology Selection for Multi-Agent Code Generation | NeurIPS 2026 E&D, under review | B: phân loại query → retriever |
| [2608.25625](https://arxiv.org/abs/2608.25625) | RetrievalRouter | EMNLP 2026 | B: router cho document retrieval (không phải code) |
| [2609.17012](https://arxiv.org/abs/2609.17012) | ORDER: Task-Conditioned Routing for RAG | Preprint | B: routing cho RAG tổng quát |

## Công trình nền tảng trước 2025 (chưa đọc lại trong đợt này)

Chỉ dùng làm điểm vào để tìm tiếp. Chưa xác minh trong đợt khảo sát này: SWE-bench (Jimenez et al., ICLR 2024), Agentless (2024), RepoCoder (2023), CrossCodeEval (2023), RepoEval (2023), các nghiên cứu so sánh kỹ thuật architecture recovery của Garcia et al. (2013), dùng làm nguồn ground truth trong P26.
