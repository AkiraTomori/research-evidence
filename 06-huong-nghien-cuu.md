# Các hướng nghiên cứu (cập nhật 2026-12-24)

[← Về trang chính](RESEARCH_CONTEXT.md)

Domain sơ đồ kiến trúc đã khép lại ngày 2026-12-24: agent (Claude Code) kiểm sơ đồ đúng 97–99% ở mọi chỗ đã thử, nên không còn đủ chỗ cho đóng góp. Toàn bộ bằng chứng nằm ở [luu-tru/architecture-recovery/](luu-tru/architecture-recovery/00-tom-tat.md); trang tóm tắt cũ là [TOM-TAT-NHANH](luu-tru/architecture-recovery/TOM-TAT-NHANH.md). Repository Understanding khép trước đó: [luu-tru/repository-understanding/](luu-tru/repository-understanding/00-tom-tat.md).

**Chưa chọn hướng mới.** Người dùng và giảng viên quyết định. Đề tài đã đăng ký tạm gác lại (người dùng, 2026-12-24), không dùng làm điều kiện lọc hướng.

## Bài học dùng để lọc hướng mới

Domain sơ đồ mất nhiều tuần mới biết agent đã làm gần hết. Lần này, trước khi đầu tư, trả lời trong 1–2 ngày: **agent mạnh nhất hiện nay làm được bao nhiêu phần bài toán?**
- Gần 100%: không còn chỗ cho đóng góp (domain sơ đồ).
- Gần 0%: quá khó với nhóm.
- Ở giữa, sai theo kiểu đo được và sửa được bằng hệ thống: phù hợp.

Thêm các điều kiện giảng viên đã dặn: paper từ 2025 có công trình làm tiếp, kế thừa repo có sẵn, chấm tự động bằng tỉ lệ (nhóm không có chuyên gia, D9), không đấu compute.

## Ứng viên (tìm ngày 2026-12-24)

Mọi con số dưới đây là **kết quả công bố, nhóm chưa tự chạy** (`Not verified`). Các benchmark khác nhau về cách chấm nên không so trực tiếp được với nhau.

| | H1. Agent làm web app nhiều bước | H2. Agent dựng môi trường cho repo | H3. Agent sửa lỗi khi nâng cấp thư viện Java |
|---|---|---|---|
| Bài toán | Xây một web app qua 20 task nối tiếp, task sau dựa trên code task trước | Từ máy Linux trống, cài và cấu hình để repo build và chạy được test | Thư viện lên phiên bản mới làm build gãy; agent sửa code cho build và test qua lại |
| Paper gốc (≥ 2025) | Web-Bench, ByteDance, 05/2025 ([arXiv 2505.07473](https://arxiv.org/abs/2505.07473)) | SetupBench, Microsoft, 07/2025 ([arXiv 2507.09063](https://arxiv.org/abs/2507.09063)); EnvBench, ICLR 2025 ([arXiv 2503.14443](https://arxiv.org/abs/2503.14443)) | Byam, 05/2025 ([arXiv 2505.07522](https://arxiv.org/abs/2505.07522)) trên BUMP; FreshBrew, NeurIPS 2025 ([arXiv 2510.04852](https://arxiv.org/abs/2510.04852)) |
| Agent mạnh nhất đạt | Claude 3.7 Sonnet 25.1% Pass@1 (paper gốc). WatchPoint (2026) báo Claude Code + Sonnet 4.6 chỉ 13.4% | SetupBench: OpenHands 38.9–57.4% ở nhóm dựng repo, 20.0–53.3% ở nhóm cấu hình DB. Multi-Docker-Eval: tối đa 37.7%. EnvBench: 6.69% Python, 29.47% JVM | Byam 27% build thành công (agent của Frunkte & Krinke khoảng 20–23%, theo lời Byam). FreshBrew: 52.3% lên JDK 17 |
| Công trình làm tiếp | WatchPoint ([arXiv 2609.26204](https://arxiv.org/pdf/2609.26204)): người dùng giả lập kiểm app thật rồi phản hồi cho agent | Repo2Run, Multi-Docker-Eval ([arXiv 2512.06915](https://arxiv.org/abs/2512.06915)), ResearchEnvBench | FreshBrew, Byam là hai nhánh song song |
| Repo, dữ liệu | [github.com/bytedance/web-bench](https://github.com/bytedance/web-bench) (Apache 2.0), dữ liệu HF cc-by-4.0, chạy bằng Docker | [github.com/microsoft/SetupBench](https://github.com/microsoft/SetupBench) (MIT), 93 instance | BUMP (chains-project): 571 ca, mỗi ca một Docker image (khoảng 1,142 image, nặng). Dữ liệu FreshBrew: phát hành "khi được nhận", chưa rõ đã có chưa |
| Chấm tự động | Có: test E2E bằng Playwright | Có: chạy test sau khi dựng | Có: build, test, giữ coverage |
| Hợp kỹ năng nhóm (Node, React, Docker) | Rất hợp | Hợp (Docker) | Vừa (Java, Maven) |
| Rủi ro thấy trước | WatchPoint đã làm hướng phản hồi; cần tìm chỗ hở khác. Chưa rõ chi phí chạy 1,000 task | Repo2Run báo 86% trên tập khác, nên điểm thấp có thể do cách chấm chứ không do bài toán khó; cần tự chạy để biết | Tải image nặng; dữ liệu FreshBrew có thể chưa công khai |


## Kiểm tra 1–2 ngày cho từng ứng viên (chưa chạy)

Cho mỗi hướng nhóm muốn xét: lấy 10–20 task, chạy Claude Code (`claude -p`, Sonnet) đúng một lần, ghi tỉ lệ đạt và chi phí, rồi đọc tay các ca hỏng xem lỗi có lặp lại theo kiểu nào không. Báo chi phí ước tính trước khi chạy.
