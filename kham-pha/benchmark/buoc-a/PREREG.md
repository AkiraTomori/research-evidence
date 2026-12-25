# Bước A: kiểm TN17 trên 3 repo mới (tập test mức class)

Ngày: 2026-12-25. Viết và đóng băng (SHA-256) trước khi chạy agent nào trên eladmin, PowerJob, novel.

## Câu hỏi

Kết quả TN17 (agent phân loại loại kết nối, luật cố định quyết định giữ/bỏ) có giữ trên dữ liệu chưa dùng không, và có hơn cách cũ (agent tự phán) không?

## Dữ liệu

- 217 quan hệ class → class trong sơ đồ DeepWiki của 3 repo ([../THIET-KE.md](../THIET-KE.md) mục 3.2), [../inputs.json](../inputs.json).
- Nhãn: 54 quan hệ script không thấy, gán mù trước khi chạy ([../nhan/](../nhan/README.md)); 141 quan hệ Spoon có (dùng để đo bỏ nhầm).
- Quy ước runtime: đúng = D, I, K, M; không đúng = G, L, N, W; I2 tính vào phần đo dao động, không vào giữ đúng/giữ sai.

## Cấu hình

| | Script | Ghi chú |
|---|---|---|
| Script tìm tên | (không chạy) | Theo định nghĩa nhóm U: giữ 0 quan hệ |
| Cũ: agent tự phán | [run_cu.py](run_cu.py) | Bản sao [run_eval.py](../../so-do-deepwiki/run_eval.py) của TN14, chỉ đổi đường dẫn vào/ra; prompt `mvp-nho/prompt_verify.txt` |
| Mới: TN17 | [run_moi.py](run_moi.py) | Bản sao [run_typed.py](../../loai-bang-chung/run_typed.py), chỉ đổi đường dẫn; prompt `loai-bang-chung/prompt_typed.txt` (SHA trùng TN17) |

Mỗi cấu hình 3 repo × 5 lượt, sonnet, chạy song song 3 tiến trình. Chấm: [cham.py](cham.py), tính theo lượt.

## Luật (cho cấu hình mới)

1. Giữ sai (G, L, N, W) ≤ 3% số lượt.
2. Giữ đúng (D, I, K, M) ≥ 80% số lượt.
3. Số quan hệ D, I, K, M, I2 đổi kết luận giữa 5 lượt ≤ 20%.
4. Bỏ nhầm quan hệ Spoon có ≤ 2% số lượt.
5. Hơn cách cũ: giữ đúng cao hơn ≥ 10 điểm phần trăm, hoặc ít hơn ≥ 5 quan hệ đổi kết luận.

Cách đọc, chốt trước:
- **Đạt:** 1–5 đều đúng. TN17 giữ trên dữ liệu mới và hơn cách cũ.
- **Trung lập:** 1–4 đúng, 5 sai. TN17 tốt nhưng dữ liệu này không phân biệt được với cách cũ; không được ghi là "hơn".
- **Không đạt:** một trong 1–4 sai. Dừng, xem agent sai ở khâu tìm hay khâu phân loại trước khi sang mức service.

Không sửa prompt, luật hay nhãn sau khi thấy kết quả.

## Giới hạn biết trước

Nhãn nháp do Claude (gán mù, nhưng cùng họ model với agent); 54 quan hệ, 3 repo; một model.
