# Bối cảnh nghiên cứu và khung ra quyết định

> **Mục đích:** lưu bối cảnh, khung đánh giá và các quyết định nghiên cứu cho **Graduation Project Internship** (Thực tập dự án tốt nghiệp) và **Undergraduate Thesis** (khóa luận tốt nghiệp), để các phiên làm việc hoặc Coding Agent sau này tiếp tục được mà không cần đọc lại hội thoại.
> Đây không phải tài liệu giới thiệu repository hay tài liệu triển khai phần mềm.

**File này là điểm bắt đầu cho agent. Người đọc nhanh: xem [TOM-TAT-NHANH.md](TOM-TAT-NHANH.md) (một trang).**

## Trạng thái hiện tại

| | |
|---|---|
| Ngày tạo | 2026-12-11 |
| Cập nhật lần cuối | 2026-12-23 |
| Đã chọn đề tài | **Có (đã đăng ký):** "Hệ thống đa tác tử có kiểm chứng bằng bằng chứng để sinh và đánh giá sơ đồ kiến trúc phần mềm từ mã nguồn và đặc tả ngôn ngữ tự nhiên". Xem [01](01-boi-canh-va-uu-tien.md) |
| Baseline đã tái lập | **Code2DFD (một phần)** trên 17 app microSecEnD. Baseline LLM: mới **chạy thăm dò** B1/B2 trên 3 app, n=1, chưa phải `Reproduced` (2026-12-23). |
| Giai đoạn | **Chạy baseline thăm dò, tìm điểm gãy** (WP03–WP05 một phần). WP01 và WP02 xong: Gate 1 **GO**, Gate 2 **GO** (người dùng xác nhận 2026-12-23). Bảng tiến độ đầy đủ theo research brief: [tóm tắt domain](kham-pha/architecture-recovery/00-tom-tat.md#tiến-độ-theo-research-brief-master-prompt-cập-nhật-2026-12-23). Khảo sát rộng trước đó: [Repository Understanding](luu-tru/repository-understanding/00-tom-tat.md) (2026-12-11). |
| Nguồn thông tin | Khung làm việc ở file 02–05 lấy từ [training của giảng viên trên Notion](https://app.notion.com/p/tdquang7/Training-l-c-b-t-u-n-kh-a-lu-n-4238139672a080aca969fd05a0176cab) (truy cập 2026-12-11). Khảo sát domain trong `kham-pha/` dựa trên paper, README và metadata (truy cập 2026-12-11). Từ 2026-12-23 có script và kết quả chạy thật trong `kham-pha/architecture-recovery/wp02/` và `pilot/`; dữ liệu tải về nằm ở `artifacts/` (không commit). |

## Bản đồ tài liệu

| File | Nội dung | Tần suất thay đổi |
|---|---|---|
| [TOM-TAT-NHANH.md](TOM-TAT-NHANH.md) | Một trang: đang có gì, đã chốt gì, việc tiếp theo | Khi có thay đổi lớn |
| [bao-cao-baseline-architecture-recovery-2026-12-23.md](bao-cao-baseline-architecture-recovery-2026-12-23.md) | Báo cáo đầy đủ số liệu baseline, GT, bộ kiểm | Theo checkpoint |
| [01-boi-canh-va-uu-tien.md](01-boi-canh-va-uu-tien.md) | Bối cảnh, quy tắc đã quyết định (D1–D9), đề tài đã đăng ký, thông tin còn thiếu | Khi có thông tin mới |
| [06-huong-nghien-cuu.md](06-huong-nghien-cuu.md) | Các hướng nghiên cứu, benchmark, giả thuyết | **Thường xuyên** |
| [07-nhat-ky-quyet-dinh.md](07-nhat-ky-quyet-dinh.md) | Nhật ký quyết định (Research Decision Log) | **Thường xuyên** |
| [08-cau-hoi-mo-va-buoc-tiep.md](08-cau-hoi-mo-va-buoc-tiep.md) | Câu hỏi mở và các bước tiếp theo | **Thường xuyên** |
| [kham-pha/architecture-recovery/](kham-pha/architecture-recovery/00-tom-tat.md) | Domain đang làm. File 00 có bảng tiến độ; `wp01/` khảo sát tài liệu, `wp02/` audit, `wp03/` dữ liệu, `pilot/` các lượt chạy, `proto-huong3/` prototype, `spring-verifier/` bộ kiểm Spring | Khi làm thêm |
| [tham-khao/](tham-khao/05-danh-gia-khoa-luan.md) | Khung training của giảng viên (file 02–05: năng lực, quy trình chọn đề tài, tiêu chí paper/baseline, đánh giá khóa luận) và mẫu trong `tham-khao/mau/` | Hiếm |
| [luu-tru/](luu-tru/repository-understanding/00-tom-tat.md) | Đã khép lại, không cập nhật: khảo sát Repository Understanding, báo cáo checkpoint cũ, bản tiếng Anh cũ của file này | Không |
| [CLAUDE.md](CLAUDE.md) | Hướng dẫn ngắn, Claude Code tự nạp khi mở phiên | Hiếm |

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
