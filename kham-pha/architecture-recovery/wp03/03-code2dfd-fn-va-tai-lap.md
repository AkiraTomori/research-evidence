# WP02 bổ sung: nguyên nhân Code2DFD bỏ sót cạnh, và vì sao recall thấp hơn paper (2026-12-23)

[← Tóm tắt domain](../00-tom-tat.md) · Trạng thái: `Exploring` · Người làm: agent (Claude), theo yêu cầu người dùng (việc treo #3, #4 của WP02). File nằm trong `wp03/` vì dùng GT và script của WP03.

## Kết luận ngắn

1. **Tái lập đúng số liệu của paper.** Code2DFD bản 2023 khớp đúng TP/FP/FN của paper (Table 4, information flows) trên 13/17 app ngay từ đầu. 4 app lệch: 3 app tìm ra nguyên nhân, app thứ tư (yidongnan) chỉ lệch 1 cạnh trong GT. Sau khi chỉnh, tổng là **TP 314, FP 27, FN 61**, so với paper **314 / 27 / 62** (R 0.837 so với 0.84).
2. **Recall thấp hơn paper không phải do tool kém đi.** Nguyên nhân là môi trường và dữ liệu đã trôi khỏi trạng thái lúc paper chạy:
   - Repo config bên ngoài đã đổi.
   - Paper dùng một bản clone khác của app.
   - GT có thêm cạnh.
3. **Một phần ba số cạnh bị bỏ sót có bằng chứng nằm ngoài repo được phân tích.** Đó là các file trong repo Spring Cloud Config riêng.

## 1. Phân loại 102 cạnh bỏ sót (bản tool hiện tại, GT = DFD ∪ trace)

Script: [classify_code2dfd_fn.py](scripts/classify_code2dfd_fn.py). Output: [code2dfd_fn.json](code2dfd_fn/code2dfd_fn.json), [summary](code2dfd_fn/code2dfd_fn_summary.txt). Nhãn được gán theo luật deterministic, dựa trên dòng trace của GT ở commit snapshot. Tầng "nguyên nhân" được thêm sau khi xem hai tầng đầu.

| Nguyên nhân | Bản hiện tại (102) | Bản 2023 (90) | Ví dụ |
|---|---|---|---|
| C1 bằng chứng nằm ở repo config riêng | **33** | 26 | Route Zuul trong `anilallewar/microservices-basics-cloud-config/api-gateway.yml` |
| C2 GT không có bằng chứng (không có trace, hoặc trace `implicit`) | 19 | 19 | `user → auth_server` |
| C3 trace hỏng (file khác không tồn tại, dòng hỏng) | 5 | 4 | piomin |
| C4 Code2DFD thiếu node đầu hoặc cuối | 6 | 5 | `github_repository`, DB ngoài |
| C5 Code2DFD chỉ có chiều ngược | 4 | 4 | |
| C6 có đủ node, bằng chứng nằm trong repo | **35** | 32 | Chi tiết theo loại bằng chứng ở dưới |

Chi tiết nhóm C6 theo loại bằng chứng:

| Loại bằng chứng | Số cạnh | Ví dụ |
|---|---|---|
| Địa chỉ trong config | 12 | `syslog-address` của docker logging → logstash |
| Lời gọi HTTP | 11 | `"http://product-service/product/" + id` trong chuỗi |
| Annotation | 6 | `@EnableOAuth2Client` → cạnh auth server |
| Messaging | 5 | |
| Loại khác | 1 | |

- Có thể coi C2 và C3 (24 cạnh) là giới hạn của GT, không phải lỗi của tool.
- Code2DFD bản 2023 có tự tải repo config ngoài nếu tìm được URI, nên C1 không hoàn toàn nằm ngoài tầm với của tool. Dù vậy:
  - Repo config được tải ở trạng thái HEAD hiện tại.
  - Repo config của callista không được tải.
  - Với anilallewar và rohitghatol, repo config đã có trong máy mà route Zuul vẫn bị bỏ sót.
- Bản hiện tại bỏ sót thêm 12 cạnh so với bản 2023, tức là tool đã thụt lùi. Các cạnh này gồm 4 node DB ngoài, 2 FeignClient tên `user`, 3 cạnh `edge_server` và 3 cạnh zipkin/prometheus.

## 2. Vì sao recall thấp hơn paper (0.76–0.78 so với 0.84)

Các bước kiểm, theo thứ tự:

| Giả thuyết | Kiểm bằng cách | Kết quả |
|---|---|---|
| GT bị sửa sau paper | Tải GT ở 5 commit (2023-01 → 2024-09) qua GitHub API, chấm cùng output ([code2dfd_vs_gt_history.py](scripts/code2dfd_vs_gt_history.py), [gt_history.txt](code2dfd_fn/gt_history.txt)) | Có ảnh hưởng, nhưng nhỏ. Chỉ commit `d33ddca` (2023-04-06) đổi số, làm recall giảm khoảng 1.4 điểm. Từ `d33ddca` đến HEAD, GT giống nhau trên 16 app |
| Paper tính macro, mình tính micro | Đọc paper (arXiv v1 HTML): dòng Sum của Table 4 cho ra đúng 0.96/0.84 | Paper tính **micro**, giống mình. Bác bỏ giả thuyết |
| Khác commit app hoặc khác môi trường | So từng app với Table 4 ([paper_table4_I.tsv](code2dfd_fn/paper_table4_I.tsv)) | 13/17 app khớp đúng. Lệch ở 4 app: 3 app trong bảng dưới, cộng yidongnan (lệch 1 FN) |

| App | Trước | Nguyên nhân đã kiểm | Sau |
|---|---|---|---|
| spring-petclinic | 21/1/7 | Repo config ngoài đã xóa cấu hình Zipkin ngày 2026-05-02; Code2DFD tải bản HEAD. Checkout `5b18d48` (2022-12) rồi chạy lại trong Docker | **27/1/1** = paper |
| piomin | 9/1/4 | Paper chạy trên bản clone `blaugmail/clone-sample-spring-oauth2-microservices` (ghi trong `config.ini` của Code2DFD). Chạy lại trên bản clone | **12/1/1** = paper |
| callista | 19/0/23 | GT có 42 cạnh, paper có 32. Bỏ 10 cạnh `X → logstash` (Code2DFD bắt 0/10) | **19/0/13** = paper |

Riêng callista thì nguyên nhân mới là **giả thuyết**: lịch sử GT trước commit "migrating repo" (2023-01-26) không công bố nên không kiểm được. Ngoài ra còn lệch 1 FN ở yidongnan (GT có 29 cạnh, paper có 30). Ghi chép đầy đủ: [reproduce_table4.txt](code2dfd_fn/reproduce_table4.txt).

## Ý nghĩa cho đề tài

- **Bằng chứng ngoài repo là một loại điểm gãy có thật.** Một agent hay bộ kiểm chỉ đọc một repo sẽ không kiểm được khoảng 1/3 số cạnh bị bỏ sót. Muốn bao được loại cạnh này thì phải theo các liên kết cấu hình (URI của config server) và ghim phiên bản cho cả repo phụ.
- **Tái lập phụ thuộc vào cả repo phụ, không chỉ repo chính.** Một baseline chạy lại năm 2026 trên app năm 2022 có thể mất điểm mà không thay đổi một dòng code nào. Data card cần ghi commit của repo phụ.
- **Nhóm C6 (35 cạnh) là chỗ static analysis gãy thật:**
  - URL nằm trong chuỗi ghép.
  - Logging driver của docker.
  - Annotation OAuth.
  - Messaging.

  Đây là các ứng viên để thử xem LLM hoặc agent có bắt được hay không.

## Giới hạn

- Số liệu từng app trong Table 4 do agent đọc từ bản HTML của arXiv v1, coi ô FP trống là 0. Tổng các dòng khớp với dòng Sum của paper.
- Repo config của petclinic được checkout ở commit 2022-12 theo suy luận "trước khi paper đăng". Commit đúng mà paper dùng không được công bố.
- Phân loại C1–C6 làm bằng regex trên dòng trace, chưa có người duyệt mẫu.
