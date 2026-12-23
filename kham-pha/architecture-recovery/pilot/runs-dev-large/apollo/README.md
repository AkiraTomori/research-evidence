# apollo: repo lớn đầu tiên ngoài tập test (2026-12-23)

Repo `apolloconfig/apollo` commit `3e4d152`. Java (bỏ test) khoảng 448K token cl100k. Chọn theo bảng chi phí ngày 2026-12-23, người dùng đồng ý.

## Đáp án

[`gt_owner.json`](gt_owner.json): lấy từ sơ đồ chủ repo `doc/images/overall-architecture.png`, rồi tìm dòng code cho từng mũi tên bằng grep, không dùng LLM. Mức service/DB, gộp Meta Server và Eureka server vào ConfigService (R7). Có 6 mũi tên: Portal→ConfigService, Portal→AdminService, Portal→PortalDB, ConfigService→ConfigDB, AdminService→ConfigDB, AdminService→ConfigService (mũi tên cuối chỉ đúng ở chế độ Eureka).

Sơ đồ chủ repo đã cũ so với code:
- Ảnh sửa lần cuối 2018-07-28. Ngày 2026-03-21 (PR #5580), `scripts/build.sh` chuyển bản build mặc định sang profile `database-discovery`: service đăng ký vào ConfigDB, Eureka tắt.
- Code hỗ trợ 6 cơ chế discovery; sơ đồ chỉ vẽ Eureka.
- Meta Server trên sơ đồ là tiến trình riêng; trong code là package `metaservice/` trong `apollo-configservice`.

## Các lượt chạy

| Lượt | Cấu hình | Kết quả | Chi phí quy đổi |
|---|---|---|---|
| [B2-r1](B2-r1/) | Agent Read/Grep/Glob, prompt `prompt_common.txt`, trần $3 | 5 component, 7 mũi tên, 9 lượt | $0.07, 93 s |
| [CIAO-r1-goc](CIAO-r1-goc/) | CIAO nguyên bản (gom py/html/css/js/java) | **Bỏ qua cả 2 section, tài liệu rỗng, không báo lỗi**: prompt 1.59M token vượt ngưỡng `TOKEN_LIMIT = 400_000` của CIAO | $0 |
| [CIAO-adapted-loi-test](CIAO-adapted-loi-test/) | Chỉ Java, ngưỡng 900K | Lỗi khi gọi model: repomix gom cả `src/test/` (837K token cl100k) vì mẫu loại trừ của CIAO chỉ có `tests/**` | $0 |
| [CIAO-adapted-r1](CIAO-adapted-r1/) | Chỉ Java, bỏ `**/src/test/**`, ngưỡng 900K (thực tế 396K, dưới ngưỡng gốc) | 8 sơ đồ PlantUML, từ mức module tới mức class | $7.46, 164 s |

CIAO-adapted đã đổi cấu hình gom file của CIAO, nên không còn là CIAO nguyên bản. Biến môi trường `CIAO_INCLUDE`, `CIAO_IGNORE_EXTRA`, `CIAO_TOKEN_LIMIT` trong `../../scripts/run_ciao_subscription.py` ghi vào `meta.json`.

## Chấm theo đáp án (mức service/DB, n = 1, chấm tay)

| | Mũi tên khớp đáp án | Ghi chú |
|---|---|---|
| B2 | Chặt: 3/6 (P 0.50, R 0.50). Nếu coi `mysql` là cả hai DB: 6/6 | Gộp PortalDB và ConfigDB thành một `mysql`. Vẽ Eureka thành node riêng; ConfigService→Eureka thành self-loop sau khi gộp. Bằng chứng DB là dòng `spring.datasource.url = ${spring_datasource_url}`, không cho biết DB nào. Bằng chứng Portal→Admin trỏ dòng khai báo class |
| CIAO-adapted (Figure 3.1-2) | 6/6 (P 1.00, R 1.00) | Tách đúng 2 DB, ghi Meta Service và Eureka nằm trong config service, vẽ cả DatabaseDiscoveryService và Admin→ConfigDB (heartbeat), tức là đúng với bản build mặc định hiện nay hơn sơ đồ chủ repo. Không có bằng chứng file:dòng; 9/9 tên class trên nhãn có thật trong code |

Ngoài đáp án: CIAO vẽ thêm Client SDK, người dùng, SMTP, webhook, LDAP, OIDC, session store, Kubernetes, Nacos/Consul/Zookeeper. Các mũi tên này có cơ sở trong code (profile tuỳ chọn) nhưng sơ đồ chủ repo không vẽ, nên không tính.

Mức module và class của CIAO-adapted: xem [cham-ciao-module-class](cham-ciao-module-class/README.md). Module 33/33 mũi tên phụ thuộc có import; class precision 0.91, recall 0.60 trong các class đã vẽ, không thấy mũi tên vẽ thêm.

## Đọc kết quả

- Ở mức service/DB, repo lớn chưa làm baseline gãy về độ đúng: CIAO-adapted đạt 6/6. Chỗ gãy nằm ở khâu đưa repo vào: CIAO nguyên bản trả tài liệu rỗng mà không báo lỗi.
- B2 rẻ hơn CIAO khoảng 100 lần nhưng gộp mất chi tiết DB và dẫn bằng chứng yếu.
- Sơ đồ chủ repo, nguồn đáp án "độc lập", lệch bản build mặc định hiện tại.

## Giới hạn

n = 1 mỗi cấu hình. Chấm tay một người, chưa có người thứ hai. Chưa chấm các sơ đồ mức module và mức class của CIAO.
