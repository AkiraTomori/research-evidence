# Bối cảnh nghiên cứu và khung ra quyết định

> **Mục đích:** lưu bối cảnh, khung đánh giá và các quyết định nghiên cứu cho **Graduation Project Internship** (Thực tập dự án tốt nghiệp) và **Undergraduate Thesis** (khóa luận tốt nghiệp), để các phiên làm việc hoặc Coding Agent sau này tiếp tục được mà không cần đọc lại hội thoại.
> Đây không phải tài liệu giới thiệu repository hay tài liệu triển khai phần mềm.

**File này là điểm bắt đầu cho agent.**

## Trạng thái hiện tại

| | |
|---|---|
| Ngày tạo | 2026-12-11 |
| Cập nhật lần cuối | 2026-12-24 |
| Đề tài | **Đã đăng ký** (2026-11-05): "Hệ thống đa tác tử có kiểm chứng bằng bằng chứng để sinh và đánh giá sơ đồ kiến trúc phần mềm từ mã nguồn và đặc tả ngôn ngữ tự nhiên". Người dùng khép domain này sáng 2026-12-24 (agent kiểm sơ đồ đúng 97–99%), rồi quay lại khảo sát trong cùng ngày: 3 ngách và failure case F1–F5. Chưa quyết định giữ, thu hẹp hay đổi đề tài. Toàn bộ kết quả: [tổng hợp domain sơ đồ](kham-pha/00-tong-hop-so-do-kien-truc.md). Xem thêm [01](01-boi-canh-va-uu-tien.md) |
| Baseline đã chạy | Domain sơ đồ: B1, B2, CIAO, Code2DFD ([báo cáo baseline](luu-tru/architecture-recovery/bao-cao-baseline-architecture-recovery-2026-12-23.md)) và V0 (agent kiểm sơ đồ), tổng hợp ở [mục 3](kham-pha/00-tong-hop-so-do-kien-truc.md). H1: Web-Bench, chạm trần |
| Giai đoạn | Đi sâu failure case của agent trong domain sơ đồ. Tập test 2026-12-24 ([tap-test](kham-pha/tap-test/README.md)): F1 tái lập 10/20 lần trên dữ liệu mới, cơ chế cứu 9/10 lần hỏng (83.58% → 97.20%); F5 đạt; theo luật đã chốt: thu hẹp claim. Phạm vi ứng viên: [tổng hợp, mục 5](kham-pha/00-tong-hop-so-do-kien-truc.md). Hướng khác đã xét: [06](06-huong-nghien-cuu.md) |
| Nguồn thông tin | Khung làm việc ở `tham-khao/` lấy từ [training của giảng viên trên Notion](https://app.notion.com/p/tdquang7/Training-l-c-b-t-u-n-kh-a-lu-n-4238139672a080aca969fd05a0176cab) (truy cập 2026-12-11). Kết quả chạy của các domain đã khép nằm trong `luu-tru/`; dữ liệu tải về ở `artifacts/` (không commit) |

## Bản đồ tài liệu

| File | Nội dung | Tần suất thay đổi |
|---|---|---|
| [01-boi-canh-va-uu-tien.md](01-boi-canh-va-uu-tien.md) | Bối cảnh, quy tắc đã quyết định (D1–D9), đề tài đã đăng ký, thông tin còn thiếu | Khi có thông tin mới |
| [06-huong-nghien-cuu.md](06-huong-nghien-cuu.md) | Bài học từ domain sơ đồ, ứng viên hướng mới (H1–H3) kèm số liệu công bố | Khi có bằng chứng mới |
| [07-nhat-ky-quyet-dinh.md](07-nhat-ky-quyet-dinh.md) | Nhật ký quyết định (Research Decision Log) | **Thường xuyên** |
| [08-cau-hoi-mo-va-buoc-tiep.md](08-cau-hoi-mo-va-buoc-tiep.md) | Quyết định còn mở, câu hỏi kỹ thuật, bước tiếp theo | **Thường xuyên** |
| [kham-pha/00-tong-hop-so-do-kien-truc.md](kham-pha/00-tong-hop-so-do-kien-truc.md) | **Tổng hợp domain sơ đồ kiến trúc**: hành trình, mọi phát hiện kèm link, failure case F1–F5, đồ đang có, phạm vi ứng viên | Khi có thí nghiệm mới |
| `kham-pha/` (các thư mục thí nghiệm) | sinh-so-do-class, bang-chung-ngoai-repo, cap-nhat-so-do-pr, di-sau-f1-f2, di-sau-f3-f5, chan-f3-f5, tap-test, tap-test-f3, kiem-qua-import, di-sau-f2, di-sau-f4, f3-gateway: mỗi thư mục có README, script, đóng băng SHA-256 | Khi làm thêm |
| [kham-pha/agent-web-app/](kham-pha/agent-web-app/00-tom-tat.md) | Khảo sát bề nổi H1 (agent xây web app): benchmark, giải pháp đã có, lỗi thường gặp | Khi làm thêm |
| [tham-khao/](tham-khao/05-danh-gia-khoa-luan.md) | Khung training của giảng viên (file 02–05: năng lực, quy trình chọn đề tài, tiêu chí paper/baseline, đánh giá khóa luận) và mẫu trong `tham-khao/mau/` | Hiếm |
| [luu-tru/](luu-tru/architecture-recovery/00-tom-tat.md) | Không cập nhật: bằng chứng gốc của domain sơ đồ kiến trúc đến 2026-12-24 (`architecture-recovery/`, gồm tóm tắt nhanh, báo cáo baseline, hướng và câu hỏi mở cũ), khảo sát Repository Understanding, báo cáo checkpoint cũ, bản tiếng Anh cũ của file này | Không |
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
