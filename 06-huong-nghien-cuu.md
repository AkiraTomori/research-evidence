# Các hướng nghiên cứu (cập nhật 2026-12-24)

[← Về trang chính](RESEARCH_CONTEXT.md)

File này ghi các hướng **ngoài** domain sơ đồ kiến trúc mà nhóm đã xét ngày 2026-12-24. Domain sơ đồ được khép sáng 2026-12-24 (agent kiểm sơ đồ đúng 97–99%), rồi người dùng quay lại khảo sát cùng ngày; toàn bộ kết quả và phạm vi ứng viên của domain đó nằm ở [tổng hợp domain sơ đồ](kham-pha/00-tong-hop-so-do-kien-truc.md). Repository Understanding khép trước đó: [luu-tru/repository-understanding/](luu-tru/repository-understanding/00-tom-tat.md).

**Chưa chọn hướng.** Người dùng, nhóm và giảng viên quyết định giữa domain sơ đồ (đề tài đã đăng ký) và các hướng dưới đây. Cả H1, H2, H3 đều có điểm "có mới" là 1.

## Bài học dùng để lọc hướng mới

Domain sơ đồ mất nhiều tuần mới biết agent đã làm gần hết. Lần này, trước khi đầu tư, trả lời trong 1–2 ngày: **agent mạnh nhất hiện nay làm được bao nhiêu phần bài toán?**
- Gần 100%: không còn chỗ cho đóng góp (domain sơ đồ).
- Gần 0%: quá khó với nhóm.
- Ở giữa, sai theo kiểu đo được và sửa được bằng hệ thống: phù hợp.

Thêm các điều kiện giảng viên đã dặn: paper từ 2025 có công trình làm tiếp, kế thừa repo có sẵn, chấm tự động bằng tỉ lệ (nhóm không có chuyên gia, D9), không đấu compute.

## Ứng viên (tìm ngày 2026-12-24)

Mọi con số dưới đây là **kết quả công bố, nhóm chưa tự chạy** (`Not verified`). Các benchmark khác nhau về cách chấm nên không so trực tiếp được với nhau.

