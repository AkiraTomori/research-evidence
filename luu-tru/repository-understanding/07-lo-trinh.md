# Lộ trình nghiên cứu tiếp theo (Research Roadmap)

[← Tổng quan khám phá](00-tom-tat.md) · [← Trang chính](../../RESEARCH_CONTEXT.md)

> **Do agent đề xuất ngày 2026-12-11, người dùng chưa phê duyệt.** Thứ tự ưu tiên dựa trên nguyên tắc feasibility-first (D1 ở [01](../../01-boi-canh-va-uu-tien.md)): làm thí nghiệm rẻ, có tiêu chí loại bỏ, trước khi đầu tư sâu.
> Lộ trình này cụ thể hóa các bước 3–7 trong [08](../architecture-recovery/08-cau-hoi-mo-va-buoc-tiep.md) cho domain Repository Understanding.

## Bước 0: việc của người dùng (chặn mọi bước sau)

- [ ] Điền phần cứng, ngân sách API, deadline, quy mô nhóm vào [01](../../01-boi-canh-va-uu-tien.md). **Cột Feasibility ở [06-so-sanh-huong](06-so-sanh-huong.md) phụ thuộc vào thông tin này.**
- [ ] Nhóm đọc [00-tom-tat](00-tom-tat.md) và [06-so-sanh-huong](06-so-sanh-huong.md), điền cột "Mình hiểu đến đâu?" trong bảng Lookahead.
- [ ] Quyết định giữ, bỏ hay thêm hướng nào (ghi vào [07-nhat-ky-quyet-dinh](../../07-nhat-ky-quyet-dinh.md)).

## Bước 1: paper cần đọc sâu

Theo mức ưu tiên. "Đọc sâu" = đọc trực tiếp bảng gốc và đối chiếu các số liệu đã ghi trong [02-ma-tran-paper](02-ma-tran-paper.md) (các số đó được trích qua công cụ tóm tắt).

| Ưu tiên | Paper | Lý do | Liên quan |
|---|---|---|---|
| 1 | ARB (P01), toàn văn kể cả phụ lục | Benchmark trung tâm của D1, G2, G5; cần số liệu từng task của mọi method (phần phụ lục chưa đọc được hết) | G1, G2, G5 |
| 1 | SWE-QA (P05), phụ lục và bảng gốc | Benchmark trung tâm của D2; đã đọc nội dung chính (720 câu / 15 repo; 576 là v1), cần đọc phụ lục đánh giá người | G3 |
| 2 | 2605.05657 (Retrieval-Conditioned Topology Selection) và ORDER (2609.17012) | Có thể đã làm phân loại query → retriever; quyết định độ mới của G1 | G1 |
| 2 | SlackBench (2611.05512) | Có câu không trả lời được trên repo thật; quyết định độ mới của G2 | G2 |
| 2 | DeepRepoQA (P20) phụ lục + artifact Zenodo | Có thể dùng output có trích dẫn sẵn cho cheap experiment G3 | G3 |
| 2 | LocAgent (P16), SpIDER (2512.16956) | Graph-based localization được dùng làm baseline rộng rãi | G1, G5 |
| 3 | CoRanker (2411.19099), TestPrune (2510.18270), literature co-change kinh điển | Nền tảng cho G5 | G5 |
| 3 | Codebase-Memory (2603.27277), CodeNib (2607.25431) | Cơ chế incremental index | G4 |
| 3 | DependEval (P08), Table 3 và limitations | Nhánh C đang mỏng nhất; mới đọc task và metric | C |
| 3 | CodePlan (2309.12499), Coeditor (2305.18584), Next Edit Prediction (2508.10074) | Dòng nghiên cứu edit propagation, quyết định phần còn mở của G5 | G5 |

Đồng thời: chạy citation graph (Semantic Scholar `/citations` và `/references`) cho P01, P13, P17, P20 để tìm công trình mới hơn hoặc đã giải quyết một phần các ứng viên.

## Bước 2: baseline cần chạy (theo [mẫu kiểm tra baseline](../../tham-khao/mau/kiem-tra-baseline.md))

| Thứ tự | Baseline | Phần cứng dự kiến | Mục tiêu | Ghi kết quả vào |
|---|---|---|---|---|
| 1 | ARB: lexical, BM25, RepoMap trên cả 4 subset dương + selective track | CPU | Tái lập Table 4 (sai lệch cho phép: cần định nghĩa trước, ví dụ ±0.01 MRR); ghi nhận RepoMap khác paper do bản sửa sau | [03-danh-muc](03-danh-muc-repo-benchmark.md) + mẫu baseline |
| 2 | ARB: jina-code-embeddings-0.5b | CPU hoặc GPU nhỏ (`Not verified`) | Có ít nhất một baseline dense | như trên |
| 3 | SWE-QA: direct + một RAG trên 2–3 repo | API (chi phí cần ước lượng trước) | Kiểm tra pipeline judge chạy được | như trên |
| 4 | Stale-context harness tự xây theo P13 (5–10 mẫu thử) | Model 7B hoặc API rẻ | Kiểm tra tái hiện được hiện tượng 15/17 | như trên |

Quy tắc: baseline không chạy được **chưa đủ** để loại hướng; phải ghi nguyên nhân và thử phương án thay thế hoặc tái lập một phần ([04](../../tham-khao/04-tieu-chi-paper-baseline.md)).

## Bước 3: dataset cần kiểm tra

