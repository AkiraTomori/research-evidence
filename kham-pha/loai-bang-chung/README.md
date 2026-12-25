# Agent phân loại bằng chứng, luật quyết định giữ/bỏ

Làm ngày 2026-12-25 · $5.56 (15 lượt sonnet) · Luật chốt trước: [LUAT.md](LUAT.md), [prereg_sha256.txt](prereg_sha256.txt) (kiểm lại: OK)

## Vì sao làm

Phân tích lại lượt cũ ở [so-do-deepwiki](../so-do-deepwiki/README.md) ($0): ở các mũi tên K, M, I2, agent **đã trích đúng dòng bằng chứng** (trùng dòng trong nhãn, lệch tối đa ±3) ở 91/120 lượt, nhưng vẫn bỏ 40 lượt trong số đó. Ví dụ `UmsAdminService → JwtTokenUtil`: cả 5 lượt trích `UmsAdminServiceImpl.java:48`, 2 lượt giữ, 3 lượt bỏ ("interface không dùng, chỉ bản cài đặt dùng"). Lỗi nằm ở chỗ quan hệ chưa có ngữ nghĩa rõ, không nằm ở khâu tìm bằng chứng.

## Làm gì

Giữ nguyên pipeline của [run_eval.py](../so-do-deepwiki/run_eval.py) (quét trước, quét kế thừa, agent + chạy lại, sonnet, 3 repo × 5 lượt). Chỉ đổi bước agent: agent trả về **loại kết nối** (`direct`, `via_abstraction`, `via_registration`, `via_implementation`, `via_intermediate`, `reverse`, `other_level`, `none`) và điều kiện; giữ/bỏ do luật cố định ([run_typed.py](run_typed.py)): giữ 4 loại đầu, có điều kiện thì ghi `conditional`.

## Kết quả ([cham_typed.py](cham_typed.py), 101 mũi tên có nhãn nháp)

✅ **Đạt cả 3 ngưỡng chốt trước.**

| | Cũ: agent tự phán | Mới: agent phân loại, luật quyết định |
|---|---|---|
| Giữ đúng (D, I, K, M) | 103/150 (69%) | **145/150 (97%)** |
| Giữ sai (G, L, N, W) | 0/310 | **0/310** |
| Độ đúng | 89.8% | **98.9%** |
| K + M + I2 đổi kết luận giữa 5 lượt | 19/24 | **0/24** |
| Chi phí 15 lượt | — | $5.56 |

- Loại agent trả về khớp nhãn gần như hoàn toàn: I → `via_abstraction` 65/65, K → `via_registration` 35/35, M → `via_implementation` 40/40, G → `via_intermediate` 39/40, N → `reverse` 89/95, W → `none` 54/55.
- I2: cả 45/45 lượt được ghi có điều kiện. Nhưng 13/140 lượt I, K, M cũng bị ghi có điều kiện dù chạy mặc định.
- Còn dao động: 2 mũi tên D (agent gọi là `via_intermediate` ở một số lượt).

## Giới hạn (quan trọng)

- **Có thể vòng tròn:** danh sách loại bám theo [hướng dẫn nhãn](../nhan-tay-deepwiki/HUONG-DAN-NHAN.md), và nhãn do Claude (cùng họ với agent) gán. Agent khớp nhãn có thể một phần vì cùng cách nhìn. Cần người kiểm nhãn để loại trừ.
- Dữ liệu dev (101 mũi tên đã dùng để tìm ra vấn đề). Cần chạy trên repo mới.
- Kết quả cho thấy ổn định và khớp quy ước runtime; không chứng minh quy ước đó là "đúng" với người đọc sơ đồ.
