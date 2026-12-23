# Ma trận tài liệu (Literature Matrix)

[← Tóm tắt WP01](00-tom-tat.md)

Truy cập tất cả nguồn ngày **2026-12-23**, trừ khi ghi khác.

## Cách đọc

**Loại nguồn**

| Nhãn | Ý nghĩa |
|---|---|
| `Peer-reviewed` | Đã đăng ở hội nghị hoặc tạp chí có bình duyệt (đã thấy trên trang hội nghị, DOI hoặc header của paper) |
| `Peer-reviewed?` | Chỉ có comment trên arXiv hoặc trang researchr nói được nhận; chưa thấy bản trong proceedings |
| `Preprint` | Chỉ có trên arXiv, không nêu venue |
| `Project docs` | Chỉ có README hoặc trang tài liệu dự án, không có paper |

**Mức xác minh**

| Nhãn | Ý nghĩa |
|---|---|
| `Full text` | Đã đọc toàn văn |
| `Một phần` | Đã đọc văn bản gốc phần đầu; phần sau qua tóm tắt của công cụ. Số liệu từ phần sau ghi `[tóm tắt]` |
| `Abstract` | Chỉ đọc abstract, metadata hoặc snippet tìm kiếm |
| `Workspace` | Đã đọc trong khảo sát 2026-12-11, xem [ma trận cũ](../repository-understanding/02-ma-tran-paper.md) |

**Dòng nghiên cứu:** **R** = Architecture recovery cổ điển · **G** = LLM sinh tài liệu/sơ đồ từ code · **T** = Truy vết và mâu thuẫn tài liệu↔code · **S** = Static extraction có truy vết · **Q** = Sinh sơ đồ từ yêu cầu (NL→UML) · **C** = Conformance checking · **B** = Benchmark hiểu kiến trúc

## Bảng tổng hợp

| ID | Tên | Dòng | Năm, venue | Loại nguồn | Xác minh |
|---|---|---|---|---|---|
| A01 | ArchView ("LLM-based Automated Architecture View Generation: Where Are We Now?") | G | 2026, ICSA 2026 (theo researchr) | `Peer-reviewed?` | Một phần |
| A02 | Code2UML | G | 2026, arXiv 2605.24453 | `Preprint` | Full text |
| A03 | CIAO (Code In Architecture Out) | G | 2026, arXiv 2604.08293 | `Preprint` | Một phần |
| A04 | ArchAgent | G | 2026, arXiv 2601.13007 | `Preprint` (xem ghi chú) | Một phần + Workspace (P27) |
| A05 | Hatahet et al. (RE + LLM sinh SAD từ C++) | G | 2025, arXiv 2511.05165 | `Preprint` | Một phần |
| A06 | The Code of Theseus | G | 2026, arXiv 2610.20068 | `Preprint` | Một phần |
| A07 | CodeWiki / CodeWikiBench | G | 2025, arXiv 2510.24428 | `Preprint` | Abstract |
| A08 | "Automated Software Architecture Design Recovery from Source Code Using LLMs" | G | 2025, ECSA 2025 | `Peer-reviewed` | Abstract |
| A09 | ROS 2 multi-level architecture recovery | G+S | 2026, arXiv 2605.20055 | `Preprint` | Một phần |
| A10 | TransArC | T | 2024, ICSE 2024 | `Peer-reviewed` | README replication package |
| A11 | ExArch | T | 2025, ICSA 2025 | `Peer-reviewed` | Qua A12 |
| A12 | Who's Who? (ExArch mở rộng + ArTEMiS) | T | 2026, arXiv 2511.02434v2 | `Preprint` | Một phần |
| A13 | ArDoCo inconsistency detection (SWATTR mở rộng) | T | 2023, ICSA 2023 | `Peer-reviewed` | Abstract |
| A14 | LiSSA (RAG cho traceability) | T | 2025, ICSE 2025 | `Peer-reviewed` | Abstract |
| A15 | SARIF (Architecture Recovery with Information Fusion) | R | 2023, ESEC/FSE 2023 | `Peer-reviewed` | Abstract |
| A16 | SemRef (LLM tinh chỉnh kết quả recovery) | R | 2026, ICSE 2026 (theo arXiv comment) | `Peer-reviewed?` | Workspace (P26) |
| A17 | Lutellier et al., so sánh kỹ thuật recovery; Garcia et al., ground truth | R | TSE 2017; ICSE 2013 | `Peer-reviewed` | Abstract |
| A18 | Code2DFD + dataset microSecEnD | S | 2023, JSS (theo header) | `Peer-reviewed` | Một phần |
| A19 | So sánh công cụ static recovery cho microservice | S | 2024, MSR 2024 (registered report) | `Peer-reviewed` | Một phần |
| A20 | R2ABench (Requirement-to-Architecture) | Q | 2026, arXiv 2604.06683v3 | `Preprint` | Một phần |
| A21 | text2uml (Calamo, Mecella, Snoeck) | Q | 2025–2026, Zenodo 19599470 | Chưa rõ | Abstract |
| A22 | UMLBot | Q | Không rõ | `Project docs` | Trang tài liệu |
| A23 | NOMAD, OODEval, MermaidSeqBench, LLM class diagram từ yêu cầu | Q | 2025–2026, arXiv | `Preprint` | Abstract |
| A24 | Theory of Code Space (ToCS) | B | 2026, arXiv 2603.00601 | `Preprint` (WIP) | Một phần |
| A25 | Does the Agent's Map Match the Territory? | C | 2026, arXiv 2611.29916 | `Preprint` | Workspace (P25) |
| A26 | LLM phát hiện vi phạm architectural decision (ADR) | C | 2026, ICSA 2026 (arXiv 2602.07609) | `Peer-reviewed?` | Abstract |

