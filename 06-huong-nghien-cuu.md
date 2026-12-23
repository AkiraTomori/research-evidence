# Các hướng nghiên cứu

[← Về trang chính](RESEARCH_CONTEXT.md)

Mỗi hướng mới thêm một mục theo mẫu dưới đây; mục chưa biết ghi `TBD`. Nội dung chi tiết nằm ở thư mục khám phá; file này chỉ giữ tóm tắt và liên kết.

```markdown
### <Tên hướng>

| Mục | Nội dung |
|---|---|
| Vấn đề nghiên cứu | `TBD` |
| Paper / hệ thống đã đề cập | `TBD` |
| Baseline / benchmark | `TBD` |
| Source code cần kiểm tra | `TBD` |
| Khả năng tái lập | `Not verified` |
| Research gap tiềm năng | `Needs investigation` |
| Câu hỏi còn mở | `TBD` |
```

## Domain: Architecture Recovery & sinh sơ đồ kiến trúc

WP01 ngày 2026-12-23: [kham-pha/architecture-recovery/](kham-pha/architecture-recovery/00-tom-tat.md). Đây là bước đào sâu nhánh F của domain Repository Understanding bên dưới. Trạng thái mọi hướng: `Exploring`. Chưa chọn hướng nào.

### G1. Kiểm chứng quan hệ trong sơ đồ kiến trúc do LLM sinh bằng evidence tất định

| Mục | Nội dung |
|---|---|
| Vấn đề nghiên cứu | Bao nhiêu quan hệ trong sơ đồ LLM sinh ra là không có căn cứ trong code; kiểm chứng tất định có giảm được không |
| Paper / hệ thống đã đề cập | Code2UML, ArchView, CIAO, R2ABench, ToCS, Code2DFD ([ma trận](kham-pha/architecture-recovery/wp01/01-ma-tran-tai-lieu.md)) |
| Baseline / benchmark | CIAO, ArchView (LLM); Code2DFD, MicroDepGraph (static); ground truth microSecEnD (17 app Java, truy vết file/dòng) |
| Source code cần kiểm tra | github.com/tuhh-softsec/code2DFD; Zenodo 18710540 (CIAO); Zenodo 18772573 (ArchView) |
| Khả năng tái lập | `Not verified` |
| Research gap tiềm năng | `Needs investigation`: [G1](kham-pha/architecture-recovery/wp01/03-phan-tich-gap-so-bo.md) |
| Câu hỏi còn mở | Static analysis thuần đã đủ tốt chưa? Nhóm TUHH đã thử LLM trên microSecEnD chưa? |
| Cập nhật WP02 (2026-12-23) | Code2DFD tái lập một phần: edge P 0.975 / R 0.753 → static chính xác nhưng bỏ sót ~25% cạnh. Code2UML đã kiểm chứng tất định cạnh class diagram → G1 thu hẹp thành **G1a** (quan hệ kiến trúc giữa service) và **G1b** (association chưa phân xử). [Báo cáo WP02](kham-pha/architecture-recovery/wp02/00-bao-cao-wp02.md) |
| Cập nhật pilot (2026-12-23) | B1/B2 (Claude sonnet) trên 3 app: không bịa thành phần, 195/195 evidence trỏ đúng file:dòng có thật; lỗi chính là chiều mũi tên, đặt tên, cạnh gián tiếp. Gợi ý (giả thuyết): giá trị của G1a nằm ở kiểm chứng *nội dung* evidence và phân loại cạnh trực tiếp/gián tiếp, chưa phải ở P/R. Xem [pilot](kham-pha/architecture-recovery/pilot/00-ket-qua-pilot.md) |

### G3. Đối chiếu tài liệu↔code ở mức quan hệ

| Mục | Nội dung |
|---|---|
| Vấn đề nghiên cứu | Tài liệu nói có quan hệ mà code không có, hoặc ngược lại |
| Paper / hệ thống đã đề cập | ArDoCo, TransArC, ExArch, ArTEMiS, LiSSA, Agent's Map vs Territory |
| Baseline / benchmark | Benchmark ArDoCo 5 dự án (MediaStore, TeaStore, TEAMMATES, BigBlueButton, JabRef) |
| Source code cần kiểm tra | github.com/ArDoCo/Replication-Package-ICSE24_Recovering-Trace-Links-Between-Software-Documentation-And-Code (khoảng 50 GB) |
| Khả năng tái lập | `Not verified` |
| Research gap tiềm năng | `Needs investigation`: [G3](kham-pha/architecture-recovery/wp01/03-phan-tich-gap-so-bo.md) (rủi ro trùng lặp cao) |
| Câu hỏi còn mở | ArDoCo đã phát hiện mâu thuẫn ở mức quan hệ chưa? |

G2 (benchmark có truy vết) và G4 (mức trừu tượng): xem [03-gap](kham-pha/architecture-recovery/wp01/03-phan-tich-gap-so-bo.md).

## Domain: Repository Understanding

Khảo sát DISCOVER ngày 2026-12-11: [kham-pha/repository-understanding/](luu-tru/repository-understanding/00-tom-tat.md). Trạng thái mọi hướng: `Exploring`. Chưa chọn hướng nào.

### D1. Task-aware repository context retrieval

