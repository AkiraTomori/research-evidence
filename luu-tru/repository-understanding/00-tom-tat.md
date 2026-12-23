# Khám phá domain: Repository Understanding (tóm tắt)

[← Trang chính](../../RESEARCH_CONTEXT.md)

| | |
|---|---|
| Giai đoạn | DISCOVER (tương ứng bước MAP → đầu SHORTLIST trong [quy trình](../../tham-khao/03-quy-trinh-chon-de-tai.md)) |
| Ngày khảo sát | 2026-12-11 |
| Người thực hiện | Agent (Claude), theo research brief của người dùng |
| Phạm vi bằng chứng | Chỉ đọc paper, README, metadata. **Chưa chạy baseline nào.** |
| Đã chọn hướng? | **Chưa.** Tài liệu này để nhóm thảo luận. |

## Các file trong thư mục

| File | Nội dung | Tương ứng deliverable của brief |
|---|---|---|
| 00-tom-tat.md | File này: tổng quan, phát hiện chính | `00-executive-summary.md` |
| [01-ban-do-nghien-cuu.md](01-ban-do-nghien-cuu.md) | Sáu nhánh A–F, khái niệm, quan hệ, vấn đề còn mở | `01-research-landscape.md` |
| [02-ma-tran-paper.md](02-ma-tran-paper.md) | Research matrix 27 paper (P01–P27) + các paper mới xác minh metadata | `02-paper-matrix.md` |
| [03-danh-muc-repo-benchmark.md](03-danh-muc-repo-benchmark.md) | Repo/benchmark, license, yêu cầu, phân loại tái lập (theo [mẫu kiểm tra baseline](../../tham-khao/mau/kiem-tra-baseline.md)) | `03-repository-and-benchmark-catalog.md` |
| [04-phan-tich-that-bai.md](04-phan-tich-that-bai.md) | 22 failure có nguồn (Documented/Observed) + 5 giả thuyết | `04-failure-analysis.md` |
| [05-ung-vien-gap.md](05-ung-vien-gap.md) | 6 ứng viên gap G1–G6 (theo [mẫu thẻ ý tưởng](../../tham-khao/mau/the-y-tuong.md) + trường của brief) | `05-research-gap-candidates.md` |
| [06-so-sanh-huong.md](06-so-sanh-huong.md) | So sánh D1–D5 theo 9 tiêu chí + Lookahead Table + A–B–C–D | `06-direction-comparison.md` |
| [07-lo-trinh.md](07-lo-trinh.md) | Paper cần đọc, baseline cần chạy, failure cần tái hiện | `07-research-roadmap.md` |

Tên file dùng tiếng Việt và đặt trong `kham-pha/` để nhất quán với `mau/`, `luu-tru/` của workspace, thay vì `research/discover/...` như brief. Catalog và gap candidate dùng lại trường của các mẫu có sẵn trong `mau/`.

## Domain này giải quyết vấn đề gì?

Đưa **đúng phần nhỏ** của một repository lớn vào tầm xử lý của người hoặc model (**đúng task, đúng ngân sách token, đúng phiên bản**), rồi suy luận đúng và có căn cứ trên phần đó. Các câu hỏi khởi đầu của nhóm (repo tổ chức thế nào, chức năng nằm ở file nào, thay đổi ảnh hưởng tới đâu) **đều đã được cộng đồng nghiên cứu**, với ít nhất 6 benchmark QA mức repository và nhiều benchmark localization/retrieval mới trong 2025–2026.

## Sáu nhánh (chi tiết: [01](01-ban-do-nghien-cuu.md))

A. Repository Exploration · B. Context Retrieval · C. Dependency Understanding · D. Comprehension/QA · E. Change Impact · F. Architecture & Evolution.
Nhánh **B và D** có nhiều benchmark và artifact nhất. Nhánh **C và E** mỏng nhất trong đợt khảo sát này.

## Xu hướng 2025–2026

1. Trọng tâm chuyển từ "sinh code" sang "hiểu repository" và "chọn context".
2. Đánh giá retrieval **theo task và theo token budget**, không theo một con số chung (P01, P18).
3. **Agentic exploration không mặc định tốt hơn**: semantic search thắng deep agent 65.2% so với 46.2% (P15); lợi ích chủ yếu đến từ việc khám phá nhiều lượt, không từ multi-agent (P17).
4. **Context nhiều hơn hoặc recall cao hơn không có nghĩa là kết quả tốt hơn** (P02, P10, P11, P12).
5. Bắt đầu chú ý tới **phiên bản**: stale context, mixed-revision, tài liệu lỗi thời (P13, P24, P25). Phần lớn là preprint với mẫu nhỏ.

## Phát hiện có bằng chứng đáng chú ý

