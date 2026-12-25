# Mức component: kiểm quan hệ module theo cách TN18 (4 repo mới)

Chạy ngày 2026-12-25 · $5.07 theo giá API (agent một mình $3.78, cách mới $1.29) · 2 cấu hình × 4 repo × 5 lượt · Luật chốt trước: [PREREG.md](PREREG.md), [prereg_sha256.txt](prereg_sha256.txt) (kiểm lại sau khi chạy: OK) · Quy ước chốt trước khi xem dữ liệu: [QUY-UOC.md](QUY-UOC.md)

## Kết luận

✅ **Đạt theo luật chốt trước.**

| | Chỉ theo code | Gom bằng máy | Agent một mình (V0) | **Mới: máy + agent phân loại + luật** |
|---|---|---|---|---|
| Giữ đúng (79 quan hệ đúng) | 62.0% | 77.2% | 91.9% | **96.7%** |
| Giữ sai (73 quan hệ sai) | 0% | 0% | 82.2% | **1.4%** |
| Độ đúng | 80.3% | 88.2% | 56.3% | **97.6%** |
| Đổi kết luận giữa 5 lượt | 0 | 0 | 9/152 | **2/152** |
| Chi phí 20 lượt | $0 | $0 | $3.78 | $1.29 |

| Luật | Kết quả |
|---|---|
| Giữ sai ≤ 5% | 1.4% ✅ |
| Giữ đúng ≥ 85% | 96.7% ✅ |
| Đổi kết luận ≤ 10% | 2/152 ✅ |
| Độ đúng hơn agent một mình và chỉ theo code ≥ 5 điểm | +41.3 và +17.3 điểm ✅ |

## Đọc kết quả cho đúng (quan trọng)

- 📝 **Phần lớn khoảng cách với "agent một mình" là do quy ước.** 296/300 lượt giữ sai của agent một mình là quan hệ chứa (module cha → module con): agent coi `<modules>` trong pom cha là "phụ thuộc". Theo quy ước đã chốt (sơ đồ phụ thuộc cho lập trình viên), quan hệ chứa không phải phụ thuộc. Con số 56.3% phản ánh lệch quy ước, không phải agent kém đọc code.
- **Phép so công bằng nhất là 28 quan hệ máy không thấy (nhãn gán mù):**

| 28 quan hệ gán mù | Agent một mình | Mới |
|---|---|---|
| Giữ đúng | 58/90 (64.4%) | **77/90 (85.6%)** |
| Giữ sai | 4/50 (8.0%) | 5/50 (10.0%) |
| Độ đúng | 74.3% | **87.1%** |
| Đổi kết luận | 8/28 | **2/28** |

  Ở phần này cách mới đúng hơn 12.8 điểm và ổn định hơn, nhưng giữ sai **nhỉnh hơn một chút** (5 so với 4 lượt), và 10% vượt ngưỡng 5% nếu chỉ tính riêng phần này (luật tính trên toàn bộ).
- ✅ **So với "gom bằng máy" (không agent):** agent thêm 9.4 điểm độ đúng nhờ tìm ra quan hệ gọi lúc chạy (gateway route `lb://`, Feign, heartbeat HTTP tới dashboard) mà máy không thấy.
- Phần máy (code, pom, qua module con; pom cha không có code) đúng theo định nghĩa của quy ước, nên cách mới đúng ở phần này theo cách dựng.

## Giới hạn

- Nhãn gán mù (28 quan hệ) do Claude, cùng họ model với agent; cần người kiểm.
- 4 repo, 152 quan hệ, một model; quy ước "phụ thuộc" là lựa chọn theo mục đích, DeepWiki có thể vẽ theo nghĩa khác (cấu trúc module).
