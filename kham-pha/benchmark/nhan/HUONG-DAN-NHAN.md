# Hướng dẫn gán nhãn quan hệ (benchmark, 3 repo mới)

Ngày: 2026-12-25. Viết và đóng băng (SHA-256) trước khi gán. Giữ nguyên bộ nhãn của [nhan-tay-deepwiki](../../nhan-tay-deepwiki/HUONG-DAN-NHAN.md) để so được, thêm cột điều kiện.

## Dữ liệu

54 quan hệ class → class trong sơ đồ DeepWiki của eladmin (16), PowerJob (17), novel (21) mà bước quét tĩnh không thấy: Spoon không có quan hệ ở cả hai chiều, tên class B không có trong code của A, và không qua kế thừa. Danh sách: `danh_sach_<repo>.csv` (tên hai class và đường dẫn file). Code: `artifacts/bench_candidates/` đúng commit ghi trong THIET-KE.md.

## Câu hỏi cho mỗi quan hệ A → B

Khi hệ thống chạy, A có gọi hoặc dùng B không, và theo đường nào?

## Nhãn (chọn một; khớp nhiều nhãn thì chọn nhãn đứng trước)

| Nhãn | Nghĩa | Ví dụ dạng |
|---|---|---|
| D | Code của A có nhắc B, chỉ là bước tìm tên bỏ sót (tên đầy đủ, chuỗi, inner class) | `new com.x.B()` |
| I | A giữ hoặc gọi kiểu T (interface, lớp cha); B là bản cài đặt của T được dùng khi chạy (duy nhất, hoặc được chọn bằng DI/cấu hình mặc định) | A có field `OrderService`, `OrderServiceImpl` là bản duy nhất |
| I2 | Như I, nhưng T có nhiều bản cài đặt và B chỉ là một trong số đó, hoặc chỉ được chọn khi bật cấu hình | `Notifier` có nhiều bản |
| K | A nhận B qua danh sách, đăng ký, listener hoặc sự kiện, và có code nối A với B | `List<Handler>`, `bus.register(b)`, `publishEvent` → `@EventListener` |
| M | A là interface hoặc abstract; bản cài đặt của A mới dùng B | `UserService` → `UserServiceImpl` dùng `UserMapper` |
| G | A dùng B qua một class trung gian X (A → X → B), A không giữ B | |
| L | Quan hệ ở mức khác, không có lời gọi trong code: dữ liệu qua id, HTTP/RPC giữa hai tiến trình, luồng nghiệp vụ, cùng bảng dữ liệu | entity có `userId` |
| N | Ngược chiều: B dùng A, A không dùng B | |
| W | Sai: không tìm được quan hệ nào giữa A và B. Ghi chú nếu là nhầm sang class tên gần giống | |
| ? | Đọc code xong vẫn không xác định được | |

## Cột điều kiện

`dieu_kien`: để trống nếu quan hệ có ở cấu hình mặc định. Nếu chỉ có khi bật profile, property, bean tùy chọn, hoặc B chỉ là một trong nhiều bản cài đặt, ghi ngắn điều kiện đó.

## Cách làm

- Người gán: một agent Claude mới, không có ngữ cảnh của các thí nghiệm trước. Chỉ được đọc file này, `danh_sach_<repo>.csv` và code của repo tương ứng. Không mở thư mục nào khác trong `kham-pha/`, `docs/`, `artifacts/` (ngoài repo được giao). Chưa có output công cụ nào trên 3 repo này.
- Mỗi nhãn ghi bằng chứng `file:dòng` (đủ các bước của đường nối) và một câu lý do.
- Kết quả: `nhan_<repo>.csv` với cột `canh,nhan,dieu_kien,bang_chung,ly_do,nguoi_kiem_2,nhan_kiem_2,ghi_chu_kiem_2` (ba cột cuối để trống).
- Nhãn là bản nháp; cần một thành viên nhóm kiểm lại trước khi dùng làm kết luận.
