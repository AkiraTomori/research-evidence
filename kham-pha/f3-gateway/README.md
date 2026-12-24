# Đi sâu F3: quan hệ ngầm định qua gateway (bước 1–4)

Làm ngày 2026-12-24 · bước 1–3 $0 (quét deterministic, đối chiếu lần chạy cũ), bước 4 $7.01 theo giá API (110 lần chạy) · Đóng băng bước 4: [PREREG.md](PREREG.md), [prereg_sha256.txt](prereg_sha256.txt)

**Kết luận:** F3 dạng "suy từ mặc định" là **quan hệ ngầm định**: gateway tự route tới service mà không có dòng nào nhắc tới service đó. Bộ quét deterministic nhận ra cả 2/2 ca F3 thật. Có lựa chọn `implicit`, agent ghi đúng 30/30. Theo luật đã chốt, cơ chế **không đạt** vì trượt 1/4 điều kiện; 5/6 lần trượt là do nhãn của bộ quét sai.

## Bước 1: quét gateway ([quet_gateway.py](quet_gateway.py))

Có 11 gateway trong 20 repo: 10 Zuul (`@EnableZuulProxy`), 2 Spring Cloud Gateway; ewolff không có ánh xạ node nên bỏ. Bộ quét đọc route trong module gateway, trong repo config riêng và trong module khác của app (ví dụ config-server native của piggymetrics).

Ba lỗi phân loại được sửa trong lúc làm, đều kiểm tay trong code:
- piggymetrics: config gateway nằm ở `config/src/main/resources/shared/gateway.yml` (`ignoredServices: '*'`, route theo `url`).
- mdeket: gateway gọi thẳng service (`@FeignClient("movie-service")`, `restTemplate.exchange("http://movie-service/...")`), nên là khai báo, không phải ngầm định.
- rohitghatol: route `user` có `url: http://${authserver.hostname}...` trỏ tới auth server.

## Bước 2: định nghĩa

Quan hệ gateway → S là **khai báo** (có route hoặc lời gọi nhắc S), **ngầm định** (không có, nhưng Zuul + Eureka tự route vì không có `ignoredServices: '*'`, và S đăng ký Eureka), hoặc **bị chặn** (route mặc định tắt).

## Bước 3: đối chiếu với các lần chạy cũ ([doi_chieu.py](doi_chieu.py), $0)

- ✅ **Cả 2 ca F3 thật đều là ngầm định:** `rohitghatol api_gateway->comments_webservice` (dev) và `yidongnan zuul->service_b` (test). Đáp án microSecEnD không tính cả hai.
- ✅ **Agent xử lý không nhất quán:** cùng loại cạnh, cùng có config, agent bác `comments_webservice` 0/5 nhưng nhận `service_b` 4/5.

## Bước 4: thêm lựa chọn `implicit` ([score.py](score.py))

11 app, 43 cạnh (28 khai báo, 6 ngầm định, 9 bị chặn; bỏ config server và Eureka server vì gateway là client của chúng). Workspace có app và repo config riêng. Prompt gốc (base) so với prompt thêm đúng một lựa chọn `implicit` (impl), mỗi prompt 5 lần.

| | base (prompt gốc) | impl (thêm `implicit`) | Luật |
|---|---|---|---|
| Cạnh ngầm định | có 10/30, không 20/30 | **implicit 30/30** | ≥ 70% ✅ |
| Cạnh khai báo nói có | 136/140 | 129/140 (92.1%) | ≥ 90% ✅ |
| Cạnh khai báo bị ghi implicit | 0 | 9/140 (6.4%) | ≤ 10% ✅ |
| Cạnh bị chặn nói có hoặc implicit | 12/45 | 6/45 (13.3%) | ≤ 10% ❌ |
| Chi phí | $3.72 | $3.29 | |

**Theo luật đã chốt: KHÔNG ĐẠT** (trượt điều kiện 4).

- ✅ **Prompt gốc làm agent đoán:** mỗi cạnh ngầm định bị chia đôi giữa "có" và "không" qua các lần chạy (ví dụ `comments_webservice` 3 có / 2 không). Có lựa chọn `implicit` thì 30/30 lượt nhất quán.
- 📝 **5/6 lần trượt điều kiện 4 là do nhãn sai:** `petclinic api_gateway->admin_server` bị bộ quét xếp "bị chặn" (không có route). Agent ghi `conditional` 5/5 với lý do: gateway có Spring Boot Admin client, chỉ bật ở profile `kubernetes`. Đây là quan hệ client có điều kiện, không phải route; agent đúng. Bỏ cạnh này: 1/40 (2.5%) thì đạt. Phép tính này làm sau khi thấy kết quả nên chỉ để đọc, không đổi luật.
- Lần trượt còn lại: `anilallewar comments_webservice` 1/5 lần ghi `implicit`, vì bỏ qua `ignoredServices: '*'` trong repo config.
- 📝 2 lần chạy base trả JSON có ký tự escape sai (`\'`), không đọc được, nên tính là thiếu kết luận. Không ảnh hưởng điều kiện impl.

## Ý nghĩa

- F3 dạng 2 không phải "agent bịa". Nó là một loại quan hệ chưa có trạng thái riêng: có lúc chạy, không có dòng code. Đáp án công bố (microSecEnD) và agent đều xử lý nó không nhất quán.
- Với sản phẩm: bộ quét gắn được nhãn ◐ "ngầm định: route mặc định của gateway" một cách deterministic; agent có lựa chọn `implicit` thì cũng nhất quán.
- Bài học cho bộ quét: quan hệ gateway → S có thể đi qua nhiều kênh (route, lời gọi, client của config/registry/admin). Bộ quét mới chỉ xét route và lời gọi.

## Giới hạn

- 6 cạnh ngầm định, ở 3 app.
- Nhãn từ bộ quét viết trong cùng ngày, đã thấy 1 nhãn sai (petclinic admin client).
