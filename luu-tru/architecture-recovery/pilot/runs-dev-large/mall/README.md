# mall: repo lớn thứ hai ngoài tập test (2026-12-23)

Repo `macrozheng/mall` commit `dcaa93b`. Java main 542K token cl100k, trong đó 414K là code MyBatis tự sinh (`mall-mbg`).

## Đáp án

[`gt_owner.json`](gt_owner.json): sơ đồ chủ repo `document/resource/re_mall_system_arch.jpg` vẽ quan hệ từ cả khối backend tới từng kho; tách theo từng service bằng cấu hình và code (grep, không LLM). 12 quan hệ: admin → MySQL, Redis, ObjectStorage (OSS/MinIO); portal → MySQL, Redis, MongoDB, RabbitMQ; search → MySQL, Elasticsearch; cả ba → Logstash.

Ba quan hệ tới Logstash chỉ có hiệu lực khi `logstash.enableInnerLog=true` (`mall-common/src/main/resources/logback-spring.xml:65-78`); mặc định false, profile dev ghi false, prod không đặt. Sơ đồ chủ repo vẫn vẽ ELK như luôn bật.

## Các lượt chạy và chấm (mức service/kho, n = 1, chấm tay)

| Lượt | Kết quả | Khớp đáp án | Chi phí quy đổi |
|---|---|---|---|
| [B2-r1](B2-r1/) | 12 service/kho, 14 quan hệ; bằng chứng là dòng cấu hình đúng chỗ | 12/12, không có quan hệ sai trong phạm vi chấm. Vẽ Logstash như luôn bật | $0.09, 26 s, 9 lượt |
| [CIAO-r1-goc](CIAO-r1-goc/) | **Bỏ qua cả 2 section, tài liệu rỗng, không báo lỗi** (561K > 400K token) | 0 | $0 |
| [CIAO-adapted-r1](CIAO-adapted-r1/) | Chỉ Java, bỏ `src/test`, ngưỡng 900K. 983K token Claude mỗi lượt gọi, sát giới hạn 1M. 6 sơ đồ | 9/9 quan hệ không điều kiện; không vẽ Logstash (input chỉ có Java nên không thấy `logback-spring.xml` và yml) | $9.27, 278 s |

Ngoài đáp án, CIAO vẽ thêm Alipay và mall-demo → mall-admin (RestTemplate); cả hai có trong code nhưng sơ đồ chủ repo không vẽ.

## Đọc kết quả

- Giống apollo: ở mức service/kho, baseline không vẽ sai. CIAO nguyên bản gãy ở khâu đưa repo vào; bản chỉnh sửa vừa đủ chỗ (983K/1M), chủ yếu vì code tự sinh.
- B2 rẻ hơn CIAO khoảng 100 lần và lần này đủ 12/12.
- Chỗ cả B2 lẫn sơ đồ chủ repo đều không thể hiện: quan hệ phụ thuộc vào cờ cấu hình (Logstash ở mall, Eureka/database discovery ở apollo).
