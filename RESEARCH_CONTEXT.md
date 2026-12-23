# Bối cảnh nghiên cứu và khung ra quyết định

> **Mục đích:** lưu bối cảnh, khung đánh giá và các quyết định nghiên cứu cho **Graduation Project Internship** (Thực tập dự án tốt nghiệp) và **Undergraduate Thesis** (khóa luận tốt nghiệp), để các phiên làm việc hoặc Coding Agent sau này tiếp tục được mà không cần đọc lại hội thoại.
> Đây không phải tài liệu giới thiệu repository hay tài liệu triển khai phần mềm.

**File này là điểm bắt đầu. Hãy đọc nó trước.**

## Trạng thái hiện tại

| | |
|---|---|
| Ngày tạo | 2026-12-11 |
| Cập nhật lần cuối | 2026-12-23 |
| Đã chọn đề tài | **Có (đã đăng ký):** "Hệ thống đa tác tử có kiểm chứng bằng bằng chứng để sinh và đánh giá sơ đồ kiến trúc phần mềm từ mã nguồn và đặc tả ngôn ngữ tự nhiên". Xem [01](01-boi-canh-va-uu-tien.md) |
| Baseline đã tái lập | **Code2DFD (một phần)** trên 17 app microSecEnD. Baseline LLM: mới **chạy thăm dò** B1/B2 trên 3 app, n=1, chưa phải `Reproduced` (2026-12-23). |
| Giai đoạn | **Chạy baseline thăm dò, tìm điểm gãy** (WP03–WP05 một phần). WP01 và WP02 xong: Gate 1 **GO** (người dùng xác nhận 2026-12-23), Gate 2 CONDITIONAL GO. Bảng tiến độ đầy đủ theo research brief: [tóm tắt domain](kham-pha/architecture-recovery/00-tom-tat.md#tiến-độ-theo-research-brief-master-prompt-cập-nhật-2026-12-23). Khảo sát rộng trước đó: [Repository Understanding](kham-pha/repository-understanding/00-tom-tat.md) (2026-12-11). |
| Nguồn thông tin | Khung làm việc ở file 02–05 lấy từ [training của giảng viên trên Notion](https://app.notion.com/p/tdquang7/Training-l-c-b-t-u-n-kh-a-lu-n-4238139672a080aca969fd05a0176cab) (truy cập 2026-12-11). Khảo sát domain trong `kham-pha/` dựa trên paper, README và metadata (truy cập 2026-12-11). Từ 2026-12-23 có script và kết quả chạy thật trong `kham-pha/architecture-recovery/wp02/` và `pilot/`; dữ liệu tải về nằm ở `artifacts/` (không commit). |

## Bản đồ tài liệu

| File | Nội dung | Tần suất thay đổi |
|---|---|---|
| [01-boi-canh-va-uu-tien.md](01-boi-canh-va-uu-tien.md) | Bối cảnh người thực hiện, quy tắc đã quyết định (D1–D9), đề tài đã đăng ký, thông tin còn thiếu | Khi có thông tin mới |
| [02-khung-nang-luc.md](02-khung-nang-luc.md) | Sáu nhóm năng lực; khác biệt giữa Internship và Thesis | Hiếm |
| [03-quy-trinh-chon-de-tai.md](03-quy-trinh-chon-de-tai.md) | Quy trình MAP → ADAPT, Lookahead Table, 5 câu hỏi probe, bảng so sánh ứng viên, lộ trình 0–3 tháng | Hiếm |
| [04-tieu-chi-paper-baseline.md](04-tieu-chi-paper-baseline.md) | Tiêu chí chọn paper, baseline, benchmark; trend scouting; đọc paper kiểu engineering | Hiếm |
| [05-danh-gia-khoa-luan.md](05-danh-gia-khoa-luan.md) | Sáu câu hỏi khóa luận phải trả lời + rubric; đề tài "khó thật" thời AI coding agent; công thức A–B–C–D | Hiếm |
| [06-huong-nghien-cuu.md](06-huong-nghien-cuu.md) | Các hướng nghiên cứu, benchmark, giả thuyết | **Thường xuyên** |
| [07-nhat-ky-quyet-dinh.md](07-nhat-ky-quyet-dinh.md) | Nhật ký quyết định (Research Decision Log) | **Thường xuyên** |
| [08-cau-hoi-mo-va-buoc-tiep.md](08-cau-hoi-mo-va-buoc-tiep.md) | Câu hỏi mở và các bước tiếp theo | **Thường xuyên** |
| [kham-pha/architecture-recovery/](kham-pha/architecture-recovery/00-tom-tat.md) | Domain Architecture Recovery: WP01 (file 00–04), phạm vi baseline theo đề tài (05), báo cáo WP02 (`wp02/`), chạy thử baseline và ArchView (`pilot/`). File 00 có bảng tiến độ | Khi khảo sát thêm |
| [kham-pha/repository-understanding/](kham-pha/repository-understanding/00-tom-tat.md) | Khảo sát DISCOVER domain Repository Understanding: bản đồ A–F, ma trận paper, danh mục benchmark, failure, gap candidate, so sánh hướng, lộ trình (file 00–07) | Khi khảo sát thêm |
| [mau/the-y-tuong.md](mau/the-y-tuong.md) | Mẫu thẻ ý tưởng | Dùng để sao chép |
| [mau/kiem-tra-baseline.md](mau/kiem-tra-baseline.md) | Mẫu ghi kết quả kiểm tra baseline | Dùng để sao chép |
| [CLAUDE.md](CLAUDE.md) | Hướng dẫn ngắn, Claude Code tự nạp khi mở phiên trong thư mục này | Hiếm |
| [luu-tru/RESEARCH_CONTEXT.en.md](luu-tru/RESEARCH_CONTEXT.en.md) | Bản tiếng Anh cũ, chỉ để tham khảo, không cập nhật | Không |

## Cách đọc

### Loại thông tin

| Loại | Ý nghĩa | Nằm ở |
|---|---|---|
| **Sự thật (Fact)** | Người dùng đã nêu, hoặc có bằng chứng được ghi lại | File 01, 06 |
| **Khung làm việc (Framework)** | Phương pháp và tiêu chí người dùng muốn áp dụng | File 02–05 |
| **Quyết định (Decision)** | Lựa chọn người dùng đã đưa ra | File 01, 07 |
| **Giả thuyết (Hypothesis)** | Nhận định kiểm chứng được nhưng chưa được xác nhận | File 06 |
| **Câu hỏi mở (Open Question)** | Chưa có lời giải | File 06, 08 |

### Nhãn xác minh

Giữ nguyên tiếng Anh để dễ tìm kiếm.

| Nhãn | Ý nghĩa |
|---|---|
| `TBD` | Chưa xác định hoặc chưa được cung cấp |
| `Not verified` | Đã được nhắc đến nhưng chưa ai kiểm tra |
| `Needs investigation` | Cần chủ động làm thêm (tìm kiếm, đọc, chạy code) |

## Quy tắc cập nhật

- Không biến giả thuyết thành kết luận.
- Không thêm paper, URL, kết quả benchmark hay research gap khi không có nguồn. Ghi rõ nguồn và ngày kiểm tra.
- Không đánh dấu `Reproduced` khi chưa có bằng chứng. Không đánh dấu `Selected` khi người dùng chưa quyết định rõ ràng.
- Nhật ký quyết định chỉ **thêm dòng mới**, không sửa dòng cũ.
- Không tự suy diễn để lấp chỗ trống.
- Mỗi nội dung chỉ nằm ở **một** file; nơi khác dùng liên kết.
