# Kiểm chỉ qua import (kiểu Arrowproof, archproof) trên dữ liệu đã có nhãn

Chạy ngày 2026-12-24 · $0 (không dùng LLM, dưới 1 giây) · Script: [run_import.py](run_import.py), đóng băng [prereg_sha256.txt](prereg_sha256.txt)

**Kết luận:** kiểm qua import bỏ sót gần hết quan hệ trong cùng package ở mức class, và không thấy quan hệ nào giữa các microservice. Muốn dùng được thì phải có thêm một bước quét deterministic khác (thêm cùng package, như build_gt). Bước thêm đó ngang hoặc hơn agent chạy một mình trên sơ đồ class.

## Cách làm

- **8 sơ đồ class lớn** (4 dev [di-sau-f1-f2](../di-sau-f1-f2/README.md), 4 test [tap-test](../tap-test/README.md)), 2013 quan hệ, nhãn Spoon. Luật của [v1_import.py](../../luu-tru/architecture-recovery/pilot/kiem-so-do/v1_import.py), áp ở mức file: A→B "có" nếu file của A import FQN của B hoặc `package của B.*`.
- **5 app microservice** ([bang-chung-ngoai-repo](../bang-chung-ngoai-repo/README.md)): chạy `v1_import.py` nguyên trạng.

## Kết quả: sơ đồ class

| | Tập dev (1013 quan hệ) | Tập test (1000 quan hệ) |
|---|---|---|
| Chỉ import | 77.7% | 79.8% |
| Quan hệ có thật bị sót, trong đó cùng package | 222, cùng package 213 | 200, cùng package 168 |
| Import + cùng package (tên B có trong file A) | 97.5% | 96.5% |
| build_gt | 94.3% | 94.8% |
| V0 chạy một mình, trung bình 5 lần | 94.4% | 83.6% |
| V0 chạy một mình, lần tệ nhất mỗi sơ đồ | 81.8% | 63.8% |
| Quét trước + V0 + chạy lại (P2) | 97.6% | 97.2% |

- ✅ **Chỉ import sót đúng phần cùng package** (96% và 84% số quan hệ bị sót), vì class cùng package không cần import. maven_union là ví dụ rõ nhất: 152/154 quan hệ cùng package bị sót, chỉ đúng 109/263. Cách kiểm này nhận sai rất ít: 6 quan hệ không có trong 2013.
- ✅ Thêm bước cùng package thì cách kiểm deterministic **ngang P2** và hơn hẳn V0 chạy một mình trên tập test. Ở mức class, quét deterministic là phần chính, agent là phần bổ sung. Điều này khớp với thiết kế "quét trước + agent".
- 📝 Nhãn Spoon cũng là phân tích tĩnh theo tên class, nên tự nhiên gần với cách kiểm tĩnh. Quan hệ giả trong sơ đồ cài lỗi là cặp class ngẫu nhiên, dễ bác. Trên sơ đồ người vẽ, lợi thế của cách kiểm tĩnh có thể nhỏ hơn. Ghi chú này không đổi kết luận về chỗ sót cùng package.

## Kết quả: 5 app microservice

| Nhóm cạnh | Chỉ import | V0 (không có repo config, 25 lần chạy) |
|---|---|---|
| Cạnh có thật trong code app (124) | **0 có**; 97 not_in_code, 27 no_code (DB, kho không có gói thư viện trong bảng) | 543/620 lần nói có (87.6%; 65 trong đó là conditional), 25 no_code ([di-sau-f3-f5](../di-sau-f3-f5/README.md)) |
| Cạnh chỉ có bằng chứng trong repo config (13) | 0 có | 60/65 lần nói có, đa số không trích được bằng chứng trực tiếp (F3) |
| Cạnh giả (15) | 0 nhận sai | 4/75 nhận sai |

- ✅ **Kiểm qua import không thấy quan hệ nào giữa các service.** Mình đã kiểm script tìm đủ file Java của từng service (1–14 file mỗi service), nên đây là kết quả thật: service gọi nhau qua HTTP, Eureka, Feign và config, không import class của nhau. Đây cũng là giới hạn mà README của Arrowproof tự nêu, giờ có thêm số đo trên 5 app.
- 📝 0 cạnh giả bị nhận ở đây không phải điểm mạnh, vì cách kiểm này nói "không" với mọi cạnh.

## Thay cho số cũ

Số cũ "14/28" (sơ đồ chủ repo apollo, mall, mức service) vẫn đúng. Bảng trên mở rộng nó ra 2013 quan hệ mức class và 152 quan hệ mức service.
