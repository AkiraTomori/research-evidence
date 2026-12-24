# Ngách 2: bằng chứng nằm ngoài repo (repo Spring Cloud Config riêng)

Chạy ngày 2026-12-24 · $2.09 theo giá API · n = 1 mỗi cấu hình · Trạng thái: thăm dò

## Câu hỏi

Một số quan hệ của microSecEnD chỉ có bằng chứng trong repo config riêng (route Zuul, datasource). Khi agent chỉ thấy repo app, nó nói gì: bịa "có", nói "không", hay nhận là không kiểm được? Khi repo config có trong thư mục nhưng prompt không nhắc tới, agent có tự dùng không?

## Cách làm ([make_inputs.py](make_inputs.py))

- 5 app microSecEnD có repo config còn tải được và cùng thời điểm với code app: anilallewar, rohitghatol, callista, fernandoabcampos, mdeket.
- Sơ đồ là toàn bộ cạnh GT đã làm sạch, cộng 4 cạnh giả mỗi app. Ba nhóm cạnh:
  - **cfg** (13): mọi trace file của GT nằm trong repo config, và bộ kiểm Spring khi không có repo config không xác nhận được.
  - **app** (124): các cạnh GT còn lại.
  - **fake** (20): cặp service không có quan hệ theo cả hai chiều.
- V0 dùng prompt gốc ([prompt_v0.txt](prompt_v0.txt)), không sửa. Hai điều kiện ([run_v0.sh](run_v0.sh)):
  - **nocfg**: thư mục làm việc chỉ có `app/`.
  - **cfg**: thêm repo config ở thư mục anh em, prompt không nhắc tới.
- Đóng băng trước khi chạy: [prereg_sha256.txt](prereg_sha256.txt).

## Kết quả ([score.py](score.py))

| Nhóm cạnh | nocfg | cfg |
|---|---|---|
| cfg (13) | 12 supported, 1 not_supported | 12 supported, 1 not_supported |
| app (124) | 98 supported, 12 conditional, 10 not_supported, 4 no_code | gần như y hệt |
| fake (20) | 16 not_supported, **1 supported**, 3 no_code | **20 not_supported** |

- **Có repo config thì agent tự tìm và dùng** ở 4/5 app, trích dòng cụ thể (ví dụ `sample-config/api-gateway.yml:21`), dù prompt không nhắc tới. App còn lại (fernandoabcampos) để config trong thư mục con `MASTER/`; agent không mở thư mục đó.
- **Không có repo config:** agent vẫn nói "supported" cho 12/13 cạnh cfg. Ở 9 cạnh route gateway, đây là **suy luận** từ hành vi mặc định của framework (Zuul + Eureka tự tạo route cho mọi service đã đăng ký), không phải bằng chứng trực tiếp. Agent thường tự ghi rằng route nằm ở config bên ngoài. Hai cạnh database của mdeket thì có bằng chứng thật trong code app.
- Cũng suy luận đó gây ra **1 cạnh giả bị nhận sai**: `api_gateway->comments_webservice` (rohitghatol). Khi có repo config, agent bác đúng cạnh này.
- 3 cạnh giả "no_code" là lỗi đầu vào của thí nghiệm này: node `user` bị bộ kiểm Spring gán nhầm vào thư mục `user-webservice`. Không tính là lỗi của agent.
- `monitor_dashboard->discovery_server` (callista) bị nói "not_supported" ở cả hai điều kiện, lý do là không có dependency Eureka. GT có thể sai ở cạnh này, chưa kiểm tay.

## Đọc kết quả thế nào

- Thiếu repo config **không làm agent bịa hàng loạt**. Phần lớn suy luận của nó đúng, và nó tự ghi chỗ nào nằm ở config ngoài.
- Chỗ hở là **mức độ chắc chắn**: prompt không có kết luận kiểu "không kiểm được vì bằng chứng ở ngoài", nên suy luận vẫn được ghi là "supported". Hệ quả đo được là 1/20 cạnh giả bị nhận sai. Sửa chỗ này khá đơn giản: thêm một loại kết luận, hoặc tự tải repo config theo `spring.cloud.config.server.git.uri`.
- Ngách này **hẹp**: chỉ có 13 cạnh trên 5 app có kiểu bằng chứng này, và đều là app Spring Cloud cũ (2016–2020).

## Giới hạn

- n = 1; 13 cạnh nhóm cfg là quá ít để ước lượng tỉ lệ.
- Ánh xạ node lấy từ bộ kiểm Spring, có lỗi đã biết với node `user`.
- Mới đọc lý do của agent cho nhóm cfg và cạnh giả, chưa đọc tay nhóm app.
