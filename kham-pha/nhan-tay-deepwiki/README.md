# Gán nhãn tay 101 mũi tên DeepWiki "không căn cứ", rồi chấm công cụ

Làm ngày 2026-12-24 · $0 (đọc code, không gọi agent; output công cụ dùng lại từ [so-do-deepwiki](../so-do-deepwiki/README.md)) · Hướng dẫn nhãn đóng băng trước khi gán: [HUONG-DAN-NHAN.md](HUONG-DAN-NHAN.md), [prereg_sha256.txt](prereg_sha256.txt) (kiểm lại: OK)

## Kết luận

📝 **Nhãn là bản nháp do Claude gán**, cùng họ model với agent trong công cụ. Cần một thành viên nhóm kiểm lại (cột `nguoi_kiem_2`, `nhan_kiem_2` trong [nhan.csv](nhan.csv)) trước khi dùng làm kết luận.

Trên bản nháp này:

- ✅ **Trong 101 mũi tên DeepWiki mà Spoon và script tìm tên không thấy, 30 mũi tên đúng khi chạy** (qua interface, DI, đăng ký listener, bản cài đặt), thêm 9 mũi tên đúng tùy cấu hình. 62 mũi tên không đúng ở mức class.
- ✅ **Công cụ không giữ sai mũi tên nào trong 62 mũi tên không đúng** (0/310 lượt), và giữ đúng 69% lượt của 30 mũi tên đúng khi chạy. Độ đúng 89.8%, so với script tìm tên 67.4% và script nâng cao dò đường qua interface trong Spoon 83.7%.
- 📝 **Công cụ không ổn định ở đúng vùng script không thấy:** mũi tên qua đăng ký listener (K) đổi kết luận giữa các lượt ở 6/7 mũi tên, qua bản cài đặt của interface (M) ở 6/8.
- 📝 Script nâng cao nhầm 12 mũi tên ở phía giữ, phần lớn vì các entity cùng kế thừa `BaseEntity` bị coi là có quan hệ. Sửa luật này thì script có thể bắt kịp công cụ; nhưng sửa trên chính dữ liệu này là chỉnh cho vừa, nên chưa làm.

## Nhãn ([nhan.csv](nhan.csv))

| Nhãn | Nghĩa | Số mũi tên |
|---|---|---|
| D | Code A có nhắc B, bước tìm tên bỏ sót (inner class, interface cha) | 2 |
| I | Qua interface/lớp cha, bản cài đặt duy nhất | 13 |
| K | Qua danh sách, đăng ký listener | 7 |
| M | A là interface; bản cài đặt của A dùng B | 8 |
| I2 | Một trong nhiều bản cài đặt, hoặc chỉ khi bật cấu hình | 9 |
| G | Qua class trung gian | 8 |
| L | Mức khác: dữ liệu qua id, HTTP giữa tiến trình, cấu hình, luồng sự kiện | 24 |
| N | Ngược chiều | 19 |
| W | Sai: không có quan hệ | 11 |

Trong 11 mũi tên W, 5 là nhầm sang class tên gần giống hoặc class anh em: `StatusUpdater`, `InfoUpdater` dùng `InstanceRepository` chứ không dùng `InstanceRegistry` (ba mũi tên); `ConsumerPermissionValidator` dùng `ConsumerRolePermissionService`; `ConfigController` không dùng `WatchKeysUtil` (`ConfigFileController` mới dùng).

## Sơ đồ DeepWiki sai bao nhiêu (243 mũi tên class → class, bản nháp)

| | Số mũi tên | Tỉ lệ |
|---|---|---|
| Đúng theo phụ thuộc code (S của Spoon và N có tham chiếu) | 114 | 47% |
| Đúng qua kế thừa (bước quét kế thừa tìm được) | 1 | 0.4% |
| Đúng khi chạy (D, I, K, M) | 30 | 12% |
| Đúng tùy cấu hình (I2) | 9 | 4% |
| Ngược chiều (R của Spoon 27 + N 19) | 46 | 19% |
| Mức khác (L) | 24 | 10% |
| Qua class trung gian (G) | 8 | 3% |
| Sai, không có quan hệ (W) | 11 | 4.5% |

## Chấm công cụ ([cham.py](cham.py))

Quy ước runtime: đúng = D, I, K, M; không đúng = G, L, N, W; I2 báo riêng. Công cụ tính theo lượt (5 lượt), "giữ" gồm cả nhóm trực tiếp và gián tiếp.

| Cách làm | Giữ đúng (30 mũi tên đúng) | Bỏ đúng (62 mũi tên không đúng) | Độ đúng |
|---|---|---|---|
| Script tìm tên (quét trước + kế thừa) | 0% | 100% | 67.4% |
| Script nâng cao (đường qua interface trong Spoon) | 90% | 81% | 83.7% |
| Công cụ, giữ trực tiếp hoặc gián tiếp | 69% | 100% | 89.8% |
| Công cụ, chỉ nhóm trực tiếp | 47% | 100% | 82.6% |

| Nhãn | Công cụ giữ (lượt) | Số mũi tên đổi kết luận giữa 5 lượt |
|---|---|---|
| I | 61/65 | 1/13 |
| K | 24/35 | 6/7 |
| M | 12/40 | 6/8 |
| D | 6/10 | 1/2 |
| I2 | 17/45 | 7/9 |
| G, L, N, W | 0/310 | 0/62 |

## Ý nghĩa cho đề tài

- Có số liệu cho vùng script không làm được: script tìm tên bỏ hết 30 mũi tên đúng khi chạy; công cụ giữ được 69% và không giữ sai mũi tên nào.
- Câu quy ước "mũi tên tới bản `Impl` có tính không" giờ có dữ liệu để chọn: theo quy ước runtime, 13 mũi tên I được công cụ giữ ổn định (61/65 lượt), nên tính là đúng thì công cụ xử lý tốt; chỗ yếu là K và M.
- Sơ đồ DeepWiki ở mức class: 4.5% sai hẳn, 19% ngược chiều, 10% ở mức khác (bản nháp).

## Giới hạn

- Nhãn do Claude gán, chưa có người kiểm thứ hai. Người gán đã thấy kết quả gộp của công cụ và danh sách 29 mũi tên công cụ giữ trực tiếp trước khi gán.
- Dữ liệu là dev: công cụ đã chạy trên đúng 101 mũi tên này. Muốn khẳng định cần repo mới.
- 3 repo, Java/Spring; chỉ phần mũi tên class → class của DeepWiki.
- Phân biệt L với W, và G với K, có chỗ phải phán đoán; ghi lý do từng mũi tên để người kiểm thứ hai đối chiếu.
