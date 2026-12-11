# Nhật ký quyết định nghiên cứu (Research Decision Log)

[← Về trang chính](RESEARCH_CONTEXT.md)

## Các trạng thái

Tên trạng thái giữ nguyên tiếng Anh. Phần ý nghĩa là **định nghĩa đề xuất, cần xác nhận**.

| Trạng thái | Ý nghĩa |
|---|---|
| `Exploring` | Mới được nhắc đến hoặc đang khảo sát |
| `Shortlisted` | Được giữ lại sau khi thu hẹp |
| `Baseline Verification` | Đang kiểm tra baseline có chạy được không |
| `Reproduced` | Đã chạy được baseline và có ghi lại bằng chứng |
| `Experimenting` | Đang chạy cheap experiment hoặc thí nghiệm nghiên cứu |
| `Selected` | Người dùng đã chọn một cách rõ ràng |
| `Rejected` | Đã loại, có ghi lý do |
| `On Hold` | Tạm dừng |

## Nhật ký

Chỉ thêm dòng mới ở cuối, không sửa dòng cũ. Cột **Bước tiếp theo** do agent đề xuất, người dùng chưa phê duyệt.

| Ngày | Hướng nghiên cứu | Quyết định / Quan sát | Bằng chứng | Trạng thái | Bước tiếp theo |
|---|---|---|---|---|---|
| 2026-12-11 | Repository Understanding | Được nêu là một hướng | Chỉ có bản mô tả nhiệm vụ | `Exploring` | Tìm paper ứng viên có code công khai |
| 2026-12-11 | Multi-Agent Code Generation | Được nêu là một hướng | Chỉ có bản mô tả nhiệm vụ | `Exploring` | Tìm paper, baseline, benchmark ứng viên |
| 2026-12-11 | Agent Coordination | Được nêu là một hướng | Chỉ có bản mô tả nhiệm vụ | `Exploring` | Kiểm tra AsynCodeBench hoặc CooperBench có phù hợp không |
| 2026-12-11 | Agent-Desktop / Computer-Use Agents | Được nêu là một hướng; gắn với OSWorld | Chỉ có bản mô tả nhiệm vụ | `Exploring` | Kiểm tra source và yêu cầu chạy của OSWorld |
| 2026-12-11 | Multi-Agent trong Data Analytics | Được nêu là một lĩnh vực | Chỉ có bản mô tả nhiệm vụ | `Exploring` | Xác định một vấn đề cụ thể |
| 2026-12-11 | Multi-Agent trong Machine Learning | Được nêu là một lĩnh vực | Chỉ có bản mô tả nhiệm vụ | `Exploring` | Xác định một vấn đề cụ thể |
| 2026-12-11 | Multi-Agent trong lĩnh vực khác | Được nhắc đến, chưa nêu lĩnh vực cụ thể | Chỉ có bản mô tả nhiệm vụ | `Exploring` | Quyết định nêu tên lĩnh vực hoặc bỏ |
| 2026-12-11 | Tất cả | Khảo sát web lần đầu, thêm các hướng mới; chưa chạy code, người dùng chưa quyết định gì | [Khảo sát 2026-12-11](09-khao-sat-2026-12-11.md) | `Exploring` | Người dùng xem và chọn hướng để cheap experiment |
| 2026-12-11 | Repository Understanding | Người dùng nêu muốn tìm hiểu domain này; chưa phải lựa chọn đề tài | [Khảo sát domain](10-repository-understanding.md) | `Exploring` | Người dùng chọn nhánh để cheap experiment |
| 2026-12-11 | Repository Understanding | Mở rộng bản đồ thành 6 nhóm, 18 nhánh (cách chia của agent); agent đề xuất shortlist 4 nhánh, người dùng chưa duyệt | [Bản đồ các nhánh](10-repository-understanding.md) | `Exploring` | Người dùng chọn 1–2 nhánh để cheap experiment |

"Multi-Agent trong Software Engineering" đã được bao gồm trong hai dòng Multi-Agent Code Generation và Agent Coordination.
