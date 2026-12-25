# Bước B: chuỗi kiểm chứng ở mức service

Chạy ngày 2026-12-25 · $21.13 theo giá API (dev: cũ $4.77, mới $4.85; test: cũ $5.86, mới $5.65) · 13 app × 5 lượt × 2 cấu hình = 130 lượt · Luật chốt trước: [PREREG.md](PREREG.md), [prereg_sha256.txt](prereg_sha256.txt) (kiểm lại sau khi chạy: OK)

## Kết luận

❌ **Không đạt theo luật chốt trước**, ở cả dev và test. Cách mới ổn định hơn hẳn (đạt luật 3, 4), nhưng giữ sai vượt ngưỡng, và trên test giữ đúng dưới ngưỡng.

| | Dev cũ | Dev mới | Test cũ | Test mới |
|---|---|---|---|---|
| Giữ đúng (quan hệ thật) | 602/660 (91.2%) | 627/660 (95.0%) | 747/945 (79.0%) | 728/945 (77.0%) |
| Giữ sai (quan hệ giả) | 1/75 | **10/75** | 10/130 | **18/130** |
| Quan hệ thật đổi kết luận giữa 5 lượt | 14/132 | **4/132** | 23/189 | **2/189** |

| Luật (cấu hình mới) | Dev | Test |
|---|---|---|
| 1. Giữ sai ≤ 5% | 13.3% ❌ | 13.8% ❌ |
| 2. Giữ đúng ≥ 85% | 95.0% ✅ | 77.0% ❌ |
| 3. Đổi kết luận ≤ 15% | 3% ✅ | 1% ✅ |
| 4. Hơn cũ | ✅ (bớt 10 quan hệ đổi kết luận) | ✅ (bớt 21) |

## Vì sao không đạt (phân tích sau khi thấy kết quả, chỉ để đọc, không đổi kết luận)

**1. Giữ sai tăng vì quan hệ qua message broker.** Prompt mới định nghĩa `messaging` gồm cả "A tới B qua broker". Agent áp đúng định nghĩa đó và giữ ổn định:
- `reminder→mailer` (apssouza): reminder ghi vào Kafka topic `todo-mail`, mailer đọc topic đó. Giữ 5/5.
- `config_server→zipkin_server` (callista), `turbine→card_statement_composite` (fernandoabcampos): gửi span/metric qua RabbitMQ. Giữ 5/5.
- `service_two→service_one` (mudigal): cùng exchange. Giữ 4/5.

Các cặp này được dựng làm quan hệ giả vì GT microSecEnD không có cạnh trực tiếp giữa chúng: dataset vẽ broker thành một node riêng (A → broker → B). Phần lớn không phải bịa; chúng lệch quy ước của dataset. Thêm `admin_server→discovery_server` (petclinic) bị cả hai cấu hình giữ 5/5; TN09 đã nghi GT thiếu cạnh này.

**2. Giữ đúng trên test giảm vì hai nhóm:**
- `implicit` 82 lượt: theo luật chốt trước, quan hệ không có dòng bằng chứng không tính là đã kiểm chứng. Phần lớn là admin server hoặc Weave Scope "thấy" mọi service qua Eureka hoặc Docker socket, không file nào nêu tên service. Nếu tính cả `implicit`, giữ đúng là 810/945 (85.7%).
- `reverse` 52 lượt: ví dụ `config_server→customers_service`, `discovery_server→vets_service`, `zookeeper→kafka`. Agent nói đúng theo quy ước "A phụ thuộc B" (service phụ thuộc config server). Nhưng **microSecEnD là dataset sơ đồ luồng dữ liệu (DFD, dựng cho Code2DFD)**: chiều của cạnh là chiều dữ liệu chảy (config đi từ config server tới service), không phải chiều phụ thuộc.

**Điều này có nghĩa là:** ở mức service, phần lớn lỗi không nằm ở khâu tìm bằng chứng mà ở **quy ước của quan hệ**: chiều phụ thuộc hay chiều dữ liệu, qua broker có tính là A → B không, "thấy qua discovery" có tính không. Cách mới làm lộ rõ lệch quy ước này vì nó gán loại và chiều một cách nhất quán (đổi kết luận 23 → 2), còn cách cũ dao động quanh chính những chỗ này.

## Hệ quả

- Không được sửa prompt hay luật trên tập test này rồi báo là đạt.
- Muốn đo lại cho đúng: chọn rõ quy ước (dependency hay data flow; broker là node riêng hay cho phép A → B), viết thành luật, thử trên dev, rồi chạy trên app chưa dùng. Còn 4 app microSecEnD có GT chưa dùng ở thí nghiệm nào: ewolff/microservice, ewolff/microservice-kafka, georgwittberger/apache-spring-boot-microservice-example, koushikkothagal/spring-boot-microservices-workshop.

## Giới hạn

- Quan hệ giả ít (15 dev, 26 test); một model.
- Phân tích nguyên nhân làm sau khi thấy kết quả, dựa trên lý do agent ghi; chưa kiểm tay từng quan hệ.
