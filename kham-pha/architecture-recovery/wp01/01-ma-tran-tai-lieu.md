# Ma trận tài liệu (Literature Matrix)

[← Tóm tắt WP01](../00-tom-tat.md)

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
| `Một phần` | Đã đọc văn bản gốc phần đầu; phần sau qua tóm tắt của công cụ. Số liệu từ phần sau từng ghi `[tóm tắt]`; ngày 2026-12-23 đã đối chiếu hết với PDF (C1), nay ghi `[đối chiếu PDF 2026-12-23]` |
| `Abstract` | Chỉ đọc abstract, metadata hoặc snippet tìm kiếm |
| `Workspace` | Đã đọc trong khảo sát 2026-12-11, xem [ma trận cũ](../../../luu-tru/repository-understanding/02-ma-tran-paper.md) |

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
| A13 | ArDoCo inconsistency detection (SWATTR mở rộng) | T | 2023, ICSA 2023 | `Peer-reviewed` | **Full text** (C4) |
| A14 | LiSSA (RAG cho traceability) | T | 2025, ICSE 2025 | `Peer-reviewed` | Abstract |
| A15 | SARIF (Architecture Recovery with Information Fusion) | R | 2023, ESEC/FSE 2023 | `Peer-reviewed` | Abstract |
| A16 | SemRef (LLM tinh chỉnh kết quả recovery) | R | 2026, ICSE 2026 (theo arXiv comment) | `Peer-reviewed?` | Workspace (P26) |
| A17 | Lutellier et al., so sánh kỹ thuật recovery; Garcia et al., ground truth | R | TSE 2017; ICSE 2013 | `Peer-reviewed` | Abstract |
| A18 | Code2DFD + dataset microSecEnD | S | 2023, JSS (theo header) | `Peer-reviewed` | Một phần |
| A19 | So sánh công cụ static recovery cho microservice | S | 2024, MSR 2024 (registered report) | `Peer-reviewed` | Một phần |
| A20 | R2ABench (Requirement-to-Architecture) | Q | 2026, arXiv 2604.06683v3 | `Preprint` | Một phần |
| A21 | text2uml (Calamo, Mecella, Snoeck) | Q | 2026, Zenodo 19599470 (dataset) | `Dataset` | Metadata (C3) |
| A22 | UMLBot | Q | 2025–2026, GitHub (README: gửi SoftwareX) | `Tool` | README (C3) |
| A23 | NOMAD, OODEval, MermaidSeqBench, LLM class diagram từ yêu cầu | Q | 2025–2026, arXiv | `Preprint` | Abstract |
| A24 | Theory of Code Space (ToCS) | B | 2026, arXiv 2603.00601 | `Preprint` (WIP) | Một phần |
| A25 | Does the Agent's Map Match the Territory? | C | 2026, arXiv 2611.29916 | `Preprint` | Workspace (P25) |
| A26 | LLM phát hiện vi phạm architectural decision (ADR) | C | 2026, ICSA 2026 (arXiv 2602.07609) | `Peer-reviewed?` | Abstract |
| A27 | Knowledge-Guided Architecture Documentation Recovery with Evidence Grounding and Traceability (registered report Stage 1) | G | 2026, ICSA-C 2026, tr. 534–541 | `Peer-reviewed?` | Abstract (closed access, chưa có full text) |
| A28 | Automated C4 Diagram Generation from Source Code: Static-Analysis Grounding and the Consistency of LLM Output | G | 2026-10-11, luận văn thạc sĩ Mälardalen University | Luận văn (không bình duyệt) | **Full text** + chạy lại trên dữ liệu của họ |
| A29 | SemArc (Software Architecture Recovery Augmented With Semantics) | R | 2026, TSE | `Peer-reviewed?` | Abstract |
| A30 | Deductive Software Architecture Recovery via Chain-of-thought Prompting | R | 2024, ICSE-NIER 2024 | `Peer-reviewed?` | Abstract |
| A31 | When Does the Dependency Graph Help Code-to-Architecture Mapping? | R | 2026, arXiv 2610.19769 | `Preprint` | Abstract |
| A32 | Hierarchical structural architectures của ROS 2 bằng LLM agents | G+S | 2026, ICSA-C 2026 (arXiv 2602.18644) | `Peer-reviewed?` | Abstract |
| A33 | Automatic Rule Checking for Microservices (Schneider et al.) | C | 2025, TOSEM | `Peer-reviewed?` | Abstract |
| A34 | CATMA: Conformance Analysis Tool for Microservice Applications | C | 2024, ICSE 2024 Companion (arXiv 2401.09838) | `Peer-reviewed?` | Abstract |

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
| Giới hạn (tác giả, §VI) `[đối chiếu PDF 2026-12-23]` | Rò rỉ dữ liệu huấn luyện (113 repo, 33.43%, tạo/cập nhật sau 2023); độ tin cậy của LLM-as-judge và self-preference bias; chỉ thử một agent (Claude Code); **phần đánh giá bằng người** có mẫu nhỏ nên không kiểm định thống kê (kết quả LLM-judge thì có kiểm định); ground truth là một dataset (Migliorini et al.). *Sửa: bản trước ghi chung là "không kiểm định thống kê", sai.* |