| Mục | Nội dung |
|---|---|
| Vấn đề nghiên cứu | Chọn chiến lược retrieval và quyết định từ chối theo loại task (trace, review comment, PR intent, issue) |
| Paper / hệ thống đã đề cập | Agent Retrieval Bench, Practical Code RAG at Scale, Skip the Compressor ([ma trận](luu-tru/repository-understanding/02-ma-tran-paper.md)) |
| Baseline / benchmark | ARB (lexical, BM25, RepoMap, embedding) |
| Source code cần kiểm tra | github.com/eyuansu62/agent-retrieval-bench |
| Khả năng tái lập | `Not verified` (theo tài liệu: baseline lexical chạy CPU) |
| Research gap tiềm năng | `Needs investigation`: [G1, G2](luu-tru/repository-understanding/05-ung-vien-gap.md) |
| Câu hỏi còn mở | Khác biệt theo task có thật ra là khác biệt theo repo không? |

### D2. Evidence-grounded repository comprehension

| Mục | Nội dung |
|---|---|
| Vấn đề nghiên cứu | Khẳng định trong câu trả lời về repository có được code hỗ trợ đúng không; kiểm chứng tự động |
| Paper / hệ thống đã đề cập | SWE-QA, RepoProbe, DeepRepoQA, RepoEviQA, StackRepoQA, Deep Agentic Search |
| Baseline / benchmark | SWE-QA (direct/RAG/agent), RepoProbe, DeepRepoQA |
| Source code cần kiểm tra | github.com/peng-weihan/SWE-QA-Bench, github.com/peng-weihan/DeepRepoQA |
| Khả năng tái lập | `Not verified` (cần API) |
| Research gap tiềm năng | `Needs investigation`: [G3](luu-tru/repository-understanding/05-ung-vien-gap.md) |
| Câu hỏi còn mở | Tỉ lệ trích dẫn sai thực tế là bao nhiêu (chưa ai đo)? |

### D3. Temporal & version-aware repository understanding

| Mục | Nội dung |
|---|---|
| Vấn đề nghiên cứu | Context, index, tài liệu lỗi thời hoặc trộn revision làm sai output |
| Paper / hệ thống đã đề cập | When Retrieval Hurts Code Completion, Revision-Consistent Code Context, Agent's Map vs Territory, AOCI |
| Baseline / benchmark | Harness stale-context (chưa công khai, tự xây lại được); Codetrip |
| Source code cần kiểm tra | github.com/mengshi02/codetrip |
| Khả năng tái lập | `Not verified` |
| Research gap tiềm năng | `Needs investigation`: [G4](luu-tru/repository-understanding/05-ung-vien-gap.md) (rủi ro trùng lặp với future work của tác giả) |
| Câu hỏi còn mở | Stale index có làm hại QA và localization không? |

### D4. Change ripple / co-change localization (hướng mới)

| Mục | Nội dung |
|---|---|
| Vấn đề nghiên cứu | Agent bỏ sót file phải đổi cùng nhau (tài liệu, config, test, file mới) |
| Paper / hệ thống đã đề cập | Exploration Structure for Multi-File Change Localization, TDAD, ARB `edit2ripple` |
| Baseline / benchmark | ARB `edit2ripple` (58 mẫu); TDAD |
| Source code cần kiểm tra | github.com/eyuansu62/agent-retrieval-bench, github.com/pepealonso95/TDAD |
| Khả năng tái lập | `Not verified` |
| Research gap tiềm năng | `Needs investigation`: [G5](luu-tru/repository-understanding/05-ung-vien-gap.md) |
| Câu hỏi còn mở | Corpus ARB có giữ git history để tính co-change không? |

## Benchmark và baseline đã được nêu tên

Chi tiết license, yêu cầu và phân loại tái lập: [danh mục](luu-tru/repository-understanding/03-danh-muc-repo-benchmark.md).

| Tên | Hướng liên quan | Là benchmark hay baseline? | Paper | Source code | Trạng thái chạy |
|---|---|---|---|---|---|
| Agent Retrieval Bench | D1, D4 | Benchmark + baseline | arXiv 2607.24882 | github.com/eyuansu62/agent-retrieval-bench | Not run |
| SWE-QA | D2 | Benchmark + baseline | Findings ACL 2026 | github.com/peng-weihan/SWE-QA-Bench | Not run |
| RepoProbe | D2 | Benchmark | ASE 2026 (arXiv 2608.04783) | github.com/Tencent-Hunyuan/RepoProbe | Not run |
| DeepRepoQA | D2 | Baseline | arXiv 2608.24221 | github.com/peng-weihan/DeepRepoQA | Not run |
| IssueLoc-Bench | D1 | Benchmark + runner | arXiv 2608.29675 | github.com/mohammad-nour-alawad/IssueLoc-bench | Not run |
| Stale-context harness | D3 | Harness diagnostic | arXiv 2605.14478 | Chưa công khai | Not run |
| TDAD | D4 | Baseline | arXiv 2603.17973 | github.com/pepealonso95/TDAD | Not run |
| Aider RepoMap | D1 | Baseline (công cụ) | — | github.com/Aider-AI/aider | Not run |

## Giả thuyết

Năm giả thuyết HF01–HF05 (chưa kiểm chứng) được ghi tại [phân tích failure](luu-tru/repository-understanding/04-phan-tich-that-bai.md#giả-thuyết-hypothesized-cần-thí-nghiệm).
