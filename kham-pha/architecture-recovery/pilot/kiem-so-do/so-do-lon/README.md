# Sơ đồ lớn: kiểm ở nhiều chỗ, chạy lại, và thử 2 cách sửa

[← Bốn chỗ hở](../bon-cho-ho/README.md) · Chạy ngày 2026-12-24 · Chi phí $12.4 theo giá API

## Vì sao làm

Thí nghiệm trước ([bon-cho-ho](../bon-cho-ho/README.md), TN3) thấy V0 (Claude Code sonnet tự kiểm sơ đồ) sót 9 quan hệ hiển nhiên trên sơ đồ 263 quan hệ, nhưng mới chạy **1 lần, 1 sơ đồ**. Lượt này kiểm lại ở nhiều chỗ.

## Cách làm

- **Phần 1** ([make_p1.py](make_p1.py)): sơ đồ maven 263 quan hệ cắt thành sơ đồ con 50/100/150/200 (lồng nhau, seed cố định), mỗi cỡ chạy V0 1 lần; sơ đồ đầy đủ chạy thêm 2 lần.
- **Phần 2** ([make_p2.py](make_p2.py)): 3 repo mới (apollo portal, toàn bộ mall, JabRef `logic.importer`). Nhãn do nhóm tự chạy **Spoon** bằng extractor của nhóm Dokovic (Spoon 10.2.0 từ Maven Central, sha1 khớp; chạy lại trên maven cho 733/736 class giống hệt output công bố của họ). Mỗi sơ đồ 250 quan hệ cài lỗi có kiểm soát: 150 có thật, 60 cặp không liên quan, 40 đảo chiều. JabRef phải bỏ `module-info.java` và 1 `package-info.java` (không chứa class) để Spoon chạy được.
- **Phần 3** ([make_p3.py](make_p3.py)) trên 4 sơ đồ lớn:
  - **A, quét trước:** quan hệ `build_gt.py` xác nhận được giữ nguyên; chỉ phần còn lại (103–125 quan hệ) đưa cho V0.
  - **B, chia nhỏ:** cắt sơ đồ thành phần ≤ 50 quan hệ theo class nguồn, mỗi phần một lượt V0 chạy song song.
- Prompt V0 giữ nguyên như mọi thí nghiệm trước. Đóng băng trước mỗi phần: `prereg_p1/p2/p3_sha256.txt`. Chấm: [score_lon.py](score_lon.py).

## Kết quả

**Phần 1: cỡ sơ đồ và chạy lại (maven)**

| Sơ đồ | V0 đúng | Sót quan hệ có thật | "Chưa mở" | build_gt |
|---|---|---|---|---|
| 50 | 92.0% | 0/27 | 2 | 94.0% |
| 100 | 95.0% | 0/59 | 0 | 92.0% |
| 150 | 94.7% | 0/87 | 2 | 92.7% |
| 200 | 95.0% | 0/118 | 0 | 93.5% |
| 263, lần 1 (TN3) | 91.6% | **9/154** | **24** | 92.8% |
| 263, lần 2 | 95.4% | 0/154 | 1 | 92.8% |
| 263, lần 3 | 94.3% | 0/154 | 0 | 92.8% |

Lần sót 9 quan hệ **không lặp lại** ở 2 lần chạy sau. Sơ đồ lớn không làm V0 hỏng mỗi lần; nó thỉnh thoảng làm V0 đi tắt (1/3 lần ở 263 quan hệ). Phần quan hệ sai bị V0 nhận ở maven chủ yếu là lệch quy ước với Spoon (xem [bon-cho-ho](../bon-cho-ho/README.md), TN4).

**Phần 2: 3 repo mới, sơ đồ cài lỗi 250 quan hệ**

