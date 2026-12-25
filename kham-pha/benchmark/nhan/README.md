# Nhãn nháp 54 quan hệ ở 3 repo mới (gán mù)

Làm ngày 2026-12-25 · $0 qua API (agent đọc code trong phiên) · Hướng dẫn và danh sách đóng băng trước khi gán: [prereg_sha256.txt](prereg_sha256.txt) (kiểm lại sau khi gán: OK)

## Gán mù thế nào

- Người gán: 3 agent Claude mới (mỗi repo một agent), **không có ngữ cảnh** của các thí nghiệm trước: không biết TN14–TN17, prompt phân loại hay kết quả công cụ nào.
- Mỗi agent chỉ được đọc [HUONG-DAN-NHAN.md](HUONG-DAN-NHAN.md), `danh_sach_<repo>.csv` (tên hai class, đường dẫn file) và code của repo được giao; chỉ đọc và grep, không chạy code.
- Chưa có output công cụ nào trên 3 repo này lúc gán.

## Kết quả

| Repo | D | I | K | M | I2 | G | L | N | W | Tổng |
|---|---|---|---|---|---|---|---|---|---|---|
| eladmin | 0 | 1 | 1 | 8 | 0 | 0 | 3 | 1 | 2 | 16 |
| PowerJob | 1 | 1 | 4 | 1 | 0 | 4 | 4 | 1 | 1 | 17 |
| novel | 0 | 0 | 0 | 9 | 2 | 1 | 7 | 1 | 1 | 21 |
| **Tổng** | 1 | 2 | 5 | 18 | 2 | 5 | 14 | 3 | 4 | **54** |

Quy ước runtime: **26 đúng khi chạy** (D, I, K, M), 2 tùy cấu hình (I2), **26 không đúng ở mức class** (G, L, N, W; 4 sai hẳn). Mọi nhãn có bằng chứng `file:dòng`; 4 quan hệ có ghi điều kiện.

## Chỗ khó, cần người kiểm lại trước

- novel `PageRespDto→BookInfoRespDto`, `RestResp→BookInfoRespDto`: gán I2 vì kiểu generic `T` giữ B khi chạy; hướng dẫn định nghĩa I/I2 theo interface, nên L cũng hợp lý.
- novel `BookService→UserService`, `UserService→UserInfoCacheManager`: L (chỉ chung bảng `user_info`), có thể là W.
- eladmin `TokenProvider→SysLogService`: W, có thể là L (liên hệ rất xa qua `SecurityUtils`).
- eladmin `LogAspect→SysLogService`: K (`publishEvent` → `@EventListener` → `saveRecord`), có thể là G.
- PowerJob `TaskTracker→ProcessorTracker`: L (bản cài đặt gửi RPC), có thể là M.
- PowerJob `PowerJobProcessorLoader→*ProcessorFactory`: K (duyệt `List<ProcessorFactory>`), có thể là I2.
- PowerJob `ProcessorTracker→ProcessorLoader`: D (gọi qua getter), có thể là G.
- PowerJob `WorkerRuntime→RemoteEngine`: L, có thể là W.

## Giới hạn

- Nhãn nháp do Claude, cùng họ với agent của công cụ: gán mù loại trừ việc thấy output, nhưng không loại trừ việc cùng cách nhìn. Cần thành viên nhóm kiểm (cột `nguoi_kiem_2`).
- Mỗi repo một người gán, chưa đo độ đồng thuận giữa hai người gán.
