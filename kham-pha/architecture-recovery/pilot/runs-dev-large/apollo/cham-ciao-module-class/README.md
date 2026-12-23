# Chấm sơ đồ module và class của CIAO-adapted-r1 trên apollo (2026-12-23)

Không gọi LLM, chi phí 0. Dùng `../../../gt/build_gt.py` không sửa.

## Cách làm

- `make_cfg.py`: hai config cho `build_gt.py`. Mức module: 12 module Maven trong repo là component. Mức class: 530 class main (bỏ `src/test`) là component, tên theo FQN.
- `score_ciao.py`: đọc PlantUML trong `../CIAO-adapted-r1/documentation.md`, đọc chiều mũi tên như thí nghiệm Dokovic, ghép nhãn khối với tên class (dòng đầu của nhãn; tên trùng thì lọc theo module của hình). Module ngoài repo (apollo-core, foundation, tracer, openapi sinh mã, apollo-client) kiểm bằng dòng import.
- Kết quả từng mũi tên: `edges_scored.csv`; số tổng: `score_output.txt`.

## Kết quả

**Mức module (Figure 3.1-1).** 36 mũi tên. 33 mũi tên phụ thuộc đều có dòng import trong code (15 khai báo trực tiếp trong pom, 18 qua phụ thuộc bắc cầu). 3 mũi tên còn lại là chú thích, không phải phụ thuộc ("supplies bean", "generates SQL"). CIAO không bỏ sót cặp module nào có import.

**Mức class (Figure 3.1-4 đến 3.1-8).**

| Hình | Mũi tên chấm được | Precision | Recall trong các class đã vẽ |
|---|---|---|---|
| configservice | 54 | 0.89 | 48/70 = 0.69 |
| adminservice | 39 | 1.00 | 39/83 = 0.47 |
| biz | 12 | 0.83 | 10/12 = 0.83 |
| portal | 20 | 0.80 | 16/30 = 0.53 |
| audit | 20 | 0.95 | 19/26 = 0.73 |
| Tổng | 145 | 0.91 | 132/221 = 0.60 |

34 mũi tên không chấm được vì khối là nhóm (ví dụ "18 Spring Data repositories", "portal.controller (27 controllers)").

Kiểm tay 13 mũi tên không có bằng chứng trực tiếp:
- 6 mũi tên `ReleaseMessageScanner → listener`: scanner gọi qua interface `ReleaseMessageListener`, việc đăng ký nằm ở `ConfigServiceAutoConfiguration`. Theo R3 (interface tính cho class hiện thực) thì được chấp nhận.
- 4 mũi tên gián tiếp qua một class trung gian (portal).
- 3 mũi tên "không có đường" đều do khối gộp hai class: script lấy dòng đầu là interface, còn class hiện thực mới là bên tham chiếu (`DatabaseServiceRegistryImpl → ServiceRegistryService`), hoặc tham chiếu nằm trong chuỗi SpEL `@PreAuthorize("@apolloAuditLogQueryApiPreAuthorizer...")` mà bộ kiểm không đọc.

Không thấy mũi tên nào CIAO vẽ thêm mà code không có.

Mũi tên bị bỏ sót chủ yếu là phụ thuộc vào class cấu hình (`BizConfig`, `PortalConfig`, `PortalSettings`), ví dụ adminservice bỏ 44 cạnh, phần lớn là `X → BizConfig`.

## Đọc kết quả

- Trên apollo, CIAO-adapted đúng ở cả ba mức service, module và class. Mũi tên bị bỏ chủ yếu là phụ thuộc vào cấu hình, có thể là chủ ý rút gọn.
- Chỗ hụt mới của bộ kiểm: tham chiếu bean qua chuỗi SpEL trong annotation.
- Giới hạn: n = 1; ghép nhãn bằng tên, khối gộp nhiều class chỉ lấy dòng đầu; chưa có người thứ hai kiểm.