### A02. Code2UML

| Mục | Nội dung |
|---|---|
| Nguồn | Văduva, Andreescu, Oprea, Bâra (Bucharest Univ. of Economic Studies). arXiv [2605.24453](https://arxiv.org/abs/2605.24453), 2026-05-23. Không nêu venue. |
| Bài toán | IR của repository vượt context window của LLM |
| Input → Output | Repo → 7 loại sơ đồ UML (class, component, deployment, sequence, activity, use case, system context) dạng PlantUML |
| Phương pháp | **5 agent** (Planner, Analyzer, Diagram, Corrector, DependencyAnalyzer) trên Claude Agent SDK. Lớp nén IR **deterministic, không dùng LLM**, có trọng số theo độ quan trọng. |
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
| Kết quả | Developer thấy tài liệu "valuable, comprehensible, broadly accurate"; yếu ở sơ đồ, ngữ cảnh mức cao, deployment (abstract). Chi phí $0.35–2.48, trung bình $1.19; thời gian 1m50s–4m26s, trung bình 3m01s mỗi repo (Table IV) `[đối chiếu PDF 2026-12-23]`. |
| Failure | Table III `[đối chiếu PDF 2026-12-23]`: lỗi sơ đồ 32, vấn đề deployment 14, góp ý cải thiện 13, thiếu thông tin 8, mâu thuẫn 6, thừa 1 |
| Artifact | [Zenodo 10.5281/zenodo.18710540](https://doi.org/10.5281/zenodo.18710540) (code, tài liệu sinh ra, prompt, khảo sát) |
| Giới hạn | Developer tự chấm repo của mình; đo cảm nhận, không đo độ đúng khách quan; phần lớn là repo học thuật |

### A04. ArchAgent

| Mục | Nội dung |
|---|---|
| Nguồn | Pan, Mao, Ma, Ling (HiThink Research; USTC). arXiv [2601.13007](https://arxiv.org/abs/2601.13007), 2026-01-19. Trang abs arXiv (kiểm 2026-12-23) chỉ có v1, Comments ghi *"to be published in ICASSP 2026"*; không có journal-ref hay DOI hội nghị. Coi là **tác giả tự khai**, chưa xác nhận được qua proceedings. |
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
| Phương pháp | Enterprise Architect reverse-engineer C++ → class diagram → script chuyển sang PlantUML (deterministic) → GPT-4o chọn core component → GPT-4o sinh state machine (few-shot) |
| Dataset | 2 ví dụ Rhapsody (CoffeeMachine, Dishwasher); ground truth là sơ đồ Rhapsody |
| Đánh giá | Chấm thủ công 9 tiêu chí, ghi số phần tử hallucinated (Table I, II) |
| Failure | GPT-4o chọn thành phần không có trong ground truth (MachineTester, Controller); có transition bịa ở Tank |
| Ý nghĩa | Ví dụ "static analysis trước, LLM sau", nhưng mẫu quá nhỏ để kết luận |
| Artifact `[đối chiếu PDF 2026-12-23]` (ref. [13]) | github.com/ahmadhatahet/generate-software-architecture-description-using-llm |

### A06. The Code of Theseus

| Mục | Nội dung |
|---|---|
| Nguồn | Sas, Mitrović, Barth, Rehm, Salani (IDSIA; DFKI). arXiv [2610.20068](https://arxiv.org/abs/2610.20068) v2. Không nêu venue. |
| Bài toán | Agent có xây lại được thư viện từ tài liệu thiết kế khôi phục từ code không? |
| Phương pháp | Dependency graph do **Arcan** (static analysis) tạo, cố ý không dùng LLM để tránh hallucination (§III-B) + một lời gọi LLM cho mỗi artefact (intent, requirements, kiến trúc C4 bằng Mermaid) |
| Dataset | 10,764 repo (Java, Python, C/C++, C#); rebuild trên 29 thư viện Python của Commit0 |
| Đánh giá | LLM judge (tác giả tự gọi là "uncalibrated", "not ground truth", §V-B); test pass rate; module F1 |
| Kết quả | Tài liệu đầy đủ không tăng đáng kể tỉ lệ test pass (33.7% so với 35.8%) nhưng làm cấu trúc module giống bản gốc hơn (F1 0.54 → 0.63) (abstract) |
| Failure `[đối chiếu PDF 2026-12-23]` | **83% trong 3,666 sơ đồ lỗi là quan hệ tới phần tử mà sơ đồ không khai báo** (không phải lỗi cú pháp; 69% trong số đó phần tử được khai báo ở sơ đồ khác); correctness, abstraction và usefulness bị chấm thấp nhất |
| Artifact | [SasCezar/code-theseus](https://github.com/SasCezar/code-theseus); dataset [HuggingFace](https://huggingface.co/datasets/cezar-sas/code-theseus) |

### A07. CodeWiki

arXiv [2510.24428](https://arxiv.org/abs/2510.24428) (v1 tháng 10/2025, hiện v5). Sinh tài liệu cấp repository kèm sơ đồ kiến trúc và data-flow, 7 ngôn ngữ. Benchmark CodeWikiBench dùng rubric phân cấp lấy từ tài liệu chính thức, **chấm bằng LLM**. Điểm khoảng 68.79% so với DeepWiki 64.06% (abstract v4). Số liệu khác nhau giữa các version. `Abstract`.

### A08. Automated Software Architecture Design Recovery from Source Code Using LLMs

[ECSA 2025](https://conf.researchr.org/details/ecsa-2025/ecsa-2025-call-for-research-papers/7/Automated-Software-Architecture-Design-Recovery-from-Source-Code-Using-LLMs). Đánh giá 4 LLM dùng nguyên bản trên 3 việc: class diagram mức hiện thực, nhận diện pattern, nhận diện architectural style. Abstract: LLM hữu ích cho phần cấu trúc và style, **yếu ở quan hệ giữa class** và pattern chi tiết. Chưa rõ tác giả, chưa có full text. `Abstract`.

### A09. LLM-Assisted Architecture Recovery for ROS 2

Briechle et al. (TU Clausthal). arXiv [2605.20055](https://arxiv.org/abs/2605.20055). **Static extraction deterministic** xác định node ROS 2, sau đó các "agent" LLM dựng sơ đồ component và system (PlantUML). Một case study (BrickByBrick, khoảng 1,500 dòng Python). F1 1.0 mức component, 0.98 mức system (Table 4); cạnh bị thiếu đến từ quan hệ do launch file tạo ra. Mẫu quá nhỏ.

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
| Kết quả khác `[đối chiếu PDF 2026-12-23]` | ArTEMiS GPT-5 average F1 0.81 so với SWATTR 0.80 (SAD↔SAM). Tích hợp vào TransArC: average F1 0.80 → 0.85, average recall 0.77 → 0.87, nhưng weighted recall giảm 0.93 → 0.83. TransArC + ExArch + ArTEMiS: weighted F1 **0.87** (ArDoCode 0.62). *Sửa: bản trước ghi "TransArC + ArTEMiS weighted F1 0.88", sai.* |
| Mâu thuẫn trong paper | SWATTR F1 là 0.80 (§6); con số 0.81 trong abstract là của ArTEMiS. TransArC macro F1: 0.82 (Table 2) và 0.80 (Table 9). **Cần đối chiếu trước khi trích dẫn.** |
| Ý nghĩa | LLM trích xuất **phần tử** kiến trúc đã đạt mức ngang heuristic có model viết tay. Không phát hiện mâu thuẫn. |

### A13. Detecting Inconsistencies in Software Architecture Documentation Using Traceability Link Recovery

Keim, Corallo, Fuchß, Koziolek, **ICSA 2023**, tr. 141–152. Full text: [KIT](https://publikationen.bibliothek.kit.edu/1000158208/150680132), đọc 2026-12-23 (điều kiện C4).

| Mục | Nội dung |
|---|---|
| Bài toán | Mâu thuẫn giữa **SAD dạng văn bản** và **SAM** (PCM/UML). **Không đối chiếu trực tiếp với code.** |
| Loại mâu thuẫn | Chỉ **mức phần tử**: UME (model có, văn bản không nhắc) và MME (văn bản nhắc, model không có). Phần tử là Component/Interface. |
| Cách làm | Dùng kết quả TLR của SWATTR (đã cải tiến: lọc theo ngưỡng, blacklist từ). Mỗi câu SAD được giả định phải truy vết được tới một phần tử model. |
| Dataset | 5 dự án: MediaStore, TeaStore, TEAMMATES, BigBlueButton, JabRef; có SAD hiện tại và SAD cũ (historical). |
| Kết quả | TLR F1 0.81. UME: accuracy 0.93, weighted F1 0.86 (so SAD cũ với model hiện tại). MME: accuracy 0.75 (abstract); trung bình P 0.43 / R 0.56 / F1 0.34 (Table VI, có filter), baseline P 0.09 / R 0.58. |
| Cách đánh giá MME | **Mâu thuẫn nhân tạo:** xóa từng phần tử khỏi model, giữ nguyên văn bản; tác giả thừa nhận có thể không thực tế. |
| Giới hạn (tác giả) | Giả định tên trong văn bản và model giống nhau; tên khác hoặc mơ hồ thì thất bại. Muốn khắc phục "would require the tracing of **relations**", để lại cho tương lai. Giả định SAD và SAM cùng mức trừu tượng. |
| Ý nghĩa với đề tài | Phần "phát hiện mâu thuẫn đặc tả↔code" của đề tài **không trùng** nếu làm ở **mức quan hệ** và đối chiếu với **code** (không qua SAM viết tay). Nhưng phải so với ArDoCo ở mức phần tử. Precision MME thấp (0.43) cho thấy bài toán chưa bão hòa. Một khóa luận cử nhân ở KIT thử LLM-only cho việc này, đạt F1 tối đa 49% ([trang ArDoCo](https://mcse.kastel.kit.edu/projects_ardoco.php), chưa đọc). |

### A14. LiSSA

Fuchß et al., **ICSE 2025**. RAG cho truy vết tổng quát: requirements→code, documentation→code, SAD→SAM. Phân loại bằng LLM tốt hơn chỉ retrieval ở cả 3 task. Code: [codeberg.org/ardoco/lissa](https://codeberg.org/ardoco/lissa); Zenodo 10.5281/zenodo.14714706. `Abstract`.

---

## Thẻ chi tiết: dòng R (architecture recovery cổ điển)

### A15. SARIF

Zhang, Xu, Liu, Chen, Sun, Qiu, Liu. **ESEC/FSE 2023**, DOI 10.1145/3611643.3616285, arXiv [2311.04643](https://arxiv.org/abs/2311.04643). Kết hợp ba nguồn thông tin (dependency, text trong code, cấu trúc thư mục), đánh trọng số theo chất lượng từng nguồn. So với 9 kỹ thuật trên 9 hệ thống có ground truth: **tốt hơn baseline mạnh nhất trung bình 36.1%**. Artifact: github.com/anonymous2f4a9d/SARIF_FSE23 (repo ẩn danh từ lúc review, **chưa kiểm tra còn tồn tại không**). `Abstract`.

### A16. SemRef

Xem [P26](../../../luu-tru/repository-understanding/02-ma-tran-paper.md#p26-semantic-enhanced-automatic-refinement-of-architecture-recovery-results-using-llms-semref). Dùng GPT-4o-mini tinh chỉnh kết quả của 8 công cụ (có SARIF), MoJoFM trung bình 0.39 → 0.67 trên 9 hệ thống. Artifact Zenodo 16150876.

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
| Kết quả | Precision 0.93, recall 0.85 trên tập kiểm định (abstract). Theo loại (Table 5) `[đối chiếu PDF 2026-12-23]`: service 0.99/1.00; information flow **0.96/0.84 trên validation set** (app 8–17), **0.92/0.84 trên cả 17 app**. So sánh trên 17 app (Table 7) `[đối chiếu PDF 2026-12-23]`: Code2DFD 0.94/0.88; MicroDepGraph 0.99/0.58; Prophet 0.61/0.15. |
| Failure `[đối chiếu PDF 2026-12-23]` | Sai chiều luồng dữ liệu (GT lấy chiều theo nguồn của data asset); database chỉ có căn cứ mơ hồ; một database có hai tên; extractor sai cho ZooKeeper |
| Artifact | Tool: [tuhh-softsec/code2DFD](https://github.com/tuhh-softsec/code2DFD); dataset: [microSecEnD](https://tuhh-softsec.github.io/microSecEnD/), Zenodo 10.5281/zenodo.7714926 (xác nhận qua Zenodo API 2026-12-23) |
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
| Kết quả | Abstract: nhận diện component tốt hơn hẳn khôi phục cạnh; **edge hallucination là lỗi cấu trúc chính**. `[đối chiếu PDF 2026-12-23]`: Edge F1 không quá 0.1758 (OpenHands), NodeCov 0.6694–0.8490; edge hallucination 39.1% lỗi (23,820), node hallucination 30.2%; trong 233 cạnh thiếu được gán nhãn, 27.9% không suy ra được từ SRS. |
| Artifact | [figshare](https://figshare.com/s/01f0a5fb6243a6a60f23). Công cụ tải tự động bị chặn (403/chống bot); người dùng tải tay ngày 2026-12-23, phần thống kê tái lập được ([pilot/06](../pilot/06-artifact-subscription.md)). Xem [06 §3](06-khao-sat-multi-agent-diagram.md#3-audit-artifact-r2abench-và-archview-2026-12-23) |
| Ý nghĩa | Khung đánh giá nhiều tầng có thể tham khảo; nhưng input là yêu cầu, không phải code |

### A21. text2uml

Bản ghi [Zenodo 19599470](https://zenodo.org/records/19599470) (tháng 4/2026) của Calamo, Mecella (Sapienza), Snoeck (KU Leuven): "Text2UML results with Golden UML Dataset". Một benchmark domain modeling (arXiv [2608.15255](https://arxiv.org/abs/2608.15255)) trích prompt của nhóm này (text → class diagram PlantUML). **C3 (2026-12-23):** bản ghi Zenodo là **dataset + kết quả** (license CC-BY-4.0, 2 file zip), không có mô tả hay publication liên kết. Có một repo [IlKaiser/text2uml](https://github.com/IlKaiser/text2uml) tự mô tả là companion cho paper "Assessing the Suitability of LLMs in Generating UML Class Diagrams as Conceptual Models"; **chưa tìm thấy paper đó** và chưa xác nhận repo này là của cùng nhóm. Kết luận: NL→class diagram (domain model), **ngoài phạm vi** đề tài.

### A22. UMLBot

Chỉ có [trang tài liệu dự án](https://uabgh-emerging-technologies.github.io/UMLBot/): chatbot sinh và sửa sơ đồ PlantUML từ mô tả, mặc định gpt-4o-mini, có bước validate và auto-repair cú pháp. **C3 (2026-12-23):** repo [GitHub](https://github.com/UABGH-Emerging-Technologies/UMLBot) (AGPL-3.0, tạo 2025-09, 2 sao); README ghi code "released in conjunction with publication submission to SoftwareX", nhưng **chưa tìm thấy bài đã xuất bản**. Input là mô tả văn bản, không phải code. Kết luận: công cụ, **ngoài phạm vi**, không dùng làm baseline.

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
| Ý nghĩa | Chấm **deterministic**, có baseline đơn giản. Baseline rule-based gần bằng LLM tốt nhất. Giới hạn: codebase tổng hợp, một template, tên file trung tính. |
| Artifact | [che-shr-cat/tocs](https://github.com/che-shr-cat/tocs) |

### A25. Does the Agent's Map Match the Territory?

Xem [P25](../../../luu-tru/repository-understanding/02-ma-tran-paper.md#p25-does-the-agents-map-match-the-territory-architectural-claims-in-ai-agent-context-files). Kiểm tra quy tắc dependency trong AGENTS.md/CLAUDE.md bằng **import checker tĩnh**: 29% (54/184) quy tắc bị code vi phạm. Một ví dụ kiểm chứng khẳng định kiến trúc bằng static analysis.

### A26. LLM phát hiện vi phạm architectural decision

arXiv [2602.07609](https://arxiv.org/abs/2602.07609); trang researchr ghi được nhận ở ICSA 2026 với tên "Evaluating Large Language Models for Detecting Architectural Design Rules Violations". 980 ADR trong 109 repo GitHub; một LLM sàng lọc, ba LLM khác kiểm tra lại. `Abstract`.

### Bổ sung từ tìm kiếm citation graph (C2, 2026-12-23)

Nguồn: Semantic Scholar API (bài trích dẫn TransArC: 24; ArchView: 4; CIAO: 2; Code2UML: 2; R2ABench: 1; Who's Who: lỗi rate-limit) và 3 lượt tìm kiếm từ khóa. Chỉ đọc abstract, trừ luận văn Lund.

| Công trình | Liên quan | Khác đề tài ở đâu |
|---|---|---|
| **Wirtén & Dahl, "Generating High Quality Visualization of Software Architecture using Multi-Agent AI"**, luận văn thạc sĩ Lund, LU-CS-EX 2026-42 ([record](https://lup.lub.lu.se/student-papers/search/publication/9244734)). Đã đọc abstract + tìm từ khóa trong full text | **Gần nhất về hình thức:** multi-agent sinh và *review* sơ đồ kiến trúc từ code, output draw.io | Chỉ input code; đánh giá **chất lượng bố cục** bằng thang điểm phạt do chính tác giả chấm, trên chương trình có kích thước thay đổi (cấu hình persona). Không gắn evidence, không kiểm chứng cạnh, không baseline single-agent. Kết luận của tác giả: chưa đủ tin cậy để thay thế cách làm thủ công |
| AgenticAKM (arXiv [2602.04445](https://arxiv.org/abs/2602.04445)) | Agent Extraction/Retrieval/Generation/**Validation** cho architecture recovery | Output là ADR, đánh giá bằng user study 29 repo |
| Collaborative LLM Agents for C4 (arXiv [2510.22787](https://arxiv.org/abs/2510.22787)) | Multi-agent sinh C4; kiểm tra deterministic cú pháp và luật C4 | Input là yêu cầu, không phải code; 5 bài |
| RADIANT (arXiv [2607.16708](https://arxiv.org/abs/2607.16708)) | Multi-agent sinh model có trace link mức phần tử và kiểm chứng hình thức | Từ yêu cầu, hệ thống safety-critical |
| AEGIS (arXiv [2611.30093](https://arxiv.org/abs/2611.30093)), BTAE (arXiv [2611.40640](https://arxiv.org/abs/2611.40640)), ARDoCo Tool Landscape (arXiv 2606.28064) | Trích TransArC; traceability requirement→code, governance cho coding agent, công cụ ArDoCo | Không sinh sơ đồ kiến trúc |

*Nguồn bổ sung về multi-agent × sơ đồ (luận văn BTH, MAAD, Grabowski, NOMAD, Capability Equalizer, ArchBench, MAS-ProVe) được ghi tại [06-khao-sat-multi-agent-diagram](06-khao-sat-multi-agent-diagram.md), không lặp lại ở đây.*

**Kết luận C2:** chưa thấy công trình nào làm đủ bộ "sinh sơ đồ kiến trúc từ code + đặc tả NL, gắn evidence từng cạnh, kiểm chứng deterministic, so với single-agent". Phát hiện 1 trong [00](../00-tom-tat.md) được giữ nguyên, độ tin cậy tăng nhẹ. Giới hạn: Semantic Scholar chưa index đủ bài tháng 11–12/2026, và luận văn hoặc tool trong ngành có thể chưa lên arXiv.

### Bổ sung đợt 2 từ citation graph (C2b, 2026-12-23)

Nguồn: Semantic Scholar API. Hạt giống là 35 mã arXiv trong file này và file 06. Lấy cả bài được trích lẫn bài trích dẫn, xếp hạng theo số hạt giống nối tới, lọc từ khóa còn 590 bài. Cách làm theo kiểu Connected Papers; trang Connected Papers không đọc được bằng công cụ. Chỉ đọc abstract. Venue và DOI lấy từ metadata Semantic Scholar, chưa mở trang nhà xuất bản nên ghi `Peer-reviewed?`.

| ID | Công trình | Liên quan | Khác đề tài ở đâu |
|---|---|---|---|
| A27 | El Outmani, Hatahet, Osterholz, Rausch, Shenoy (TU Clausthal), ICSA-C 2026 (22–26/6/2026), tr. 534–541, DOI 10.1109/ICSA-C68850.2026.00097 | **Gần nhất về mục tiêu:** sinh gói tài liệu kiểu C4/arc42 từ repo, component và quan hệ có trace link về bằng chứng trong repo. So 4 mức đưa kiến thức vào: T0 chỉ artifact, T1 thư viện kiến thức chung, T2 dữ kiện riêng của dự án, T3 tương tác có giới hạn với chuyên gia. Baseline đăng ký trước: SARIF (A15), SemArc (A29); có nghiên cứu với chuyên gia công nghiệp | Stage 1, **chưa có kết quả**. **Closed access**: Unpaywall, OpenAlex, Semantic Scholar đều ghi closed (kiểm 2026-12-23); IEEE và ResearchGate chặn công cụ (403). Chưa biết bước kiểm evidence là deterministic hay do LLM, có multi-agent không: đây là hai điểm quyết định khác biệt với đề tài. Cùng nhóm với A05 (Hatahet) và A09/A32 (Briechle). Cách lấy: thư viện trường qua IEEE Xplore, nhờ GVHD, hoặc email tác giả |
| A28 | Dokovic, Rakocevic (Mälardalen University), luận văn thạc sĩ 15 tín chỉ, 2026-10-11; Cicchetti là examiner, không phải đồng tác giả. [Full text DiVA](https://mdu.diva-portal.org/smash/get/diva2:2115043/FULLTEXT01.pdf), dữ liệu Zenodo 10.5281/zenodo.23298354 | Sinh sơ đồ C4 mức C2, C3 bằng PlantUML từ 3 dự án Java (jhipster 4.5K LOC, spring-boot-admin 15K, maven 84K), 3 model (GPT-4.1 mini, nano, Gemini 2.5 Flash), 3 input (chỉ code, chỉ Spoon, cả hai), mỗi điều kiện 10 lần: 810 sơ đồ. Đo **độ ổn định** giữa các lần chạy (Jaccard node/cạnh). Kết quả: chỉ 4/27 điều kiện C2 cho cùng sơ đồ cả 10 lần dù temperature 0; thêm Spoon không làm ổn định hơn có ý nghĩa thống kê (C2 edge 0.60 → 0.71, p Holm 0.99), hướng tác động khác nhau theo model; C3 bị trần ở 2 dự án nhỏ; khác biệt giữa các lần là cấu trúc, không phải tên (chuẩn hoá tên đổi ≤ 0.032); 3.7% sơ đồ lặp phần tử hàng chục lần mà vẫn đúng cú pháp | **Không đo độ đúng**; tự ghi cần reference architecture (mục 8.6–8.7, future work). Grounding chỉ là nhét Spoon vào prompt, không kiểm lại output. Container = nhóm package, không phải đơn vị deploy. Nhóm đã chạy bộ kiểm trên 540 sơ đồ C3 của họ: xem [ngoai-dokovic-c3](../pilot/ngoai-dokovic-c3/README.md) |
| A29 | SemArc: Zhao, Jin, Zhang et al., TSE 2026, DOI 10.1109/TSE.2025.3620670 | LLM hiểu ngữ nghĩa code và kiến trúc, dùng pattern kiến trúc làm kho tri thức, thêm dependency ngầm, clustering lấy component làm neo. 15 hệ thống C/C++, Java, Python; hơn 7 baseline trung bình 32 điểm phần trăm | Recovery dạng clustering (module), không sinh quan hệ có evidence. Ứng viên baseline mới cho phần module |
| A30 | Rukmono, Ochoa, Chaudron, ICSE-NIER 2024, DOI 10.1145/3639476.3639776 | Recovery từ trên xuống: định nghĩa reference architecture rồi phân loại đơn vị code bằng chain-of-thought | Proof of concept với GPT-4, không có GT lớn |
| A31 | Jabeen, Ericsson, Nordqvist, arXiv 2610.19769 | Ánh xạ file → module là node classification bán giám sát trên đồ thị dependency đa quan hệ (GCN, GAT), tự huấn luyện từ ít nhãn | Cần nhãn ban đầu; không sinh quan hệ giữa component |
| A32 | Benchat, Briechle, Chanchad et al., ICSA-C 2026, arXiv 2602.18644 | Pipeline recovery theo blueprint, dùng LLM agents, dựng kiến trúc phân cấp của ROS 2 từ code và launch file | Cùng nhóm với A09. Chỉ ROS 2 |
| A33 | Schneider, Quéval, Milánkovich et al., TOSEM 2025, DOI 10.1145/3771275 | Kiểm tra luật bảo mật kiến trúc trên mô hình microservice; mỗi phán quyết kèm **bằng chứng từng bước** truy về artifact trong code. Cùng nhóm Code2DFD (A18) | Kiểm luật bảo mật trên mô hình có sẵn, không kiểm sơ đồ do LLM sinh. Gần với bộ kiểm của nhóm về cách trả bằng chứng |
| A34 | Cao, Schneider, Díaz Ferreyra et al., ICSE 2024 Companion, arXiv 2401.09838 | Phát hiện chỗ deployment và implementation của microservice không khớp nhau, hiển thị và gợi ý cách giải thích | Tool demo; so deployment với code, không so sơ đồ |

**Tổng quan nên trích ở related work:** Esposito et al., "Generative AI for Software Architecture" (JSS, arXiv [2503.13310](https://arxiv.org/abs/2503.13310)); Schmid, Hey et al., "Software Architecture Meets LLMs: A Systematic Literature Review" (arXiv [2505.16697](https://arxiv.org/abs/2505.16697), 18 bài). Bổ sung cho A17: Lutellier et al. có bản hội nghị ICSE 2015 (DOI 10.1109/ICSE.2015.136), dùng dependency chính xác để so kỹ thuật recovery.

**Kết luận sau C2b:** A27 thu hẹp khoảng trống. Đã có người đăng ký nghiên cứu sinh tài liệu kiến trúc từ repo có evidence grounding và traceability. Theo abstract, A27 chưa có kiểm chứng deterministic từng cạnh trong vòng sinh và chưa so multi-agent với single-agent, nên phần đó vẫn chưa thấy ai làm. Khi viết đóng góp phải trích A27 và nêu khác biệt. A28 đã đọc toàn văn: kết luận "grounding không giúp" của nó chỉ nói về độ ổn định; khi đo độ đúng trên chính dữ liệu của nó, đưa kết quả phân tích code vào làm recall tăng từ 0.205 lên 0.703 ([ngoai-dokovic-c3](../pilot/ngoai-dokovic-c3/README.md)).

### Nhu cầu người dùng và công cụ cùng hướng (tìm 2026-12-23)

Nguồn: tìm trên web (Hacker News, diễn đàn, blog, GitHub), khoảng 2024–2026. Không phải bài báo, nên không đánh mã A. Các trang dưới đây đã được mở và đọc, trừ những chỗ có ghi chú khác. Đây là bằng chứng có thật nhưng rời rạc, không phải khảo sát có hệ thống.

**N1. Người dùng thật phàn nàn về sơ đồ hoặc tài liệu do AI sinh**

| Thời điểm | Nguồn | Ai | Nội dung |
|---|---|---|---|
| 12/2024 | [HN Show HN: GitDiagram](https://news.ycombinator.com/item?id=42521769) (222 điểm, 62 bình luận) | Người dùng, tác giả repo | "erroneous and missed connections limit their usefulness" (có ví dụ một quan hệ không có thật và một import bị sót); chính tác giả repo cedit nói sơ đồ "missing a few connections"; GitDiagram chỉ đọc cây thư mục và README; repo lớn (linux, llvm, nixpkgs) báo lỗi ">200k tokens". Cũng có người khen là sơ đồ đúng ở mức tổng quan |
| 12/2024 | [Reddit r/softwarearchitecture, luồng Swark](https://pol1.lr.ggtyler.dev/r/softwarearchitecture/comments/1h49nqj/swark_automatic_architecture_diagrams_from_code/m02p846/?context=3) | Người dùng | Với một repo C++, Copilot chỉ xử lý được 82/1000 file vì giới hạn token, nên sơ đồ thiếu phụ thuộc. **Chỉ thấy qua đoạn trích của công cụ tìm kiếm; mở trang thì bị timeout** |
| 08/2025 | [HN: DeepWiki](https://news.ycombinator.com/item?id=45011615) | Người bảo trì OSS | "caught DeepWiki hallucinating pretty convincingly far more than once"; với LLVM: "incomplete to just plain incorrect" |
| 11/2025 | [HN: DeepWiki](https://news.ycombinator.com/item?id=45884860) | Người bảo trì repo codebook | "so wrong in every section… The generated diagrams make no sense… It's also outdated". Một ví dụ bị người khác phản bác |
| 04/2026 | [Diễn đàn OpenWrt](https://forum.openwrt.org/t/important-consideration-deepwiki-ai-generated-docs-may-contain-inaccuracies/249471) | Người bảo trì nhiều package | DeepWiki "frequently produces hallucinations", đưa "misleading architecture or dependency information", không tự cập nhật khi repo đổi |

**N2. Khảo sát về tài liệu kiến trúc lỗi thời**

| Nguồn | Loại | Mẫu | Kết quả |
|---|---|---|---|
| Anthony, Berntsson, Santilli, Wohlrab, "We're Drifting Apart", ICSA 2024 ([PDF](https://rebekkaa.github.io/files/2024_ICSA.pdf)) | Học thuật, đã đọc PDF | Phỏng vấn 11, khảo sát 63 lập trình viên | 64% đồng ý "Having outdated documentation is a big problem for us"; 85% cho rằng tài liệu kém làm code dễ lệch kiến trúc; 66% cho rằng drift gây vấn đề chất lượng. Người được phỏng vấn P7: "nothing [in the code] matches the documentation" |
| [IcePanel State of Software Architecture 2025](https://icepanel.io/blog/state-of-software-architecture-survey-2025) (đăng 01/2026) | Bên bán công cụ | 75 người | "Keeping documentation up to date was overwhelmingly the biggest challenge". Bài không ghi phần trăm |
| [Khảo sát vFunction 2025](https://www.businesswire.com/news/home/20250429304389/en/New-Survey-While-63-of-Companies-Claim-Sound-Software-Architecture-Practices-Over-Half-Face-Project-Delays-and-Security-Risks-Observed-Alongside-Architectural-Misalignment) | Bên bán công cụ | Hơn 600 người | 56% có tài liệu không khớp với kiến trúc đang chạy. **Chỉ thấy qua đoạn trích của công cụ tìm kiếm; trang gốc trả 403** |
| CIAO (A03), khảo sát người dùng | Học thuật | 22 lập trình viên | Phần tài liệu sát code được đánh giá chính xác cao hơn phần diễn giải. Đây là cảm nhận của người dùng, không phải đo độ đúng |

**N3. Công cụ kiểm sơ đồ bằng code (đối thủ trực tiếp)**

| Công cụ | Thời điểm | Kiểm gì | Giới hạn |
|---|---|---|---|
| [Arrowproof](https://github.com/ahmtsahin/arrowproof) | [Show HN](https://hnshowcase.com/post/49933793/arrowproof-check-an-llm-drawn-architecture-diagram-against-y) 10/2026; 4 sao, MIT | Từng quan hệ trên sơ đồ Excalidraw: verified, gián tiếp, ngược chiều, không có trong code; liệt kê import có trong code mà sơ đồ không vẽ | **Chỉ đọc import**, tự ghi "HTTP calls, queues, dependency injection and imports with computed names are not visible". Chỉ Python và JS/TS. Đánh giá chỉ có 1 ví dụ là Flask |
| [archproof](https://github.com/NebulaTris/archproof) | 2026; 4 sao, MIT | Quan hệ có dòng code làm bằng chứng; so sơ đồ có sẵn với code, báo quan hệ ngược chiều hoặc thiếu | Python, JS/TS, Go. Đánh giá là 1 bản demo (2/5 quan hệ sai, thiếu 7) |
| [arch-drift](https://github.com/stmic168/arch-drift/pull/18) | PR merge 11/2026 | Quan hệ cấm, quan hệ hoặc thành phần chưa có trong tài liệu | Đánh giá thử nhỏ, ghi "5 TP / 27 FP" |
| [CodeBoarding](https://news.ycombinator.com/item?id=44737689) | Show HN 07/2025 | Kiểm phân tích của LLM với control-flow graph của static analysis | Không có số đo |
| [Archify](https://github.com/tt-a1i/archify) | 2026 | Node phải tồn tại trong repo ([Better Stack](https://betterstack.com/community/guides/ai/archify-architecture/)); có chẩn đoán dependency thiếu trên sơ đồ | Theo README, không có bước kiểm từng quan hệ. Không công bố số đo |

GitDiagram và Swark (đề xuất ngày 30/10, nhóm công cụ bên ngoài): theo README, cả hai chỉ sinh Mermaid và không kiểm quan hệ với code.

**Kết luận:**
- Nhu cầu có thật, và có bằng chứng từ người dùng (N1, N2).
- **Kiểm sơ đồ bằng import không còn mới** (N3, chủ yếu xuất hiện trong 10–11/2026). Các công cụ trên chưa có ba thứ:
  1. Quan hệ không đi qua import (URL, config, profile, messaging). Đây là vùng mọi công cụ hụt, theo phát hiện 4.6 trong [TOM-TAT-NHANH](../../../TOM-TAT-NHANH.md).
  2. Java/Spring.
  3. Đánh giá có số liệu trên nhiều repo.
- Khi viết đóng góp phải trích Arrowproof và archproof, rồi nêu khác biệt theo ba điểm trên.
- **Đối thủ thứ hai là chính coding agent.** Thí nghiệm cùng ngày ([kiem-so-do](../pilot/kiem-so-do/README.md), [class](../pilot/kiem-so-do/class/README.md)) cho thấy:
  - Mức service, sơ đồ chủ repo apollo và mall: nhờ Claude Code kiểm (V0) đúng 27/28; bộ kiểm chỉ import kiểu Arrowproof 14/28; bộ kiểm Spring của nhóm 15/28.
  - Cấp class, 4 sơ đồ Dokovic: V0 và `build_gt.py` cùng 118/125 theo nhãn Spoon; 7 chỗ V0 lệch nhãn đều là lệch quy ước.
  - Vậy điểm khác biệt (1)–(3) đứng được khi so với Arrowproof, nhưng **không đứng được khi so với "nhờ agent kiểm"** ở cỡ sơ đồ đã thử (đến 48 quan hệ, n = 1). Chỗ agent còn hở: không biết bản build mặc định (quan hệ Eureka ở apollo), chưa đo độ ổn định, chưa thử sơ đồ lớn.

### Ngoài phạm vi nhưng có liên quan

- **Hallucinated Coupling** (arXiv [2512.04273](https://arxiv.org/abs/2512.04273)): dùng AST kiểm tra code do LLM sinh có import vi phạm layering không. Về sinh code, không phải sơ đồ; mẫu rất nhỏ (n = 5).
- **Clean Architecture conformance** (MDPI *Computers*, 2026): framework lai, static evidence + rubric + LLM, dựa trên reflexion model. Chỉ thấy snippet.
- **Recovering architecture intent from work items** (arXiv [2608.28403](https://arxiv.org/abs/2608.28403)): sinh C4 từ work item agile, không từ code.
