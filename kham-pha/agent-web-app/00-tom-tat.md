# Khảo sát bề nổi: agent xây web app (H1)

[← Các hướng](../../06-huong-nghien-cuu.md) · Tra cứu ngày 2026-12-24 · Trạng thái: **chạm trần theo điều kiện dừng** sau khi tự chạy 3 project Web-Bench (2026-12-24), xem mục 8

Bài toán: agent nhận yêu cầu bằng ngôn ngữ tự nhiên, rồi xây một web app (frontend, backend, database) chạy được và làm đúng chức năng.

Mọi con số dưới đây là **kết quả công bố, nhóm chưa tự kiểm** (`Not verified`). Số đọc từ trang arXiv (abs và HTML) ngày 2026-12-24. Các benchmark chấm khác nhau nên không so trực tiếp được.

## 1. Benchmark

| Benchmark | Ngày | Bài toán | Cách chấm | Agent mạnh nhất đạt | Code, dữ liệu |
|---|---|---|---|---|---|
| [Web-Bench](https://arxiv.org/abs/2505.07473) | 05/2025 | 50 project × 20 task nối tiếp (1000 task), web standard và framework | **Test E2E Playwright, không dùng LLM** | Claude 3.7 Sonnet 25.1% Pass@1 (bài gốc). [WatchPoint](https://arxiv.org/abs/2609.26204) (08/2026): **Claude Code + Sonnet 4.6: 13.4% P@1, 21.5% P@2**; GLM-5 trên OpenHands: 25.0% / 44.5% | [github.com/bytedance/web-bench](https://github.com/bytedance/web-bench) (Apache 2.0) |
| [WebGen-Bench](https://arxiv.org/abs/2505.03733) | 05/2025 | 101 yêu cầu, 647 test case, xây site từ đầu | UI agent tự bấm thử rồi trả YES/PARTIAL/NO (LLM chấm) | Bolt.diy + DeepSeek-R1: 27.8; WebGen-LM-32B: 38.2 (model 2025, chưa có Claude 4) | [github.com/mnluzimu/WebGen-Bench](https://github.com/mnluzimu/WebGen-Bench) |
| [FullStack-Bench](https://arxiv.org/abs/2602.03798) | 02/2026 | 101 yêu cầu của WebGen-Bench; 647 test frontend, 604 backend, 389 database; Next.js, NestJS, PostgreSQL | GUI agent chấm frontend; LLM chấm backend và database, có kiểm log DB | FullStack-Dev (Qwen3-Coder-480B): FE 67.8, BE 83.4, DB 77.9. Không đo Claude | [github.com/mnluzimu/FullStack-Agent](https://github.com/mnluzimu/FullStack-Agent) |
| [InteractWeb-Bench](https://arxiv.org/abs/2604.27419) | 04/2026 | 404 ca: người dùng không chuyên, yêu cầu thiếu hoặc nhiễu | Evaluator kiểu WebVoyager (GPT-5-mini chấm) | Khoảng 39–45% (bảng khó đọc cột). Không đo Claude | [github.com/AIforIP/InteractWeb-Bench](https://github.com/AIforIP/InteractWeb-Bench) |
| [Asuka-Bench](https://arxiv.org/abs/2606.05920) | 06/2026 | 50 task, tối đa 3 vòng người dùng giả lập phản hồi | LLM chấm theo 784 tiêu chí | Tốt nhất chỉ 52% project hoàn thành sau 3 vòng (GPT-5.4, OpenHands); **Claude Code + Sonnet 4.6: 46%** | Không thấy |
| [NL2FullStack](https://arxiv.org/abs/2612.11756) | 11/2026 | 89 task (9 công khai): Node/Express + PostgreSQL theo yêu cầu nghiệp vụ | **Deterministic, không dùng LLM**: DB, HTTP, giao diện | Claude Opus 4.8 (OpenHands): 67.6%, pass@5 85.4% | Chỉ 9 task + grader công khai |

Một nghiên cứu thực nghiệm ([arXiv 2608.20903](https://arxiv.org/abs/2608.20903), 08/2026) so Copilot, Cursor, Windsurf trên 5 web app: CRUD và đăng nhập đã "chín", kiến trúc ít gặp (task queue) sinh lỗi nhiều hơn hẳn. Abstract không có số liệu.

## 2. Giải pháp đã có (cũng là đối thủ)

| Hệ thống | Ý tưởng | Kết quả công bố |
|---|---|---|
| WatchPoint (08/2026) | Người dùng giả lập kiểm app đang chạy (DOM, endpoint, style) rồi phản hồi cho agent | Cứu lại 57.6% số task nó chẩn đoán; người kiểm thật: 54.5% |
| FullStack-Agent (02/2026) | Agent tự viết test trong lúc phát triển, cộng dữ liệu dịch ngược từ repo để huấn luyện | Hơn SOTA trước 8.7% / 38.2% / 15.9% (FE / BE / DB) |
| WebGen-Agent, TDDev, Bolt.diy | Phản hồi từ ảnh chụp màn hình và GUI agent; phát triển theo test | Là baseline trong FullStack-Bench |

**Hướng "agent tự kiểm app rồi sửa" đã đông người làm**: WatchPoint, Asuka-Bench, FullStack-Agent, WebGen-Agent, TDDev.

## 3. Agent hỏng ở đâu (theo các bài)

- **FullStack-Bench** (300 lỗi lấy mẫu): frontend "chức năng chưa làm" 29.7%, "nút không phản hồi" 23.7%; backend "không chạm DB" 34.3%, "API chưa làm" 33.3%; database "DB rỗng" 46.7%.
- **NL2FullStack**: lỗi backend phổ biến nhất là **quá chặt**, từ chối dữ liệu hợp lệ, chiếm 32–40% số lần hỏng ở 4/5 model.
- **InteractWeb-Bench**: agent "làm mù" (blind execution), sinh thừa code để bù yêu cầu thiếu; nhạy với thiếu thông tin hơn với nhiễu.
- **Web-Bench / WatchPoint**: task nối tiếp nên lỗi dồn; GLM-5 trên project calculator tụt từ 11/20 xuống 4/20 khi thêm phản hồi. **Không bài nào phân loại vì sao Claude Code hỏng trên Web-Bench.** WatchPoint chỉ ghi con số 13.4% một phần do cách Claude Code thử lại.

## 4. Nhận xét ban đầu (giả thuyết, chưa kiểm)

1. **Agent đời mới vẫn ở mức giữa.** Đây là khác biệt lớn nhất so với domain sơ đồ: trên Web-Bench, Claude Code chỉ đạt 13.4%; trên Asuka-Bench, 46%.
2. **Phần lớn benchmark chấm bằng LLM hoặc GUI agent.** Chỉ Web-Bench và NL2FullStack chấm deterministic. Với nhóm không có chuyên gia (D9), hai benchmark này là chỗ đo đáng tin nhất.
3. **Con số 13.4% của Claude Code trên Web-Bench thấp bất thường** so với các agent khác, và chưa ai giải thích. Tự chạy lại và phân loại lỗi là bước rẻ, trực tiếp nhất.
4. **Rủi ro trùng:** ý tưởng phản hồi và tự kiểm đã có nhiều bài. Nếu có gap, nhiều khả năng nằm ở chỗ khác, ví dụ lỗi dồn qua task nối tiếp hoặc backend và dữ liệu (NL2FullStack).

## 5. Rủi ro model mới đã chạm trần (tra ngày 2026-12-24)

- Các số ở mục 1 đo trên model đến Sonnet 4.6 và Opus 4.8. Model Claude hiện tại (họ 5.x) chưa có số đo trên Web-Bench.
- [llm-stats](https://llm-stats.com/benchmarks/web-bench) (cập nhật 2026-12-23) ghi **Seed 2.1 Pro của ByteDance (chính nhóm làm Web-Bench) đạt 0.784, Seed 2.1 Turbo đạt 0.736**. Trang ghi "Self-reported", "Unverified". Không ghi Pass@1 hay Pass@2, không ghi harness. Bài giới thiệu Seed 2.1 (06/2026), trong phần đã đọc, không nhắc Web-Bench. `Not verified`.
- Nếu con số này đúng là Pass@1, model mới đã tiến gần ngưỡng loại 85%. Cách duy nhất để biết với Claude hiện tại là tự chạy thử nhỏ.

## 6. Cách gắn Claude Code vào Web-Bench (đọc repo và wiki ngày 2026-12-24)

- Repo: 303 sao, đẩy code lần cuối 2026-04-30, Apache 2.0. 50+ project trong `projects/`, mỗi project có `tasks.jsonl` (20 task) và `test/task-N.spec.js` (Playwright).
- Có sẵn **Agent Server** cho agent dạng CLI: `agents/qwen-code/main.py` chỉ dựng lệnh `qwen --yolo --prompt "<task + lỗi>"` trong thư mục làm việc. Gắn Claude Code là đổi lệnh này thành `claude -p ...`. Evaluator gọi qua `agentMode: "http"`, `agentEndPoint`. Request gồm `files`, `task`, `error`.
- Chọn phạm vi bằng `projects`, `startTask`, `endTask`; song song bằng `maxdop`, `httpLimit`.
- Cài: Node 22+, pnpm 9.12.0, rush 5.140.0, Playwright 1.49.1 (`rush update`, `rush build`, `rush eval`). Wiki có hướng dẫn cho Mac. Agent chạy với quyền bỏ qua xác nhận, nên phải chạy trong Docker hoặc thư mục cách ly.
- **Chưa rõ:** task hỏng thì project có dừng không; Pass@2 thử lại mấy lần. Wiki không ghi, cần đọc package `@web-bench/evaluator`.
- **Chi phí:** không nguồn nào ghi. Ước đoán thô (chưa đo): $0.1–0.5 mỗi task với Sonnet, tức $2–10 mỗi project. Sẽ đo trên 3 task đầu rồi báo trước khi chạy tiếp.

## 7. Bước tiếp theo (đề xuất, chưa duyệt)

1. Đọc kỹ repo Web-Bench: cách chạy harness, Docker, cách gắn Claude Code, chi phí ước tính cho một phần nhỏ (ví dụ 2–3 project × 20 task).
2. Chốt điều kiện dừng trước khi chạy: agent đạt ≥ 85% thì bỏ; ≤ 5% thì bỏ; ở giữa thì đọc tay các ca hỏng, từ một nửa trở lên cùng một kiểu sửa được bằng hệ thống thì mới đi tiếp.
3. Báo chi phí trước khi chạy.

## 8. Kết quả tự chạy (2026-12-24)

Claude Code (`claude-sonnet-5-5`, chỉ đọc/ghi file) trên 3 project Web-Bench bằng harness gốc: react, expressjs, threejs. Chi tiết, script, SHA-256 và báo cáo gốc: [pilot-3task/](pilot-3task/README.md).

| Project | pass@1 (harness, tính theo chuỗi) | pass@2 (harness) | Qua ngay lần đầu |
|---|---|---|---|
| react | 40% | 100% | 19/20 |
| expressjs | 25% | 100% | 17/20 |
| threejs | 20% | 65% (dừng ở task-14) | 12/15 |

- Tính theo task: 54/55 task qua trong 2 lần. Lần hỏng hẳn duy nhất (threejs task-14) nằm ở một test có vẻ kiểm cách cài đặt chứ không kiểm hành vi (nhận định của agent, chưa có người thứ hai kiểm).
- Lỗi lần đầu là hiểu sai đề, ví dụ "dưới" trong không gian 3D là trục nào. Một thông báo lỗi test là đủ để agent tự sửa. Không thấy kiểu lỗi lặp lại để xây hệ thống.
- So với WatchPoint (Sonnet 4.6, 13.4% pass@1 trên toàn bộ benchmark): model hiện tại tốt hơn nhiều. Số liệu trong paper chậm vài tháng so với model mới nhất.
- Tổng chi phí: $4.61 theo giá API, khoảng nửa buổi.
- **Kết luận theo điều kiện dừng đã chốt: H1 chạm trần với model hiện tại.** n = 1, 3/50 project.