| Repo | V0 | build_gt |
|---|---|---|
| apollo | 98.0% (sót 5 quan hệ có thật, nhận sai 0/100) | 98.8% |
| mall | 99.2% (sót 2, nhận sai 0/100) | 90.0% (sót 25) |
| JabRef | 97.2% (sót 7, nhận sai 0/100) | 95.6% |

- V0 không nhận nhầm quan hệ cài sai nào (300/300, gồm 120 quan hệ đảo chiều).
- Trong 14 quan hệ V0 sót: 11 là quan hệ Spoon tính mà cả V0 lẫn build_gt đều không thấy tham chiếu trực tiếp (gián tiếp qua lớp cha, chỉ nhắc trong javadoc); **3 là sót thật cùng một kiểu**: V0 kết luận "No import" cho class **cùng package** (ví dụ `ConfigsImportService.java:75` `private final RoleInitializationService roleInitializationService;`).
- build_gt và V0 sai ở chỗ khác nhau: mall build_gt sót 25, V0 sót 2; apollo build_gt thấy quan hệ cùng package mà V0 bỏ.

**Phần 3: hai cách sửa trên 4 sơ đồ lớn (1013 quan hệ)**

| | maven 263 | apollo | mall | JabRef | Tổng | Chi phí 4 sơ đồ |
|---|---|---|---|---|---|---|
| build_gt | 92.8% | 98.8% | 90.0% | 95.6% | 94.3% | 0 |
| V0 một agent | 91.6% | 98.0% | 99.2% | 97.2% | 96.4% | $2.94 |
| **A quét trước + agent** | 94.7% | 98.8% | 99.2% | 97.6% | **97.5%** | **$1.66** |
| B chia nhỏ | 94.3% | 99.6% | 99.2% | 97.6% | 97.6% | $4.83 |

- A không kém V0 ở sơ đồ nào và kém nhất bằng build_gt; tốn khoảng **56% chi phí** của V0 (agent chỉ kiểm khoảng 40% số quan hệ).
- **So sánh công bằng:** tổng 96.4% của V0 dùng lần chạy maven xấu (91.6%). Nếu dùng lần maven tốt (r2), V0 đạt 97.4%, gần bằng A (97.5%) và B (97.6%). Vậy A và B **không chính xác hơn rõ rệt** so với một lần V0 tốt; lợi ích chính của A là **rẻ hơn khoảng một nửa và không bị ảnh hưởng bởi lần chạy đi tắt** (A trên maven 94.7%, dù lần V0 tương ứng chỉ 91.6%).
- B chính xác ngang A nhưng đắt gấp khoảng 3 lần A.

## Đọc kết quả thế nào

- "Sơ đồ lớn là chỗ gãy thật" (kết luận của TN3) **chỉ đúng một phần**: không phải lần nào cũng gãy, mà thỉnh thoảng đi tắt. Đây là vấn đề về độ tin cậy, không phải về khả năng.
- Agent đơn có một điểm mù lặp lại được: dựa vào import, bỏ sót class cùng package. Phân tích tĩnh không có điểm mù này, nhưng có điểm mù khác (mall).
- Ghép quét deterministic với agent (A) cho kết quả không kém bên nào, ổn định trước lần đi tắt, và rẻ hơn agent đơn. Mức hơn về độ chính xác nhỏ (khoảng 0–1 điểm phần trăm so với một lần V0 tốt).

## Giới hạn

- V0 ở phần 2 và cách A, B mỗi cấu hình chạy 1 lần.
- Sơ đồ phần 2 là sơ đồ cài lỗi, không phải sơ đồ người hay AI vẽ; phân bố lỗi khác thực tế.
- Nhãn Spoon có quy ước riêng (tính một số quan hệ gián tiếp); phần lớn lỗi còn lại của mọi phương pháp nằm ở chỗ lệch quy ước này.
- Mới kiểm tay 3 trường hợp sót cùng package (2 ở apollo có dòng code; 1 ở JabRef chỉ là `{@link}` trong javadoc, có thể tranh cãi).
