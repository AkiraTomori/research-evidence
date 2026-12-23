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

## Domain: Repository Understanding

Khảo sát DISCOVER ngày 2026-12-11: [kham-pha/repository-understanding/](kham-pha/repository-understanding/00-tom-tat.md). Trạng thái mọi hướng: `Exploring`. Chưa chọn hướng nào.

### D1. Task-aware repository context retrieval

| Mục | Nội dung |
|---|---|
| Vấn đề nghiên cứu | Chọn chiến lược retrieval và quyết định từ chối theo loại task (trace, review comment, PR intent, issue) |
| Paper / hệ thống đã đề cập | Agent Retrieval Bench, Practical Code RAG at Scale, Skip the Compressor ([ma trận](kham-pha/repository-understanding/02-ma-tran-paper.md)) |
| Baseline / benchmark | ARB (lexical, BM25, RepoMap, embedding) |
| Source code cần kiểm tra | github.com/eyuansu62/agent-retrieval-bench |
| Khả năng tái lập | `Not verified` (theo tài liệu: baseline lexical chạy CPU) |
| Research gap tiềm năng | `Needs investigation`: [G1, G2](kham-pha/repository-understanding/05-ung-vien-gap.md) |
| Câu hỏi còn mở | Khác biệt theo task có thật ra là khác biệt theo repo không? |

### D2. Evidence-grounded repository comprehension

| Mục | Nội dung |
|---|---|
| Vấn đề nghiên cứu | Khẳng định trong câu trả lời về repository có được code hỗ trợ đúng không; kiểm chứng tự động |
| Paper / hệ thống đã đề cập | SWE-QA, RepoProbe, DeepRepoQA, RepoEviQA, StackRepoQA, Deep Agentic Search |
| Baseline / benchmark | SWE-QA (direct/RAG/agent), RepoProbe, DeepRepoQA |
| Source code cần kiểm tra | github.com/peng-weihan/SWE-QA-Bench, github.com/peng-weihan/DeepRepoQA |
| Khả năng tái lập | `Not verified` (cần API) |
| Research gap tiềm năng | `Needs investigation`: [G3](kham-pha/repository-understanding/05-ung-vien-gap.md) |
| Câu hỏi còn mở | Tỉ lệ trích dẫn sai thực tế là bao nhiêu (chưa ai đo)? |

### D3. Temporal & version-aware repository understanding

| Mục | Nội dung |
|---|---|
| Vấn đề nghiên cứu | Context, index, tài liệu lỗi thời hoặc trộn revision làm sai output |
| Paper / hệ thống đã đề cập | When Retrieval Hurts Code Completion, Revision-Consistent Code Context, Agent's Map vs Territory, AOCI |
| Baseline / benchmark | Harness stale-context (chưa công khai, tự xây lại được); Codetrip |
| Source code cần kiểm tra | github.com/mengshi02/codetrip |
| Khả năng tái lập | `Not verified` |
| Research gap tiềm năng | `Needs investigation`: [G4](kham-pha/repository-understanding/05-ung-vien-gap.md) (rủi ro trùng lặp với future work của tác giả) |
| Câu hỏi còn mở | Stale index có làm hại QA và localization không? |

### D4. Change ripple / co-change localization (hướng mới)

| Mục | Nội dung |
|---|---|
| Vấn đề nghiên cứu | Agent bỏ sót file phải đổi cùng nhau (tài liệu, config, test, file mới) |
| Paper / hệ thống đã đề cập | Exploration Structure for Multi-File Change Localization, TDAD, ARB `edit2ripple` |
| Baseline / benchmark | ARB `edit2ripple` (58 mẫu); TDAD |
| Source code cần kiểm tra | github.com/eyuansu62/agent-retrieval-bench, github.com/pepealonso95/TDAD |
| Khả năng tái lập | `Not verified` |
| Research gap tiềm năng | `Needs investigation`: [G5](kham-pha/repository-understanding/05-ung-vien-gap.md) |
| Câu hỏi còn mở | Corpus ARB có giữ git history để tính co-change không? |

## Benchmark và baseline đã được nêu tên

Chi tiết license, yêu cầu và phân loại tái lập: [danh mục](kham-pha/repository-understanding/03-danh-muc-repo-benchmark.md).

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

Năm giả thuyết HF01–HF05 (chưa kiểm chứng) được ghi tại [phân tích failure](kham-pha/repository-understanding/04-phan-tich-that-bai.md#giả-thuyết-hypothesized-cần-thí-nghiệm).
