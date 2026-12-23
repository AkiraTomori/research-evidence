# Tiêu chí chọn paper, baseline và benchmark

[← Về trang chính](../RESEARCH_CONTEXT.md)

## Tiêu chí của nhóm

*Do người dùng đặt ra (bản mô tả nhiệm vụ 2026-12-11).*

- [ ] Paper từ **năm 2025 trở đi**, khi phù hợp với chủ đề.
- [ ] Có **source code công khai**.
- [ ] Có **benchmark hoặc dataset** đủ rõ ràng.
- [ ] Có **hướng dẫn tái lập** thí nghiệm.
- [ ] Chạy được trong giới hạn **phần cứng và thời gian** của nhóm.
- [ ] Kiểm tra được **Input, Output, Dependencies, Runtime, Evaluation Metrics**.

## Quy tắc xác minh

*Do người dùng đặt ra.*

- Đối chiếu paper với **implementation thực tế**.
- **Không** kết luận baseline khả thi chỉ dựa trên abstract, README hoặc việc repository tồn tại.
- Nếu baseline không chạy được: phân tích nguyên nhân, thử phương án thay thế hoặc **reproduction một phần** trước khi loại bỏ hướng nghiên cứu.

## Hướng dẫn từ training

> **Nguồn:** [Training lúc bắt đầu đồ án / khóa luận](https://app.notion.com/p/tdquang7/Training-l-c-b-t-u-n-kh-a-lu-n-4238139672a080aca969fd05a0176cab), trang con *"Các gợi ý bắt đầu đồ án / khóa luận"*. Truy cập 2026-12-11.

### Tìm xu hướng (Trend Scouting)

| Nguồn | Dùng để |
|---|---|
| Hugging Face | Model đang trending, demo có sẵn |
| arXiv | Paper mới mỗi ngày |
| Hội nghị top (rank A/A\*): NeurIPS, ICML, ACL… | Paper đã qua bình duyệt |
| GitHub trending | Repo nhiều ⭐ |

Khi lướt paper, không cần hiểu hết. Chỉ cần trả lời: **bài toán gì? Input/Output là gì? Dùng AI hay thuật toán gì?**

### Chọn paper có code (cực kỳ quan trọng)

- Có GitHub hoặc demo.
- Có hướng dẫn chạy (README rõ ràng).
- Không yêu cầu GPU quá mạnh.

> Training nhấn mạnh: **không chạy được baseline thì gần như chắc chắn thất bại khóa luận**. Đây là lý do nhóm đặt quy tắc D1 (feasibility-first) ở [01](../01-boi-canh-va-uu-tien.md). Cách xử lý khi baseline chưa chạy được vẫn theo quy tắc xác minh của nhóm ở trên.

### Đọc paper theo kiểu "engineering"

Ở giai đoạn khảo sát, không cần đọc như nghiên cứu sinh. Mỗi paper chỉ cần rút ra:

| Mục | Câu hỏi |
|---|---|
| **Problem** | Giải quyết cái gì? |
| **Approach** | Làm theo cách nào? |
| **Limitation** | Còn thiếu gì? Đây thường là nguồn của research gap. |

## Ghi lại kết quả kiểm tra

Dùng [mẫu kiểm tra baseline](mau/kiem-tra-baseline.md).
