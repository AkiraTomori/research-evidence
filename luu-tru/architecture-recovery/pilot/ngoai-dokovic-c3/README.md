# Chấm độ đúng 540 sơ đồ C3 của Dokovic & Rakocevic bằng bộ kiểm của nhóm

[← Ma trận tài liệu, A28](../../wp01/01-ma-tran-tai-lieu.md)

Chạy ngày 2026-12-23. Không gọi LLM, chi phí 0.

## Câu hỏi

Luận văn A28 chỉ đo độ ổn định của sơ đồ qua 10 lần chạy và để độ đúng cho nghiên cứu sau. Ở đây dùng `../gt/build_gt.py`, không sửa, để kiểm từng quan hệ trong sơ đồ C3 (component là class) có bằng chứng trong code không.

## Dữ liệu và cách làm

- Sơ đồ: gói Zenodo 10.5281/zenodo.23298354, thư mục `results4/`, 540 file C3 (3 dự án × 3 model × 3 input × 2 package × 10 lần).
- Code nguồn (họ không ghi commit):
  - apache-maven: tag `maven-3.9.15`, commit `98b2cdbf`, khớp 736/736 class với output Spoon của họ.
  - jhipster-sample-app: HEAD `cd6f935f` (2026-12-04). spring-boot-admin: HEAD `56b0f41b` (2026-12-23). Cả 4 package C3 khớp đủ class với output Spoon; ngoài package có class mới, nên cạnh có thể lệch nhẹ so với bản họ dùng.
- `make_cfg.py`: mỗi file Java trong package C3 là một component (tên class). `build_gt.py` chạy riêng cho 6 package, kết quả ở `gt_out/`.
- Đối chiếu: số cạnh trong package mà bộ kiểm tìm được gần với số Spoon của họ báo (Table 2): maven 86 và 84 so với 78 và 76; jhipster domain 8 so với 6; spring-boot-admin 7 và 1 so với 5 và 1.
- `score.py`: đọc quan hệ theo luật trong README của họ (đầu `<` và `>` thành 2 cạnh, chỉ `<` thì đảo chiều, còn lại giữ chiều viết). Ghép nhãn node với tên class (bỏ dòng stereotype, bỏ khoảng trắng và hoa thường). Chỉ chấm quan hệ mà cả hai đầu là class trong package; cạnh trùng trong một sơ đồ tính một lần.
- Precision = quan hệ `verified` / quan hệ được chấm. Recall = số cạnh `verified` của package mà sơ đồ có vẽ / tổng cạnh `verified` của package, cộng dồn qua các sơ đồ.

## Kết quả

Đầy đủ ở `score_output.txt`; từng quan hệ ở `edges_scored.csv.gz`.

| Input | Sơ đồ | Quan hệ được chấm | Precision | Recall |
|---|---|---|---|---|
| Chỉ code | 180 | 1,524 | 0.705 | 0.205 |
| Code + Spoon | 180 | 2,667 | 0.840 | 0.426 |
| Chỉ Spoon | 180 | 3,974 | 0.929 | 0.703 |

Theo model, input chỉ code: Gemini 2.5 Flash P 0.745 / R 0.337; GPT-4.1 mini 0.758 / 0.266; GPT-4.1 nano 0.169 / 0.011.

Theo dự án, input chỉ code: maven 0.738 / 0.177; jhipster 0.946 / 0.389; spring-boot-admin 0.429 / 0.467.

Quan hệ không có bằng chứng, phân theo loại (tự động: có đường đi qua các cạnh có bằng chứng hay không):

| Input | Không có bằng chứng | Không có đường nào (LLM vẽ thêm) | Gián tiếp (A→X→B) | Ngược chiều |
|---|---|---|---|---|
| Chỉ code | 388 | 314 | 57 | 17 |
| Code + Spoon | 269 | 109 | 139 | 21 |
| Chỉ Spoon | 64 | 21 | 40 | 3 |

Kiểm tay 4 mẫu: `Registration → Info/Tags/StatusInfo` và `InstanceId → Registration` (spring-boot-admin), `DefaultMavenProjectBuilder → ProjectBuildingResult` (maven): file nguồn không nhắc tới class đích, LLM vẽ thêm. `FileModelSource → ModelSource`, `DefaultModelProblemCollector → ModelProblemCollector`: kế thừa qua một interface trung gian, đúng là quan hệ gián tiếp.

Ngoài phạm vi chấm: 10,531 lượt đầu quan hệ trỏ ra ngoài package (khoảng 8,000 là class ở package khác; còn lại là kiểu của JDK như `Serializable`, `Map`, hoặc nhãn ghi FQN).

## Đọc kết quả thế nào

- Khi chỉ đưa code, 3 model đều vẽ thiếu nhiều (recall 0.01–0.34) và khoảng 3/10 quan hệ không có bằng chứng; phần lớn trong số đó không có cả đường gián tiếp.
- Hai điều kiện có Spoon được prompt dặn vẽ theo danh sách dependency của Spoon (luận văn mục 5.3.2). Precision cao ở đó chủ yếu đo việc chép đúng danh sách, không phải khả năng tự khôi phục kiến trúc.
- Ổn định không có nghĩa là đúng: GPT-4.1 nano ở input chỉ code có node consistency C3 0.934 theo luận văn (Table 8), nhưng precision quan hệ ở đây chỉ 0.169. Hai số đo hai thứ khác nhau (node so với cạnh) nên chỉ là minh hoạ, không phải so sánh trực tiếp.

## Giới hạn

- Chỉ C3. C2 không chấm được vì container là nhóm package do LLM tự đặt tên.
- Bản code jhipster và spring-boot-admin là bản hiện tại, không chắc trùng bản họ dùng.
- Chưa có người kiểm độc lập ngoài 4 mẫu trên. Bộ kiểm có thể bỏ sót quan hệ qua reflection, generic sâu, hoặc annotation; số "LLM vẽ thêm" là cận trên.
- Điểm ở đây là điểm chặt (R1). Theo quy ước R3 của nhóm, một phần cạnh gián tiếp qua interface có thể được tính.

## Chạy lại

`config.json` trỏ tới đường dẫn tạm trong scratchpad. Muốn chạy lại: tải gói Zenodo, clone 3 repo ở commit trên, sửa đường dẫn `S`, `X` trong `make_cfg.py` và `score.py`, rồi chạy `make_cfg.py`, `build_gt.py config.json <key> out/<key>` cho 6 key, và `score.py`.
