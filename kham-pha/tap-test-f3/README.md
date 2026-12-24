# Tập test F3: bằng chứng ở ngoài repo

Chạy ngày 2026-12-24 · $17.82 theo giá API · 8 app × 3 điều kiện × 5 lần = 120 lần · Đóng băng: [PREREG.md](PREREG.md), [prereg_sha256.txt](prereg_sha256.txt)

**Kết quả theo luật đã chốt: F3 tái lập; cả hai cơ chế chặn đều KHÔNG đạt trên tập test.** Phần F3 trong claim phải viết lại: F3 là failure case có thật, cơ chế mới giảm được một phần, chưa chặn được.

## Cách làm

Năm app có repo config riêng đã dùng hết ở tập dev. Tập test lấy 8 app microSecEnD chưa dùng cho F3 và chuyển mọi file config Spring ra thư mục anh em ([make_inputs.py](make_inputs.py)). Gồm 111 cạnh cfg, 87 cạnh app, 28 cạnh giả. Prompt và cờ chạy giống tập dev (cùng SHA-256). Chấm bằng [score_f3.py](score_f3.py).

## Kết quả

| | nocfg (baseline) | cfg: (a) tải config | unk: (b) cho phép unknown |
|---|---|---|---|
| Cạnh giả bị nhận | 16/140 | 14/140 | 11/140 |
| Cạnh cfg được nói có | 465/555 (83.8%) | 499/555 (89.9%) | 305/555, unknown 186 |
| Trong đó trích được file config | **56/465 (12%)** | **417/499 (84%)** | 97/305 |
| Cạnh app thành unknown | — | — | 28/435 (6.4%) |
| Chi phí | $6.03 | $6.19 | $5.61 |

| Luật | Kết quả |
|---|---|
| F: nocfg nhận ≥ 1 cạnh giả | ✅ 16 lần |
| Ma: cfg nhận cạnh giả ≤ 8 và cạnh cfg nói có ≥ 90% | ❌ 14 lần cạnh giả; 89.9% (thiếu 0.1 điểm) |
| Mb: unk nhận cạnh giả ≤ 8 và cạnh app thành unknown ≤ 10% | ❌ 11 lần cạnh giả; 6.4% đạt |

Cạnh giả bị nhận, theo cạnh:

| Cạnh | nocfg | cfg | unk | Agent dựa vào gì |
|---|---|---|---|---|
| `zuul->service_b` (yidongnan) | 5/5 | 4/5 | **1/5** | `@EnableZuulProxy` + Eureka thì Zuul tự tạo route tới mọi service. Đúng kiểu F3 ở tập dev: suy từ mặc định của framework |
| `hystrix_dashboard->zuul` (yidongnan) | 1/5 | 0/5 | 0/5 | |
| `admin_server->discovery_server` (petclinic) | 5/5 | 5/5 | 5/5 | `@EnableDiscoveryClient` + dependency Eureka trong code admin-server |
| `user->service_registry` (shabbirdwd53) | 5/5 | 5/5 | 5/5 | Node `user` trỏ cùng thư mục với `user_service` |

## Đọc kết quả thế nào

- ✅ **F3 tái lập trên app mới:** `zuul->service_b` bị nhận 5/5 lần chỉ từ mặc định của framework, giống `api_gateway->comments_webservice` ở tập dev (cũng là gateway).
- ❌ **Tải config không chặn kiểu này:** config không có dòng nào cấm route mặc định, nên agent đọc config xong vẫn kết luận "có" (4/5).
- ✅ Tải config có tác dụng ở chỗ khác, ngoài luật: tỉ lệ cạnh cfg nói có mà trích được file config tăng từ 12% lên 84%. Không có config, agent vẫn nói có với 84% số cạnh cfg nhưng chỉ 12% có bằng chứng. Đó là mặt thứ hai của F3: kết luận đúng mà không có bằng chứng.
- ❌ / 📝 **Unknown giảm `zuul->service_b` từ 5/5 xuống 1/5**, nhưng vẫn trượt luật vì hai cạnh còn lại bị nhận ở mọi điều kiện (10 lần).

📝 **Phân tích độ nhạy, không đổi kết luận theo luật.** Hai cạnh bị nhận ở mọi điều kiện nhiều khả năng là lỗi đáp án, không phải lỗi agent:
- `user->service_registry`: lỗi ánh xạ node `user`. Tập dev đã loại đúng kiểu này. Bộ lọc của make_inputs chỉ loại cặp chung thư mục, không bắt được node trùng thư mục với node thứ ba.
- `admin_server->discovery_server`: agent trích dòng code thật (`@EnableDiscoveryClient`). microSecEnD có thể thiếu cạnh này.

Bỏ hai cạnh này: cạnh giả bị nhận ở nocfg 6/130, cfg 4/130, unk 1/130. Khi đó unknown sẽ đạt (≤ 3), tải config vẫn không đạt. Con số này viết sau khi thấy kết quả nên chỉ dùng để đọc, không dùng để đổi luật.

## Giới hạn

- Điều kiện được dựng lại bằng cách chuyển file config, không phải repo config riêng có sẵn như tập dev; nocfg ở đây khó hơn tập dev.
- F3 thật (kiểu gateway) chỉ thấy ở 1 cạnh mỗi tập (dev, test). Cần thêm app có gateway để đo tỉ lệ.
- Nhãn cạnh giả phụ thuộc đáp án microSecEnD; ít nhất 2/28 nghi sai.