---

## Thẻ chi tiết: dòng G (LLM sinh tài liệu/sơ đồ từ code)

### A01. ArchView: "LLM-based Automated Architecture View Generation: Where Are We Now?"

| Mục | Nội dung |
|---|---|
| Nguồn | Sathvika, Dhar, Vaidhyanathan (IIIT Hyderabad). arXiv [2603.21178](https://arxiv.org/abs/2603.21178), 2026-03-22. Trang [researchr ICSA 2026](https://conf.researchr.org/details/icsa-2026/icsa-2026-papers/25/LLM-based-Automated-Architecture-View-Generation-Where-Are-We-Now-) liệt kê paper; bản arXiv không ghi venue. |
| Bài toán | LLM và agent có sinh được architecture view từ source code không? |
| Input → Output | Tóm tắt repo (do Gemini-2.0-Flash tóm tắt phân cấp) + đặc tả concern → sơ đồ component/sequence dạng **PlantUML** (§III) |
| Phương pháp | So sánh 13 cấu hình: prompting (zero/one/few-shot) trên GPT-4o, Claude 3.5 Sonnet, DeepSeek-V2.5; Claude Code (general-purpose agent); ArchView ("multi-agent framework": prompt builder, view generator, renderer có vòng sửa lỗi compile). **Không dùng static analysis.** |
| Dataset, ground truth | 340 repo lọc từ dataset của Migliorini et al. (view vẽ tay), 4,137 view sinh ra |
| Đánh giá | LLM-as-judge (Clarity, Completeness, Consistency); người chấm Accuracy và Level of Detail trên 22 repo × 5 cách (110 lượt), **không báo cáo inter-rater agreement**; SSIM so ảnh |
| Kết quả | ArchView tốt nhất: clarity failure 22.6%, level-of-detail đạt 50% (abstract). Claude Code kém nhất: accuracy "không đạt" 90.9% (Table IV). Mọi cấu hình đều kém về completeness (>82% failure). |
| Failure | **Granularity mismatch** là phát hiện trung tâm: output ở mức code thay vì mức kiến trúc (abstract). Không đếm thành phần/quan hệ bịa. |
| Evidence/verification | Không gắn file/dòng. Kiểm tra duy nhất là PlantUML compile được (tối đa 3 lần sửa). |
| Artifact | [Zenodo 18772573](https://zenodo.org/records/18772573) (data, script, prompt). License chưa rõ. |
| Giới hạn (tác giả) `[tóm tắt]` | Rò rỉ dữ liệu huấn luyện; LLM judge có thể thiên vị; mẫu người chấm nhỏ, không kiểm định thống kê; một dataset ground truth |

### A02. Code2UML

| Mục | Nội dung |
|---|---|
| Nguồn | Văduva, Andreescu, Oprea, Bâra (Bucharest Univ. of Economic Studies). arXiv [2605.24453](https://arxiv.org/abs/2605.24453), 2026-05-23. Không nêu venue. |
| Bài toán | IR của repository vượt context window của LLM |
| Input → Output | Repo → 7 loại sơ đồ UML (class, component, deployment, sequence, activity, use case, system context) dạng PlantUML |
| Phương pháp | **5 agent** (Planner, Analyzer, Diagram, Corrector, DependencyAnalyzer) trên Claude Agent SDK. Lớp nén IR **tất định, không dùng LLM**, có trọng số theo độ quan trọng. |
| Dataset | 12 repo mã nguồn mở, 4 ngôn ngữ (Java, JS, PHP, Python), 84 quan sát |
| Đánh giá | 5 metric tự động, **không có ground truth do người làm, không có baseline**. |
| Kết quả | Syntactic validity 91.5%; Relationship Precision 0.858; Entity Recall 0.313; Quality 81.7/100. Repo nhỏ (<100 entity) recall 0.578, repo lớn (>500 entity) 0.217 (§4.6). |
| **Điểm quan trọng** | **Relationship Precision chỉ đếm quan hệ có cả hai đầu mút được khai báo trong IR** (§3.7, công thức 2). Một cạnh A→B với A, B có thật nhưng **không có phụ thuộc nào** trong code vẫn được tính là đúng. Entity Recall đếm phần tử bằng regex trên PlantUML. |
| Ablation | Chỉ ablation post-hoc cho CorrectorAgent: 65.5% sơ đồ hợp lệ không cần sửa (Table 7). **Không so với single-agent hay không-agent.** |
| Artifact | [github.com/alingabriel743/uml-study-data](https://github.com/alingabriel743/uml-study-data) (chưa kiểm tra nội dung) |
| Giới hạn (tác giả) | Metric tự động không đo tính hữu ích với người; system context diagram chỉ hợp lệ 58.3% |

### A03. CIAO: Code In Architecture Out

| Mục | Nội dung |
|---|---|
| Nguồn | De Luca, Amalfitano, Fasolino (Naples), Santilli (SDU), Pelliccione (GSSI). arXiv [2604.08293](https://arxiv.org/abs/2604.08293), 2026-04-09. Không nêu venue. |
| Input → Output | Repo GitHub được làm phẳng thành một file text (Repomix) → tài liệu Markdown 8 mục theo ISO/IEC/IEEE 42010, Views & Beyond, C4; sơ đồ PlantUML |
| Phương pháp | **Một LLM (GPT-5)**, mỗi mục một prompt, chạy song song, đính kèm toàn bộ repo. **Không static analysis.** Chống bịa đặt chỉ bằng câu lệnh trong prompt. |
| Dataset | 22 repo, mỗi repo do chính developer của nó đánh giá; 4–447 file (Table I) |
| Đánh giá | **Chỉ cảm nhận của developer** (Likert Q1–Q27 + câu hỏi mở). Không có ground truth. |
| Kết quả | Developer thấy tài liệu "valuable, comprehensible, broadly accurate"; yếu ở sơ đồ, ngữ cảnh mức cao, deployment (abstract). Chi phí trung bình $1.19, khoảng 3 phút mỗi repo (Table IV) `[tóm tắt]`. |
| Failure | Table III `[tóm tắt]`: lỗi sơ đồ 32, vấn đề deployment 14, thiếu thông tin 8, mâu thuẫn 6 |
| Artifact | [Zenodo 10.5281/zenodo.18710540](https://doi.org/10.5281/zenodo.18710540) (code, tài liệu sinh ra, prompt, khảo sát) |
| Giới hạn | Developer tự chấm repo của mình; đo cảm nhận, không đo độ đúng khách quan; phần lớn là repo học thuật |

### A04. ArchAgent

| Mục | Nội dung |
|---|---|
| Nguồn | Pan, Mao, Ma, Ling (HiThink Research; USTC). arXiv [2601.13007](https://arxiv.org/abs/2601.13007), 2026-01-19. Khảo sát 12-11 ghi arXiv comment là ICASSP 2026; HTML không ghi venue. **Cần kiểm tra lại.** |
| Input → Output | Code, tài liệu, API spec của nhiều repo → sơ đồ **Mermaid** và README |
| Phương pháp | Pipeline có **static analysis**: graph tham chiếu AST (file/class/function) → tóm tắt file → chia nhóm theo ngân sách token → tìm entry point → sinh và gộp sơ đồ. Gọi là "agent-based" nhưng mô tả như các bước pipeline. |
| Dataset, ground truth | 8 dự án mã nguồn mở (1k–22k file) có sơ đồ kiến trúc công khai; ablation trên 120 sơ đồ từ repo của 30 kỹ sư |
| Đánh giá | 30 kỹ sư chấm đúng/sai từng layer, node, edge → F1. Không deterministic. |
| Kết quả | F1 0.966 so với DeepWiki 0.860 (p = 0.0036). Bỏ ngữ cảnh dependency làm F1 giảm 0.07–0.11. |
| Failure | **Không báo cáo số lượng** node/edge bịa hay thiếu. Không có mục Limitations. |
| Artifact | [panrusheng/arch-eval-benchmark](https://github.com/panrusheng/arch-eval-benchmark) (CC0-1.0); prompt ở [ArchAgent-supplement](https://github.com/panrusheng/ArchAgent-supplement) |

### A05. Hatahet, Knieke, Rausch: Generating SAD from Source Code using Reverse Engineering and LLM

| Mục | Nội dung |
|---|---|
| Nguồn | TU Clausthal. arXiv [2511.05165](https://arxiv.org/abs/2511.05165), 2025-11-07. Không nêu venue. |
| Phương pháp | Enterprise Architect reverse-engineer C++ → class diagram → script chuyển sang PlantUML (tất định) → GPT-4o chọn core component → GPT-4o sinh state machine (few-shot) |
| Dataset | 2 ví dụ Rhapsody (CoffeeMachine, Dishwasher); ground truth là sơ đồ Rhapsody |
| Đánh giá | Chấm thủ công 9 tiêu chí, ghi số phần tử hallucinated (Table I, II) |
| Failure | GPT-4o chọn thành phần không có trong ground truth (MachineTester, Controller); có transition bịa ở Tank |
| Ý nghĩa | Ví dụ "static analysis trước, LLM sau", nhưng mẫu quá nhỏ để kết luận |
| Artifact `[tóm tắt]` | github.com/ahmadhatahet/generate-software-architecture-description-using-llm |

### A06. The Code of Theseus

| Mục | Nội dung |
|---|---|
| Nguồn | Sas, Mitrović, Barth, Rehm, Salani (IDSIA; DFKI). arXiv [2610.20068](https://arxiv.org/abs/2610.20068) v2. Không nêu venue. |
| Bài toán | Agent có xây lại được thư viện từ tài liệu thiết kế khôi phục từ code không? |
| Phương pháp | Dependency graph do **Arcan** (static analysis) tạo, cố ý không dùng LLM để tránh hallucination (§III-B) + một lời gọi LLM cho mỗi artefact (intent, requirements, kiến trúc C4 bằng Mermaid) |
| Dataset | 10,764 repo (Java, Python, C/C++, C#); rebuild trên 29 thư viện Python của Commit0 |
| Đánh giá | LLM judge (tác giả tự gọi là "uncalibrated", "not ground truth", §V-B); test pass rate; module F1 |
| Kết quả | Tài liệu đầy đủ không tăng đáng kể tỉ lệ test pass (33.7% so với 35.8%) nhưng làm cấu trúc module giống bản gốc hơn (F1 0.54 → 0.63) (abstract) |
| Failure `[tóm tắt]` | **83% trong 3,666 sơ đồ lỗi tham chiếu phần tử chưa được khai báo**; correctness và abstraction bị chấm thấp nhất |
| Artifact | [SasCezar/code-theseus](https://github.com/SasCezar/code-theseus); dataset [HuggingFace](https://huggingface.co/datasets/cezar-sas/code-theseus) |

### A07. CodeWiki

arXiv [2510.24428](https://arxiv.org/abs/2510.24428) (v1 tháng 10/2025, hiện v5). Sinh tài liệu cấp repository kèm sơ đồ kiến trúc và data-flow, 7 ngôn ngữ. Benchmark CodeWikiBench dùng rubric phân cấp lấy từ tài liệu chính thức, **chấm bằng LLM**. Điểm khoảng 68.79% so với DeepWiki 64.06% (abstract v4). Số liệu khác nhau giữa các version. `Abstract`.

### A08. Automated Software Architecture Design Recovery from Source Code Using LLMs

[ECSA 2025](https://conf.researchr.org/details/ecsa-2025/ecsa-2025-call-for-research-papers/7/Automated-Software-Architecture-Design-Recovery-from-Source-Code-Using-LLMs). Đánh giá 4 LLM dùng nguyên bản trên 3 việc: class diagram mức hiện thực, nhận diện pattern, nhận diện architectural style. Abstract: LLM hữu ích cho phần cấu trúc và style, **yếu ở quan hệ giữa class** và pattern chi tiết. Chưa rõ tác giả, chưa có full text. `Abstract`.

### A09. LLM-Assisted Architecture Recovery for ROS 2

Briechle et al. (TU Clausthal). arXiv [2605.20055](https://arxiv.org/abs/2605.20055). **Static extraction tất định** xác định node ROS 2, sau đó các "agent" LLM dựng sơ đồ component và system (PlantUML). Một case study (BrickByBrick, khoảng 1,500 dòng Python). F1 1.0 mức component, 0.98 mức system (Table 4); cạnh bị thiếu đến từ quan hệ do launch file tạo ra. Mẫu quá nhỏ.

---

## Thẻ chi tiết: dòng T (truy vết và mâu thuẫn tài liệu↔code)

### A10. TransArC: Recovering Trace Links Between Software Documentation And Code

| Mục | Nội dung |
|---|---|
| Nguồn | Keim, Corallo, Fuchß, Hey, Telge, Koziolek (KIT). **ICSE 2024**, DOI 10.1145/3597503.3639130 |
| Input → Output | Tài liệu kiến trúc (SAD) + architecture model (SAM, viết tay) + code → trace link SAD↔code (CSV) |
| Phương pháp | Truy vết bắc cầu: ArDoCo (SAD→SAM) + ArCoTL (SAM→code). Heuristic, không dùng LLM. |
| Benchmark | 5 dự án Java: MediaStore, TeaStore, TEAMMATES, BigBlueButton, JabRef; có gold standard SAD-SAM, SAM-code, SAD-code |
| Kết quả | README: F1 trung bình 0.82 (SAD→code), 0.98 (SAM→code) |
| Artifact | [Replication package](https://github.com/ArDoCo/Replication-Package-ICSE24_Recovering-Trace-Links-Between-Software-Documentation-And-Code) (MIT, Zenodo 10.5281/zenodo.10411853). Java 17 + Maven; Docker `kitsdq/ardoco-icse24`; **khoảng 50 GB**, RAM ≥ 16 GB; CodeBERT baseline cần GPU 16 GB VRAM. |

### A11–A12. ExArch (ICSA 2025) và Who's Who? (ArTEMiS)

| Mục | Nội dung |
|---|---|
| Nguồn | ExArch: Fuchß, Liu, Hey, Keim, Koziolek, **ICSA 2025** ([researchr](https://conf.researchr.org/details/icsa-2025/icsa-2025-papers/2/Enabling-Architecture-Traceability-by-LLM-based-Architecture-Component-Name-Extractio)). Bản mở rộng: arXiv [2511.02434v2](https://arxiv.org/abs/2511.02434), 2026-03-19, chưa có venue. |
| Ý tưởng | ExArch: LLM trích **tên component** từ SAD và/hoặc tên package trong code để **thay SAM viết tay** cho TransArC. ArTEMiS: LLM nhận diện thực thể kiến trúc trong SAD rồi ghép với SAM. |
| Kết quả (Table 2, văn bản gốc) | TransArC (SAM viết tay) F1 weighted 0.87; **ExArch GPT-4o 0.86**, khác biệt không có ý nghĩa thống kê (p = 0.97 và 0.09) |
| Kết quả khác `[tóm tắt]` | ArTEMiS GPT-5 macro F1 0.81; TransArC + ArTEMiS weighted F1 0.88 |
| Mâu thuẫn trong paper | SWATTR F1: abstract ghi 0.81, Table 8 ghi 0.80/0.77; TransArC macro F1: 0.82 (Table 2) và 0.80 (Table 9). **Cần đối chiếu trước khi trích dẫn.** |
| Ý nghĩa | LLM trích xuất **phần tử** kiến trúc đã đạt mức ngang heuristic có model viết tay. Không phát hiện mâu thuẫn. |

### A13. Detecting Inconsistencies in Software Architecture Documentation Using Traceability Link Recovery

Keim, Corallo, Fuchß, Koziolek, **ICSA 2023**, tr. 141–152. Mở rộng SWATTR để phát hiện hai loại mâu thuẫn giữa SAD và SAM: **Unmentioned Model Element** (model có, tài liệu không nhắc) và **Missing Model Element** (tài liệu nhắc, model không có). Chưa lấy được số liệu đánh giá. Một khóa luận cử nhân ở KIT thử LLM-only cho việc này, đạt F1 tối đa 49%, ngang hoặc kém heuristic ([trang ArDoCo](https://mcse.kastel.kit.edu/projects_ardoco.php)). `Abstract`. **Cần đọc full text (điều kiện C4).**

### A14. LiSSA

Fuchß et al., **ICSE 2025**. RAG cho truy vết tổng quát: requirements→code, documentation→code, SAD→SAM. Phân loại bằng LLM tốt hơn chỉ retrieval ở cả 3 task. Code: [codeberg.org/ardoco/lissa](https://codeberg.org/ardoco/lissa); Zenodo 10.5281/zenodo.14714706. `Abstract`.

---

## Thẻ chi tiết: dòng R (architecture recovery cổ điển)

### A15. SARIF

Zhang, Xu, Liu, Chen, Sun, Qiu, Liu. **ESEC/FSE 2023**, DOI 10.1145/3611643.3616285, arXiv [2311.04643](https://arxiv.org/abs/2311.04643). Kết hợp ba nguồn thông tin (dependency, text trong code, cấu trúc thư mục), đánh trọng số theo chất lượng từng nguồn. So với 9 kỹ thuật trên 9 hệ thống có ground truth: **tốt hơn baseline mạnh nhất trung bình 36.1%**. Artifact: github.com/anonymous2f4a9d/SARIF_FSE23 (repo ẩn danh từ lúc review, **chưa kiểm tra còn tồn tại không**). `Abstract`.

### A16. SemRef

Xem [P26](../repository-understanding/02-ma-tran-paper.md#p26-semantic-enhanced-automatic-refinement-of-architecture-recovery-results-using-llms-semref). Dùng GPT-4o-mini tinh chỉnh kết quả của 8 công cụ (có SARIF), MoJoFM trung bình 0.39 → 0.67 trên 9 hệ thống. Artifact Zenodo 16150876.

### A17. Lutellier et al. (TSE 2017), Garcia et al. (ICSE 2013)

So sánh 9 biến thể của 6 kỹ thuật recovery: **độ chính xác tổng thể thấp** với mọi kỹ thuật; dependency mức symbol tốt hơn mức include ([PDF TSE 2017](https://www.cs.purdue.edu/homes/lintan/publications/archrec-tse17.pdf)). Garcia et al. ước tính dựng ground truth kiến trúc cho dự án 70K–280K SLOC tốn **khoảng 100 giờ** của người có kinh nghiệm. Đây là lý do ground truth kiến trúc hiếm. Công cụ ARCADE tích hợp 10 kỹ thuật recovery và metric MoJo/MoJoFM. `Abstract`.

---

## Thẻ chi tiết: dòng S (static extraction có truy vết)

### A18. Code2DFD + dataset microSecEnD

| Mục | Nội dung |
|---|---|
| Nguồn | Schneider, Scandariato (TUHH). arXiv [2304.12769](https://arxiv.org/abs/2304.12769); header ghi *Journal of Systems and Software* |
| Phương pháp | Static analysis dựa trên parse và tìm keyword trong code và config, 43 extractor theo công nghệ. **Không dùng LLM.** |
| Dataset | 17 ứng dụng microservice Java (chủ yếu Spring). DFD dựng tay; **mỗi phần tử có truy vết file và dòng code**; 3 người kiểm tra độc lập khoảng 10% mẫu. |
| Kết quả | Precision 0.93, recall 0.85 trên tập kiểm định (abstract). Theo loại `[tóm tắt]`: service 0.99/1.00; information flow 0.92/0.84. So sánh `[tóm tắt]`: MicroDepGraph P 0.99 / R 0.58; Prophet 0.61 / 0.15. |
| Failure `[tóm tắt]` | Sai chiều luồng dữ liệu; database chỉ có căn cứ mơ hồ; một database có hai tên; extractor sai cho ZooKeeper |
| Artifact | Tool: [tuhh-softsec/code2DFD](https://github.com/tuhh-softsec/code2DFD); dataset: [microSecEnD](https://tuhh-softsec.github.io/microSecEnD/), Zenodo 10.5281/zenodo.7714926 `[tóm tắt]` |
| Ý nghĩa với nhóm | **Đây là ground truth gần nhất với "evidence-traceable architecture"** đã thấy: node và edge mức kiến trúc, có file/dòng. Giới hạn: chỉ Java/Spring, 17 app, ứng dụng nhỏ–vừa. |

### A19. Comparison of Static Analysis Architecture Recovery Tools for Microservice Applications

Schneider, Bakhtin, Li, Soldani, Brogi, Cerny, Scandariato, Taibi. arXiv [2403.06941](https://arxiv.org/abs/2403.06941), MSR 2024. **Registered report: chỉ có kế hoạch, chưa có kết quả.** Liệt kê 7 công cụ chạy được (Code2DFD, MicroDepGraph, microMiner, microTOM, Prophet, RAD, Attack Graph Generator) và dự định dùng 17 DFD của A18 làm ground truth. Hữu ích làm danh sách baseline.

---

## Thẻ chi tiết: dòng Q (sinh sơ đồ từ yêu cầu bằng ngôn ngữ tự nhiên)

### A20. R2ABench

| Mục | Nội dung |
|---|---|
| Nguồn | Li, Zhang, Yan, Liu, Li, Liu, Lian (Beihang). arXiv [2604.06683](https://arxiv.org/abs/2604.06683) v3, 2026-09-09 |
| Input → Output | SRS chuẩn hóa theo ISO/IEC/IEEE 29148 → architecture view PlantUML |
| Dataset | 68 dự án (17 giáo dục, 51 GitHub), mỗi dự án có sơ đồ tham chiếu được người kiểm tra |
| Đánh giá | Ba tầng: L0 render được; L1 so với tham chiếu (NodeCov, Edge F1, GED...), ghép tên node bằng GPT-5.4-mini; L2 LLM judge, hiệu chỉnh với 3 người trên 272 view (72.77% điểm lệch ≤ 1, MAE 0.53) |
| Kết quả | Abstract: nhận diện component tốt hơn hẳn khôi phục cạnh; **edge hallucination là lỗi cấu trúc chính**. `[tóm tắt]`: Edge F1 không quá 0.1758; edge hallucination chiếm 39.1% lỗi, node hallucination 30.2%; 27.9% cạnh bị thiếu không suy ra được từ SRS. |
| Artifact | [figshare](https://figshare.com/s/01f0a5fb6243a6a60f23) |
| Ý nghĩa | Khung đánh giá nhiều tầng có thể tham khảo; nhưng input là yêu cầu, không phải code |

### A21. text2uml

Bản ghi [Zenodo 19599470](https://zenodo.org/records/19599470) (tháng 4/2026) của Calamo, Mecella (Sapienza), Snoeck (KU Leuven): "Text2UML results with Golden UML Dataset". Một benchmark domain modeling (arXiv [2608.15255](https://arxiv.org/abs/2608.15255)) trích prompt của nhóm này (text → class diagram PlantUML). **Chưa tìm được paper gốc của tool.** Thuộc bài toán NL→class diagram (domain model), không phải kiến trúc từ code.

### A22. UMLBot

Chỉ có [trang tài liệu dự án](https://uabgh-emerging-technologies.github.io/UMLBot/): chatbot sinh và sửa sơ đồ PlantUML từ mô tả, mặc định gpt-4o-mini, có bước validate và auto-repair cú pháp. **Không tìm thấy paper hay đánh giá nào.** Không coi là công trình nghiên cứu.

### A23. Các công trình NL→UML khác

Chỉ đọc abstract: NOMAD (multi-agent sinh class diagram từ yêu cầu, arXiv [2511.22409](https://arxiv.org/abs/2511.22409)); OODEval (50 bài thiết kế hướng đối tượng, 29 LLM, arXiv [2601.07602](https://arxiv.org/abs/2601.07602)); MermaidSeqBench (sequence diagram, LLM judge, arXiv [2511.14967](https://arxiv.org/abs/2511.14967)); class diagram từ yêu cầu có đối chiếu chuyên gia (arXiv [2603.09100](https://arxiv.org/abs/2603.09100)).

---

## Thẻ chi tiết: dòng B và C

### A24. Theory of Code Space (ToCS)

| Mục | Nội dung |
|---|---|
| Nguồn | Sapunov (Intento). arXiv [2603.00601](https://arxiv.org/abs/2603.00601), 2026-02-28. Tự ghi "work in progress", mỗi cặp model–codebase chạy một lần. |
| Ý tưởng | Sinh codebase Python **có ground truth theo cấu trúc** (generator biết mọi cạnh); agent khám phá với ngân sách hành động rồi khai báo "bản đồ" component và cạnh có kiểu |
| Kết quả (Table 2) | Dependency F1: Claude Sonnet 4.6 0.646; baseline rule-based Config-Aware 0.577; GPT-5.3-Codex 0.564; Gemini 3 Flash 0.129. Recall `calls_api` tối đa 0.15 (Table 3). |
| Ý nghĩa | Chấm **tất định**, có baseline đơn giản. Baseline rule-based gần bằng LLM tốt nhất. Giới hạn: codebase tổng hợp, một template, tên file trung tính. |
| Artifact | [che-shr-cat/tocs](https://github.com/che-shr-cat/tocs) |

### A25. Does the Agent's Map Match the Territory?

Xem [P25](../repository-understanding/02-ma-tran-paper.md#p25-does-the-agents-map-match-the-territory-architectural-claims-in-ai-agent-context-files). Kiểm tra quy tắc dependency trong AGENTS.md/CLAUDE.md bằng **import checker tĩnh**: 29% (54/184) quy tắc bị code vi phạm. Một ví dụ kiểm chứng khẳng định kiến trúc bằng static analysis.

### A26. LLM phát hiện vi phạm architectural decision

arXiv [2602.07609](https://arxiv.org/abs/2602.07609); trang researchr ghi được nhận ở ICSA 2026 với tên "Evaluating Large Language Models for Detecting Architectural Design Rules Violations". 980 ADR trong 109 repo GitHub; một LLM sàng lọc, ba LLM khác kiểm tra lại. `Abstract`.

### Ngoài phạm vi nhưng có liên quan

- **Hallucinated Coupling** (arXiv [2512.04273](https://arxiv.org/abs/2512.04273)): dùng AST kiểm tra code do LLM sinh có import vi phạm layering không. Về sinh code, không phải sơ đồ; mẫu rất nhỏ (n = 5).
- **Clean Architecture conformance** (MDPI *Computers*, 2026): framework lai, static evidence + rubric + LLM, dựa trên reflexion model. Chỉ thấy snippet.
- **Recovering architecture intent from work items** (arXiv [2608.28403](https://arxiv.org/abs/2608.28403)): sinh C4 từ work item agile, không từ code.
