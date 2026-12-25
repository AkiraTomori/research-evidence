# Bước A: TN17 trên 3 repo mới (tập test mức class)

Chạy ngày 2026-12-25 · $7.06 theo giá API (cũ $3.18, mới $3.88) · 2 cấu hình × 3 repo × 5 lượt · Luật chốt trước: [PREREG.md](PREREG.md), [prereg_sha256.txt](prereg_sha256.txt) (kiểm lại sau khi chạy: OK)

## Kết luận

✅ **Đạt theo luật chốt trước.** Trên dữ liệu chưa dùng (eladmin, PowerJob, novel; nhãn gán mù trước khi chạy), cách "agent phân loại loại kết nối, luật quyết định" giữ được kết quả của TN17 và hơn cách cũ.

| | Script tìm tên | Cũ: agent tự phán | Mới: agent phân loại, luật quyết định |
|---|---|---|---|
| Giữ đúng (D, I, K, M) | 0% | 95/130 (73%) | **126/130 (97%)** |
| Giữ sai (G, L, N, W) | 0 | 3/130 | **0/130** |
| Quan hệ D, I, K, M, I2 đổi kết luận giữa 5 lượt | — | 14/28 | **1/28** |
| Bỏ nhầm quan hệ Spoon có | — | 0/705 | 0/705 |

| Luật | Kết quả |
|---|---|
| Giữ sai ≤ 3% | 0% ✅ |
| Giữ đúng ≥ 80% | 97% ✅ |
| Đổi kết luận ≤ 20% | 1/28 ✅ |
| Bỏ nhầm Spoon ≤ 2% | 0/705 ✅ |
| Hơn cũ (≥ 10 điểm giữ đúng hoặc ≥ 5 quan hệ bớt đổi) | +24 điểm, bớt 13 quan hệ ✅ |

## Theo nhãn ([cham.py](cham.py))

| Nhãn | Cũ: giữ / đổi kết luận | Mới: giữ / đổi kết luận |
|---|---|---|
| M (18 quan hệ) | 77/90, 8/18 | 90/90, 0/18 |
| K (5) | 6/25, 4/5 | 21/25, 1/5 |
| I (2) | 7/10, 2/2 | 10/10, 0/2 |
| D (1) | 5/5, 0/1 | 5/5, 0/1 |
| I2 (2) | 0/10 | 0/10 |
| G (5) | 3/25 giữ sai | 0/25 |
| L, N, W (21) | 0 | 0 |

## Chỗ cách mới khác nhãn

Đều rơi vào các quan hệ mà người gán đã tự đánh dấu là khó ([../nhan/README.md](../nhan/README.md)):
- eladmin `LogAspect→SysLogService` (nhãn K, người gán ghi "có thể là G"): agent gọi là `via_intermediate` (qua `publishEvent` → listener), nên bị bỏ ở 4/5 lượt.
- novel `PageRespDto→BookInfoRespDto`, `RestResp→BookInfoRespDto` (nhãn I2, người gán ghi "L cũng hợp lý"): agent gọi là `none` (chỉ là tham số generic).

## Giới hạn

- Nhãn nháp do Claude (gán mù, không thấy output; nhưng cùng họ model với agent). Cần thành viên nhóm kiểm, ưu tiên 8 quan hệ khó.
- 54 quan hệ, 3 repo, một model; chỉ mức class.
- Nhóm M chiếm 18/28 quan hệ đúng, nên phần lớn mức tăng đến từ loại "bản cài đặt của interface dùng B".
