# WP03: Kiểm phần JS của BBB, làm sạch microSecEnD, chốt tập dữ liệu (2026-12-23)

[← Tóm tắt domain](../00-tom-tat.md) · Trạng thái: `Exploring` · Người làm: agent (Claude), theo yêu cầu người dùng (WP03 việc #2, #4, #5). Việc #3 (người thứ hai duyệt ánh xạ) người dùng hoãn, vẫn còn nợ.

## 1. BBB: kiểm phần HTML5 (JS/TS, Meteor)

Script: [js_meteor_bbb.py](../pilot/gt/js_meteor_bbb.py) (luật ghi trong docstring trước khi chạy). Output: [js_html5.json](../pilot/gt/out/bigbluebutton/js_html5.json). **Không phải kiểm mù:** agent đã biết PCM có 2 cạnh HTML5.

- **Gán sở hữu (R-JS1):** gold standard ArDoCo gán HTML5 Client và Server cùng thư mục `bigbluebutton-html5/`, nên phải tách theo quy ước thư mục của Meteor: có `server/` thì là Server (460 file); có `client/` hoặc `ui/` thì là Client (590 file); còn lại không gán (54 file).
- **Kết quả:**

| Cạnh | Bằng chứng deterministic | Trong PCM |
|---|---|---|
| HTML5 Client → HTML5 Server | 124 lời gọi `makeCall`/`Meteor.subscribe` khớp tên với `Meteor.methods`/`Meteor.publish` phía Server (89/90 tên giải được) | ✅ |
| HTML5 Server → Redis PubSub | `imports/startup/server/redis.js:1` import gói npm `redis`, có `createClient` và subscribe/publish | ✅ |
| HTML5 Server → HTML5 Client | 2 import, nhưng **cả hai chỉ lấy hằng số `LAYOUT_TYPE`** từ một file enum nằm trong `ui/` | — |

Cạnh thứ ba là sản phẩm của luật gán theo thư mục (file enum dùng chung lại nằm trong `ui/`), không phải phụ thuộc lúc chạy. Mình không đưa nó vào GT. Đây là quyết định sau khi đọc code, cần người thứ hai duyệt.

Các marker không có luật (WebRTC-SFU, kurento, SIP/verto) đều nằm phía Client; WebRTC-SFU và kurento không có code trong repo nên không kiểm được.

**Chấm lại so với GT 12 cạnh** (10 cạnh v2 + 2 cạnh HTML5):

| Nguồn | Trước (10 cạnh) | Sau (12 cạnh) |
|---|---|---|
| PCM | P 0.50, R 0.60 | P 0.67, R 0.67 (4 FP: 2 không có code, 1 gián tiếp, 1 có thể sai) |
| B2-r1 | P 0.86, R 0.60 | **P 1.00**, R 0.58 |
| B2-r2 | P 0.88, R 0.70 | **P 1.00**, R 0.67 |

Evidence `redis.js:135` của B2-r2 trước đây bị tính "sai chủ thể"; theo R-JS1 file này thuộc Server, nên giờ là đúng chủ thể. Tất cả 10/12 cạnh PCM có code giờ đều kiểm được.

## 2. Làm sạch microSecEnD và chuyển sang quy ước quan hệ của đề tài

Script: [clean_microsecend.py](scripts/clean_microsecend.py). Output: [microsecend_clean/](microsecend_clean/) (mỗi app một JSON có nguồn cạnh, luật áp dụng và changelog; tổng hợp ở [summary.txt](microsecend_clean/summary.txt)).

**Các bước:**
- Chuẩn hóa tên.
- Sửa chính tả bằng so khớp gần đúng với node DFD: 5 lần sửa (`product-servive`, `admin-dashboarrd` ×2, `account-server`), bỏ 2 cạnh có tên không khớp node nào và 1 cạnh tự trỏ.
- Gộp DFD ∪ trace: 385 cặp node (361 có trong cả hai nguồn, 10 chỉ DFD, 14 chỉ trace).
- **Định chiều theo quy ước người dùng đã chốt** (bên gọi → bên bị gọi):
  - L5: theo cấp vai trò lấy từ stereotype: user → gateway/dashboard → service → hạ tầng → nút lá (DB, repo ngoài).
  - L6: khi hai đầu cùng cấp, bên gọi là bên sở hữu file trace của cạnh.

| Kết quả định chiều (385 cặp) | Số |
|---|---|
| Giữ chiều DFD | 202 |
| **Đảo chiều** | **162 (42%)** |
| DFD vẽ cả hai chiều, gộp thành một | 21 |
| Theo luật L5 / L6 / mơ hồ (giữ chiều DFD) | 314 / 50 / 21 |

Những loại bị đảo nhiều nhất là chỗ DFD vẽ luồng dữ liệu ngược với lời gọi. Sau khi đổi, các cạnh đó là:
- service và các thành phần khác → config server: 46, cộng 10 cạnh từ gateway
- gateway → discovery: 12
- service → auth server: 11
- service → DB: 10
- config server → github repo: 8

**Kiểm tay:**
- 12 quyết định L6 lấy ngẫu nhiên: cả 12 đúng chiều.
- Lần chạy đầu có lỗi luật: `github_repository` và `configserver` cùng cấp, nên cạnh `github_repository → configserver` bị giữ nguyên. Agent đã thêm cấp "nút lá" và luật "hòa thì mơ hồ" **sau khi xem kết quả**; ghi trong docstring.
- Phát hiện thêm: một số trace trỏ đúng file của bên gọi nhưng sai dòng. Ví dụ, trace của cạnh `movie_catalog → movie_info` trỏ vào dòng gọi `ratings-data-service`.

**Chấm lại pilot B1/B2** ([rescore_pilot_clean.py](scripts/rescore_pilot_clean.py); cùng output cũ, không chạy LLM mới):

| App | | Edge có hướng P/R, GT gốc | Edge có hướng P/R, GT đã làm sạch |
|---|---|---|---|
| koushikkothagal | B1 / B2 | 0.83/0.83 · 0.83/0.83 | 0.83/0.83 · 0.83/0.83 |
| ewolff-kafka | B1 | 0.64/0.58 | 0.73/0.73 |
| | B2 | 0.40/0.33 | **0.90/0.82** |
| callista | B1 | 0.58/0.58 | **0.86/0.88** |
| | B2 | 0.48/0.28 | **0.88/0.52** |

**Ý nghĩa:**
- Phần lớn "lỗi hướng quan hệ" (BP4) trong pilot là do lệch quy ước giữa DFD và đề tài, không phải do LLM sai.
- Sau khi đổi quy ước, điểm có hướng gần bằng điểm vô hướng.
- Điểm gãy thật còn lại là thiếu cạnh (B2 recall 0.52 ở callista, khám phá nông) và các cạnh gián tiếp mà GT không có: 6 service → rabbitmq qua Spring Cloud Bus, kafka → zookeeper.
- Cạnh `kafka → zookeeper` thực ra đúng theo quy ước, nhưng luật L6 không xác định được nên giữ chiều DFD. Đây là một lỗi của GT đã làm sạch.

**Giới hạn:**
- GT đã làm sạch được định chiều bằng luật. Cạnh giữa service là HTTP/config nên `build_gt.py` (dựa trên import) không kiểm được; sau đó nhóm viết bộ kiểm Spring Cloud riêng và kiểm được 196/326 cạnh của 14 app ([spring-verifier](../spring-verifier/README.md)).
- Luật định chiều cùng quy ước mà LLM tự nhiên dùng, nên điểm tăng một phần là do thiết kế. Đó đúng là mục đích: so trên cùng một quy ước.
- Commit gốc của GT vẫn chưa biết; dùng snapshot `pushed_at` như WP02.
- Chưa có người duyệt luật L5/L6.

## 3. Tập dữ liệu chính thức (người dùng chốt)

Người dùng chọn theo gợi ý của agent, dựa trên những gì đã chạy tái lập được:

| Vai trò | Dự án | Lý do |
|---|---|---|
| **Dev** (thiết kế, chỉnh prompt và luật) | MediaStore, TeaStore | Nhỏ, GT kiểm chứng; CIAO/ArchView/Code of Theseus đã chạy tái lập trên cả hai |
| **Test** | TEAMMATES, JabRef, BigBlueButton | Có GT kiểm chứng, vượt 1M token (ước lượng); JabRef đã kiểm mù |
| **Phụ** | 6 repo G-R2A; microSecEnD (GT đã làm sạch, bên trên) | G-R2A: ánh xạ và đặc tả do agent/LLM đặt. microSecEnD: không có đặc tả NL, GT định chiều bằng luật |

Không chỉnh prompt hay luật dựa trên kết quả của tập test.