Tất cả là **kết quả công bố**, nhóm chưa tự kiểm chứng. Mọi con số trong bảng này đã được **đối chiếu với văn bản HTML gốc trên arXiv** (tìm thấy đúng chuỗi số trong paper) ngày 2026-12-11. Số liệu ở các file khác phần lớn chưa được đối chiếu như vậy.

| Phát hiện | Nguồn |
|---|---|
| Không retriever nào thắng mọi loại task; ở `trace2code` RepoMap có MRR 0.274 trong khi Qwen3-Embedding-4B chỉ 0.083 | ARB, Table 6, 20 |
| Từ chối dựa trên ngưỡng điểm retrieval **làm giảm** kết quả khi repository không chứa câu trả lời | ARB, Table 19 |
| Context của BM25/dense không chứa file cần sửa nào ở 26–28% issue | P19, Table 2 |
| Dependency recall tăng 11–17 điểm nhưng Pass@1 không đổi có ý nghĩa; Oracle cũng chỉ ngang bằng | P12, Table 3 |
| 41.8% lỗi của deep agent là lỗi handoff, 91% trong đó vẫn cho câu trả lời trôi chảy, tự tin | P15, Sec. 6.4 |
| Model trả lời từ kiến thức sẵn có: điểm giảm rõ với câu hỏi sau knowledge cutoff | P09, Sec. 4.1 |
| Lỗi QA phổ biến nhất là hiểu sai (32.7%) và giải thích hời hợt (28.2%); hallucination thuần chỉ 3.7% | P06, Table 7 |
| Agent và localizer bỏ sót thay đổi tài liệu đi kèm (recall 0–29%) và hầu như không đề xuất được file mới | P17, Table XII–XIII |
| Context stale khiến model gọi chữ ký cũ ở 13–15/17 mẫu | P13, Sec. 4.1 |
| Hai công cụ code-intelligence công khai trả context trộn revision 30/30 lần trong cửa sổ refresh | P24 |

## Các hướng nên tiếp tục khám phá (chi tiết: [05](05-ung-vien-gap.md), [06](06-so-sanh-huong.md))

| Hướng | Câu hỏi trung tâm | Điểm mạnh | Điểm yếu chính |
|---|---|---|---|
| **D1** Task-aware retrieval (G1, G2) | Chọn chiến lược retrieval và quyết định từ chối theo loại task có cải thiện được không? | Benchmark tốt (ARB), chạy CPU, có thí nghiệm quyết định rẻ | Có thể nông nếu chỉ là một classifier; ARB nhỏ và lệch repo |
| **D2** Evidence-grounded QA (G3) | Khẳng định trong câu trả lời về repository có được code hỗ trợ đúng không, và có tự kiểm chứng được không? | Đúng loại "evaluation problem"; vấn đề thật | **Chưa có số đo trực tiếp** về vấn đề; tốn API và gán nhãn |
| **D3** Temporal (G4) | Context lỗi thời ảnh hưởng thế nào ngoài code completion? | Thí nghiệm nhỏ, rẻ, rõ | Tác giả P13 đã nêu đúng hướng mở rộng: rủi ro trùng lặp |
| **D4** Change ripple (G5), **hướng mới** | Tín hiệu co-change lịch sử có bù được file bị bỏ sót (tài liệu, config, test) không? | Hợp định hướng SE; có task trong ARB | Lan truyền thay đổi trong code đã được nghiên cứu nhiều (CodePlan, Coeditor...), phần còn mở hẹp; dữ liệu ít (58 mẫu) |

D5 (tương tác context ngoài completion) được ghi nhận nhưng **không khuyến nghị** vì vượt nguồn lực.

## Giới hạn của đợt khảo sát này

- **Số liệu được trích qua công cụ tóm tắt**: chỉ các số trong bảng "Phát hiện" ở trên và các số MRR dùng cho ước lượng HF04 đã được đối chiếu với văn bản gốc. Các số khác phải đối chiếu bảng gốc trước khi dùng trong báo cáo chính thức.
- LocAgent (P16) **chưa đọc full text**; DependEval (P08) mới đọc task, metric và kết quả định tính.
- Mỗi gap candidate mới qua **một** vòng tìm kiếm "đã có ai làm chưa"; chưa chạy citation graph.
- Nhiều paper quan trọng là preprint 2026 chưa qua bình duyệt; một số có xung đột lợi ích (P14, P23) hoặc tác giả tự xây cả phương pháp lẫn harness (P24).
- Chưa đánh giá được Feasibility thật vì phần cứng, ngân sách và deadline của nhóm vẫn là `TBD`.

## Bước tiếp theo

Xem [07-lo-trinh](07-lo-trinh.md). Việc đầu tiên thuộc về người dùng: điền ràng buộc nguồn lực và thảo luận các hướng trên. Việc rẻ nhất có thể làm ngay: chạy baseline lexical/BM25/RepoMap của ARB bằng CPU (phục vụ cả G1, G2, G5).