| | H1. Agent làm web app nhiều bước | H2. Agent dựng môi trường cho repo | H3. Agent sửa lỗi khi nâng cấp thư viện Java | 4 | **1** | 3 | 4 | 2 | Ít nhất 7 bài năm 2026: Byam v3, BigBag (78.6% lỗi biên dịch BUMP), DepRepair, DepBench ("Update from Hell": tốt nhất ~49–51%, **riêng Maven/Java dễ nhất 70.8%**, bài đã tự đề xuất cách sửa DepUpgrader), BreakGuard, routing study, Who Broke Me?; DepUpgrade (ASE 2026) báo 96.7% trên 123 ca migrate Java. **Đã có sản phẩm:** GitHub giao cảnh báo Dependabot cho Copilot/Claude/Codex sửa (04/2026), GitLab Duo tự sửa khi nâng cấp làm gãy pipeline (07/2026), fossabot. Hạ "có mới" xuống 1, nâng "mình hiểu" lên 2 (người dùng, 2026-12-24): **suy từ đọc tài liệu, chưa tự chạy**; số DepRepair, DepUpgrade lấy từ đoạn trích tìm kiếm, chưa mở bài gốc |
|---|---|---|---|
| Bài toán | Xây một web app qua 20 task nối tiếp, task sau dựa trên code task trước | Từ máy Linux trống, cài và cấu hình để repo build và chạy được test | Thư viện lên phiên bản mới làm build gãy; agent sửa code cho build và test qua lại |
| Paper gốc (≥ 2025) | Web-Bench, ByteDance, 05/2025 ([arXiv 2505.07473](https://arxiv.org/abs/2505.07473)) | SetupBench, Microsoft, 07/2025 ([arXiv 2507.09063](https://arxiv.org/abs/2507.09063)); EnvBench, ICLR 2025 ([arXiv 2503.14443](https://arxiv.org/abs/2503.14443)) | Byam, 05/2025 ([arXiv 2505.07522](https://arxiv.org/abs/2505.07522)) trên BUMP; FreshBrew, NeurIPS 2025 ([arXiv 2510.04852](https://arxiv.org/abs/2510.04852)) |
| Agent mạnh nhất đạt | Claude 3.7 Sonnet 25.1% Pass@1 (paper gốc). WatchPoint (2026) báo Claude Code + Sonnet 4.6 chỉ 13.4% | SetupBench: Claude 4 đạt 62.4% (bài gốc); OpenHands 38.9–57.4% ở nhóm dựng repo, 20.0–53.3% ở nhóm cấu hình DB. Multi-Docker-Eval: tối đa 37.7%. EnvBench: 6.69% Python, 29.47% JVM | Byam 27% build thành công (agent của Frunkte & Krinke khoảng 20–23%, theo lời Byam). FreshBrew: 52.3% lên JDK 17 |
| Công trình làm tiếp | WatchPoint ([arXiv 2609.26204](https://arxiv.org/pdf/2609.26204)): người dùng giả lập kiểm app thật rồi phản hồi cho agent | Repo2Run, Multi-Docker-Eval ([arXiv 2512.06915](https://arxiv.org/abs/2512.06915)), ResearchEnvBench | FreshBrew, Byam là hai nhánh song song |
| Repo, dữ liệu | [github.com/bytedance/web-bench](https://github.com/bytedance/web-bench) (Apache 2.0), dữ liệu HF cc-by-4.0, chạy bằng Docker | [github.com/microsoft/SetupBench](https://github.com/microsoft/SetupBench) (MIT), 93 instance | BUMP (chains-project): 571 ca, mỗi ca một Docker image (khoảng 1,142 image, nặng). Dữ liệu FreshBrew: phát hành "khi được nhận", chưa rõ đã có chưa |
| Chấm tự động | Có: test E2E bằng Playwright | Có: chạy test sau khi dựng | Có: build, test, giữ coverage |
| Hợp kỹ năng nhóm (Node, React, Docker) | Rất hợp | Hợp (Docker) | Vừa (Java, Maven) |
| Rủi ro thấy trước | WatchPoint đã làm hướng phản hồi; cần tìm chỗ hở khác. Chưa rõ chi phí chạy 1,000 task | Repo2Run báo 86% trên tập khác, nên điểm thấp có thể do cách chấm chứ không do bài toán khó; cần tự chạy để biết | Tải image nặng; dữ liệu FreshBrew có thể chưa công khai |

### Số liệu 2026 (đọc ngày 2026-12-24)

- **H1:** Claude Code + Sonnet 4.6 đạt 13.4% Pass@1 trên Web-Bench ([WatchPoint](https://arxiv.org/abs/2609.26204), 08/2026); 46% trên Asuka-Bench. Chi tiết: [kham-pha/agent-web-app/](kham-pha/agent-web-app/00-tom-tat.md).
- **H2:** HerAgent ([arXiv 2611.18443](https://arxiv.org/abs/2611.18443), 11/2026) đạt 90.7% trên SetupBench và 94.0% trên Repo2Run với gpt-5.4 (tính thành công nếu 1 trong 3 lần qua). FDE-Bench (09/2026): 52.9–75.0%; DeployBench (06/2026): 7.8–51.0%. Benchmark cũ đã gần trần; còn chỗ ở triển khai và artifact nghiên cứu, nhưng rất đông bài.
- **H3:** Claude Code + Opus 4.8 đạt 41.4% trên DepBench (["Update from Hell"](https://arxiv.org/abs/2608.30300), 11/2026); BigBag ([arXiv 2606.24446](https://arxiv.org/abs/2606.24446), 06/2026) sửa được 78.6% lỗi biên dịch trên BUMP.

**Người dùng chọn khảo sát H1 trước (2026-12-24).** Kết quả tự chạy cùng ngày: Claude Code (`claude-sonnet-5-5`) qua 54/55 task của 3 project Web-Bench trong 2 lần thử, $4.61, nên H1 **chạm trần** theo điều kiện dừng. Chi tiết: [kham-pha/agent-web-app/pilot-3task](kham-pha/agent-web-app/pilot-3task/README.md).

## Lookahead Table cho H1–H3 và domain sơ đồ (2026-12-24)

Theo mẫu MAP của [training](tham-khao/03-quy-trinh-chon-de-tai.md): thang 1–5, sơ bộ, để nhóm chấm lại. Điểm do agent đề xuất dựa trên bằng chứng ở cột cuối; **chưa phải điểm của nhóm**.

| Hướng | Có ích? | Có mới? | Có làm được? | Có dữ liệu? | Mình hiểu đến đâu? | Căn cứ |
|---|---|---|---|---|---|---|
| H1. Agent xây web app | 4 | **1** | 5 | 5 | 4 | Tự chạy 3 project Web-Bench: Claude Code qua 54/55 task trong 2 lần, $4.61. Hướng "agent tự kiểm app" đã đông bài (WatchPoint, FullStack-Agent, Asuka-Bench). Harness đã dựng xong |
| H1b. Kiểm chất lượng test của benchmark web | 3 | 2 | 4 | 4 | 2 | OpenAI (02/2026) đã làm cho SWE-bench: 59.4% task model hay hỏng có test lỗi. Chưa thấy ai làm cho benchmark web. Ở Web-Bench mới thấy 2 dấu hiệu (threejs task-14, lời giải mẫu `draw` hỏng test cảm ứng). Đang chờ kết quả 5 project |
| H2. Agent dựng môi trường cho repo | 4 | **1** | 3 | 4 | 2 | HerAgent (11/2026): 90.7% SetupBench, 94.0% Repo2Run; benchmark mới khó hơn (DeployBench 7.8–51.0%, FDE-Bench 52.9–75.0%). Ít nhất 6 bài riêng năm 2026 (EvoConfig, RAT, DeployBench, EnvPilot, FDE-Bench, HerAgent), cộng nhiều bài 2025; mỗi benchmark khó hơn ra đời vài tháng đã có bài nhắm vào. Hạ "có mới" từ 2 xuống 1 (người dùng, 2026-12-24): **điểm suy từ đọc tài liệu, chưa tự chạy** (khác H1 và sơ đồ là đã đo). Cần Docker, tải nhiều |
| H3. Agent sửa lỗi khi nâng cấp thư viện Java | 4 | 2 | 3 | 4 | 1 | BigBag (06/2026) sửa được 78.6% lỗi biên dịch trên BUMP; phần lỗi ẩn (DepBench, 11/2026) Claude Code + Opus 4.8 đạt 41.4%, tốt nhất 49.3%. Java/Maven, image Docker nặng. Mới đọc abstract và bảng, chưa chạy |
| Sơ đồ kiến trúc (sinh và kiểm sơ đồ từ code), điểm chấm lúc khép domain | 4 | **1** | 5 | 4 | 5 | Nhu cầu có thật (khảo sát ICSA 2024: 64% coi tài liệu lỗi thời là vấn đề lớn; sơ đồ chủ repo apollo, mall đều cũ). Agent Claude Code kiểm sơ đồ đúng 97–99% trên 6 repo, tới 1013 quan hệ; baseline sinh sơ đồ mức service gần trần; multi-agent không tốt hơn một agent. Dữ liệu có (ArDoCo, microSecEnD) nhưng tham chiếu lệch code, nhóm phải tự dựng đáp án. Làm nhiều tuần, đủ công cụ. [Lưu trữ](luu-tru/architecture-recovery/00-tom-tat.md) |

Đọc nhanh: cả bốn hướng H1, H2, H3 và domain sơ đồ đều có điểm "có mới" là 1. H1 và sơ đồ là đã đo (nhóm tự chạy agent, agent làm gần hết). H2 và H3 suy từ đọc: benchmark cũ gần trần, mỗi benchmark khó hơn ra đời vài tháng đã có nhiều bài nhắm vào, và H3 đã có sản phẩm của GitHub, GitLab. Chỉ còn H1b ở mức 2, chưa đo: cần đọc code 3 ca agent hỏng hẳn trên Web-Bench (threejs task-14, angular task-8, nosql task-15) để biết lỗi do agent hay do test.

## Kiểm tra 1–2 ngày cho từng ứng viên (chưa chạy)

Cho mỗi hướng nhóm muốn xét: lấy 10–20 task, chạy Claude Code (`claude -p`, Sonnet) đúng một lần, ghi tỉ lệ đạt và chi phí, rồi đọc tay các ca hỏng xem lỗi có lặp lại theo kiểu nào không. Báo chi phí ước tính trước khi chạy.