- [ ] ARB: dung lượng tải; corpus snapshot có chứa `.git` history không (quyết định G5 có làm được không).
- [ ] ARB: license dữ liệu trong `DATA_LICENSE.md` (HF ghi "other").
- [ ] SWE-QA HF: số câu, phiên bản, câu nào thuộc repo SWE-bench-Live.
- [ ] RepoProbe: `dataset/LICENSE` (CC BY 4.0 theo README), cấu trúc checklist.
- [ ] Artifact của P13 và P17: liên hệ tác giả nếu cần.

## Bước 4: failure case cần tái hiện

| Failure | Cách tái hiện | Chi phí |
|---|---|---|
| FM04 (từ chối bằng raw score thất bại) | Selective track của ARB, protocol natural-only | CPU |
| FM03 (embedding xếp test trên implementation) | `trace2code` của ARB với jina-0.5B | CPU/GPU nhỏ |
| FM18 (stale signature) | 5–10 mẫu tự xây theo P13 | Rất thấp |
| FM02 (agent không chạm gold) | Phân tích trajectory GPT-5.4-mini đã phát hành trên HF, **không cần chạy agent** | Rất thấp |
| FM16 (bịa đường dẫn khi không có repo) | Hỏi model rẻ danh sách file cần sửa, không cho repo, trên vài issue | Thấp |

Định dạng ghi lại: cập nhật mức bằng chứng của failure tương ứng trong [04-phan-tich-that-bai](04-phan-tich-that-bai.md) với một nhãn mới **"Reproduced by team"**, kèm log và ngày. Chỉ ghi nhãn này khi có bằng chứng.

## Bước 5: cheap experiment cho từng ứng viên (1–2 tuần mỗi cái)

Chi tiết và Kill Criterion nằm trong [05-ung-vien-gap](05-ung-vien-gap.md). Thứ tự gợi ý theo chi phí:

1. **G1 + G2 cùng lúc trên ARB** (CPU): oracle-per-query, oracle-per-task, và vài tín hiệu từ chối rẻ.
2. **G5** trên `edit2ripple` (CPU), nếu corpus có git history.
3. **G4** thử 5–10 mẫu stale mở rộng (rename/move).
4. **G3** gán nhãn 30–50 câu trả lời có trích dẫn (cần API và công gán nhãn).

## Những câu hỏi còn thiếu bằng chứng

| Câu hỏi | Vì sao thiếu | Cách lấp |
|---|---|---|
| Tỉ lệ trích dẫn sai trong repository QA là bao nhiêu? | Không benchmark nào đo | Cheap experiment G3 |
| Stale index có làm hại QA/localization không? | Chỉ có nghiên cứu completion | HF02 |
| Khác biệt "theo task" trong ARB có thật ra là khác biệt "theo repo"? | Task tập trung ở ít repo | Phân tích macro theo repo trong cheap experiment G1 |
| Index dựng sẵn hay agent tự khám phá: khi nào nên dùng cái nào? | P15 chỉ xét snapshot cố định; P17 và P23 có kết luận khác nhau | Đọc thêm; có thể là hướng riêng sau này |
| Judge LLM có đáng tin cho câu trả lời về kiến trúc không? | P06, P07 không báo cáo đồng thuận người–judge | Đo đồng thuận trên mẫu nhỏ khi làm G3 |
| Nhánh C (dependency, static so với runtime) | Khảo sát mỏng | Đọc DependEval, tìm literature program slicing/data flow + LLM |

## Điều kiện hoàn thành DISCOVER (theo brief, Section 10): tình trạng hiện tại

| # | Câu hỏi | Tình trạng |
|---|---|---|
| 1 | Domain gồm những nhánh nào? | Có câu trả lời ([01-ban-do](01-ban-do-nghien-cuu.md)) |
| 2 | Vấn đề kỹ thuật quan trọng nhất? | Có câu trả lời sơ bộ ([00-tom-tat](00-tom-tat.md)) |
| 3 | Paper tiêu biểu giải quyết thế nào? | Có, 27 paper ([02-ma-tran](02-ma-tran-paper.md)); nhánh C và E còn mỏng |
| 4 | Baseline nào tái lập được? | **Chỉ theo tài liệu**; chưa chạy ([03-danh-muc](03-danh-muc-repo-benchmark.md)) |
| 5 | Phương pháp thất bại khi nào? | Có, 22 failure có nguồn + 5 giả thuyết ([04-phan-tich](04-phan-tich-that-bai.md)) |
| 6 | Failure nào có bằng chứng và tái hiện được? | Có bằng chứng công bố; **chưa tái hiện** |
| 7 | Vấn đề nào đã giải quyết / đang giải quyết / còn bỏ ngỏ? | Có sơ bộ ([01-ban-do](01-ban-do-nghien-cuu.md)) |
| 8 | Có 2–3 research question đủ cụ thể? | Có, RQ1.x–RQ5.x ([05-ung-vien-gap](05-ung-vien-gap.md)) |
| 9 | Mỗi RQ có bằng chứng, baseline, kế hoạch xác minh? | Có ở mức kế hoạch; G3 thiếu bằng chứng trực tiếp |
| 10 | Hướng nào phù hợp nguồn lực nhóm? | **Chưa trả lời được**: nguồn lực nhóm còn `TBD` |

Kết luận: DISCOVER **chưa hoàn thành**. Còn thiếu câu 4, 6 (cần chạy baseline) và câu 10 (cần thông tin nguồn lực).
