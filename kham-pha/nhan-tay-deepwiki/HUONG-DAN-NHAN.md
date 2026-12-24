# Hướng dẫn gán nhãn tay mũi tên DeepWiki

Ngày: 2026-12-24. Viết và đóng băng trước khi đọc code của mũi tên nào.

## Dữ liệu

101 mũi tên nhóm U của [so-do-deepwiki](../so-do-deepwiki/README.md): mũi tên class → class trong sơ đồ DeepWiki của apollo, spring-boot-admin, mall mà Spoon không có (cả hai chiều), tên class đích không có trong code của class nguồn, và không qua kế thừa. Code: bản ở `artifacts/deepwiki_repos/` (ngày 2026-12-24).

## Câu hỏi cho mỗi mũi tên A → B

Khi hệ thống chạy với cấu hình mặc định, A có gọi hoặc dùng B không, và theo đường nào?

## Nhãn (chọn một)

| Nhãn | Nghĩa | Ví dụ dạng |
|---|---|---|
| D | Code của A có nhắc B, chỉ là bước tìm tên bỏ sót (ví dụ tên đầy đủ, chuỗi) | `new com.x.B()` |
| I | A giữ hoặc gọi kiểu T (interface, lớp cha); B là bản cài đặt của T được dùng khi chạy (duy nhất, hoặc được chọn bằng DI/cấu hình mặc định) | A có field `OrderService`, `OrderServiceImpl` là bản duy nhất |
| I2 | Như I, nhưng T có nhiều bản cài đặt và B chỉ là một trong số đó, hoặc chỉ được chọn khi bật cấu hình | `Notifier` có nhiều bản |
| K | A nhận B qua danh sách, đăng ký, listener hoặc sự kiện, và có code nối A với B | `List<Notifier>`, `scanner.addListener(b)` |
| M | A là interface hoặc abstract; bản cài đặt của A mới dùng B | `UmsMemberService` → impl dùng `JwtTokenUtil` |
| G | A dùng B qua một class trung gian X (A → X → B), A không giữ B | |
| L | Quan hệ ở mức khác, không có lời gọi trong code: dữ liệu qua id, HTTP giữa hai tiến trình, luồng nghiệp vụ | `PmsProduct` có `brandId` |
| N | Ngược chiều: B dùng A, A không dùng B | |
| W | Sai: không tìm được quan hệ nào giữa A và B. Ghi chú nếu là nhầm sang class tên gần giống | |
| ? | Đọc code xong vẫn không xác định được | |

Khi một mũi tên khớp nhiều nhãn, chọn nhãn đứng trước trong bảng.

## Quy ước dùng khi chấm (báo cả hai)

- Quy ước chặt (phụ thuộc code trực tiếp): đúng = D.
- Quy ước runtime: đúng = D, I, K, M. Báo riêng I2.
- G, L, N, W không tính là mũi tên đúng ở mức class theo cả hai quy ước.

## Cách làm

- Người gán: Claude (bản nháp). Cùng họ model với agent trong công cụ, nên nhãn chỉ là nháp có bằng chứng. Cần một thành viên nhóm kiểm lại; chỉ nhãn đã được kiểm mới dùng làm kết luận.
- Không mở output của công cụ (`so-do-deepwiki/runs/`) trong lúc gán. Ghi chú: trước khi gán, người gán đã thấy kết quả gộp và danh sách 29 mũi tên U được công cụ giữ trực tiếp, cùng 12 mũi tên đã kiểm tay trong README của so-do-deepwiki.
- Mỗi nhãn ghi bằng chứng `file:dòng` và một câu lý do.
- Kết quả: `nhan.csv`.
