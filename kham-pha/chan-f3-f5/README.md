# Đo cơ chế chặn F3, F4, F5

Chạy ngày 2026-12-24 · $9.93 theo giá API · Trạng thái: thăm dò, **tập dev** (cơ chế được thiết kế sau khi thấy failure case)

Failure case và số lần chạy gốc: [di-sau-f3-f5](../di-sau-f3-f5/README.md). Đóng băng trước khi chạy: [prereg_sha256.txt](prereg_sha256.txt). Chấm: [score_guard.py](score_guard.py).

## Cơ chế

| | Cơ chế | Cách đo |
|---|---|---|
| F3 (a) | Tự tìm và tải repo config theo `spring.cloud.config.server.git.uri` hoặc đường dẫn cục bộ (luật CR1/CR2 của [bộ kiểm Spring](../../luu-tru/architecture-recovery/spring-verifier/README.md)) | Luật tìm đúng repo config cho 5/5 app; kết quả khi có repo config là điều kiện "cfg" đã chạy 5 lần |
| F3 (b) | Khi không có repo config: thêm kết luận `unknown` vào prompt ([prompt_v0_unknown.txt](prompt_v0_unknown.txt)) | 5 app × 5 lần |
| F4 | Quét deterministic các dấu hiệu điều kiện (`@ConditionalOn*`, `@Profile`, profile Maven, cờ trong script build), đưa vào prompt làm gợi ý ([cond_hints.py](cond_hints.py), [run_hints.sh](run_hints.sh)) | apollo, mall × 5 lần |
| F5 G1 | Chỉ giữ quan hệ có trong đồ thị phụ thuộc tĩnh (Spoon) | 20 sơ đồ đã sinh, 1205 quan hệ; không tốn tiền |
| F5 G2 | Cho V0 kiểm lại từng sơ đồ đã sinh, chỉ giữ quan hệ V0 xác nhận | 20 sơ đồ |

## Kết quả

### F3: cả hai cơ chế chặn hết cạnh giả; (b) phải trả giá bằng việc từ chối kết luận

| | Cạnh giả bị nhận | Cạnh cần repo config | Cạnh GT khác (620) |
|---|---|---|---|
| Không có repo config (baseline) | 4/75 | 59 supported (suy luận) | 478 supported, 65 conditional |
| (a) Tải repo config | **0/75** | 60 supported, 35 lần trích file repo config | 489 supported, 59 conditional |
| (b) Prompt có `unknown` | **0/75** | **50 unknown**, 10 supported | 434 supported, 60 conditional, **63 unknown** |

- (a) tốt nhất: chặn hết cạnh giả mà không mất kết luận nào. Điều kiện là tìm được repo config (5/5 app ở đây).
- (b) dùng được khi không tải được repo config: agent ghi `unknown` cho 50/65 cạnh chỉ có suy luận, và không nhận cạnh giả nào. Cái giá là khoảng 10% cạnh GT khác (63/620) cũng thành `unknown`.

### F4: cơ chế gợi ý **không có tác dụng**

| | 4 quan hệ có điều kiện ghi "conditional" | apollo `AdminService->ConfigService` | Quan hệ khác đúng nhãn |
|---|---|---|---|
| Prompt gốc | 15/20 | supported 3, not_supported 2 | 120/120 |
| + gợi ý điều kiện | 15/20 | supported 3, not_supported 2 | 120/120 |

Nguyên nhân (đọc lý do của agent và danh sách gợi ý):
1. **Bộ quét bỏ sót dòng quyết định.** Script build chính thức của apollo đặt profile bằng `-Dapollo_profile=github,database-discovery` (`scripts/build.sh:45`). Bộ quét chỉ tìm `-P` và `spring.profiles.active`, lại cắt ở 80 dòng.
2. **"Mặc định" có hai nghĩa.** Ở 3 lần nói "supported", agent mô tả đúng điều kiện ("Eureka bật theo mặc định trong code vì `matchIfMissing=true`; các profile discovery khác tắt nó"), nhưng chọn mặc định trong code. Nhãn thì theo mặc định của script build chính thức (database discovery). Một phần failure case này nằm ở **định nghĩa**, không chỉ ở agent.

Theo luật dừng đã chốt, mình không sửa regex rồi chạy lại trên cùng dữ liệu này, vì làm vậy là chỉnh cho vừa tập dev. Muốn thử lại phải có: (1) định nghĩa "mặc định" ghi rõ trong prompt và nhãn, (2) thêm quan hệ kiểu profile/build ở repo khác làm tập test.

### F5: cho V0 kiểm lại sau khi sinh gần như hoàn hảo

| | Quan hệ không tham chiếu còn lại (trên 74) | Quan hệ có tham chiếu bị gỡ nhầm (trên 1131) | Chi phí |
|---|---|---|---|
| G1 đồ thị tĩnh (Spoon) | 0 | 72 (6.4%) | 0 |
| **G2 V0 kiểm lại** | **1** | **0** | $4.16 (khoảng $0.21 mỗi sơ đồ) |

- G1 gỡ hết quan hệ tự thêm, nhưng gỡ nhầm 72 quan hệ có thật theo quy ước khác (exception, kiểu lồng nhau mà Spoon không đếm).
- G2 gỡ 73/74 quan hệ tự thêm và không gỡ nhầm quan hệ nào.

## Tổng hợp failure case và cơ chế chặn

| | Failure case | Cơ chế | Kết quả (tập dev) |
|---|---|---|---|
| F1 | Đi tắt ở sơ đồ lớn | Quét trước + chạy lại có chọn lọc ([di-sau-f1-f2](../di-sau-f1-f2/README.md)) | 2 lần hỏng về mức bình thường, +9.5% chi phí |
| F2 | Sót quan hệ cùng package | Quét trước | Chặn hết |
| F3 | Suy luận thay cho bằng chứng | (a) Tải repo config; (b) kết luận `unknown` | Cạnh giả 4/75 → 0/75; (b) mất 10% kết luận |
| F4 | Quan hệ có điều kiện theo profile/build | Gợi ý điều kiện | **Không cải thiện**; nguyên nhân: bộ quét sót cờ riêng của dự án, và "mặc định" chưa được định nghĩa |
| F5 | Quan hệ tự thêm khi sinh sơ đồ cho tài liệu | V0 kiểm lại sau khi sinh | 74 → 1, không gỡ nhầm |

## Giới hạn

- Mọi cơ chế đều được thiết kế sau khi thấy failure case (tập dev). Cần tập test mới để khẳng định.
- F3: 5 app Spring Cloud cũ; 15 cạnh giả mỗi lần chạy.
- F4: 1 quan hệ kiểu profile/build.
- F5: thước đo "có tham chiếu" là tìm tên trong code. G1 dùng Spoon, khác với thước đo, nên không bị vòng tròn; G2 dùng V0, cũng khác thước đo.
