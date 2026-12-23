# Hướng dẫn gán nhãn cạnh MediaStore (48 cạnh, gán mù)

> Ngày: 2026-12-23. File cần điền: `pilot/gt/out/mediastore/labeling_sheet.csv` (cột `label(yes/no/unsure)`, `evidence(file:line)`, `note`).
> Mục đích: dựng GT **độc lập** với bộ kiểm `build_gt.py`, để chấm agent và bộ kiểm mà không tự chấm. Hướng dẫn này do agent soạn và cần nhóm duyệt trước khi dùng.

## 1. Giữ cho việc gán được "mù"

- **Không mở** `candidate_pool.json`, `gt_edges.json`, `report.txt`, thư mục `runs*/`, `proto-huong3/runs/`, `drift/`, và không chạy `build_gt.py` hay `verifier.py` trước khi gán xong. Các file đó cho biết cạnh nào do ai đề xuất và bộ kiểm nói gì.
- Chỉ đọc code: `artifacts/ardoco_code/MediaStore3/` (đọc bằng IDE, grep, mắt). Có thể đọc `Doku.pdf` để hiểu hệ thống, nhưng nhãn phải dựa trên code.
- Hai người gán độc lập, không trao đổi tới khi cả hai xong. Sau đó tính độ đồng thuận (Cohen's kappa trên yes/no, đếm riêng unsure) rồi mới bàn để chốt nhãn. Ghi cả nhãn trước và sau khi bàn.
- Thứ tự dòng trong sheet đã xáo trộn. Gán từng dòng độc lập, đừng suy từ dòng khác.

## 2. Component là gì (ánh xạ cố định)

Một file thuộc component theo tiền tố dài nhất trong gold standard ArDoCo (`artifacts/ardoco_benchmark/mediastore/goldstandards/goldstandard_sam_2016-code_2016.csv`, các dòng `Component: ...`). Tóm tắt (đường dẫn dưới `Implementation/`):

| Component | Code |
|---|---|
| AudioWatermarking | `mediastore.ejb.audiowatermarking/src/.../audiowatermarking/` (cả thư mục) |
| Cache | `mediastore.ejb.cache/ejbModule/.../cache/` (cả thư mục) |
| DB | `mediastore.ejb.mediaaccess/.../DbManager.java`, `mediastore.ejb.userdbadapter/.../DbManager.java`, `mediastore.basic/.../exceptions/DbException.java`, `.../exceptions/UserAlreadyExistsException.java` |
| Facade | `.../facade/FacadeImpl.java` |
| MediaAccess | `.../mediaaccess/MediaAccessImpl.java`, `.../mediaaccess/Audio.java` |
| MediaManagement | `.../mediamanagement/MediaManagementImpl.java` |
| Packaging | `.../packaging/PackagingImpl.java` |
| Reencoding | `.../reencoder/ReEncoderImpl.java` |
| TagWatermarking | `.../tagwatermarking/TagWatermarkingImpl.java` |
| UserDBAdapter | `.../userdbadapter/UserDBAdapterImpl.java`, `.../userdbadapter/User.java` |
| UserManagement | `mediastore.ejb.usermanagement/ejbModule/.../usermanagement/` (cả thư mục) |
| DownloadLoadBalancer, ParallelWatermarking, FileStorage | **không có code** trong ánh xạ |

File **không thuộc component nào**: `mediastore.web/`, `mediastore.basic/` (trừ hai exception ở trên; gồm cả `interfaces/`, `data/`, `config/Main.java`, `ejbconfig.xml`), các module `mediastore.ear.*`.

Nếu thấy ánh xạ này vô lý ở chỗ nào (ví dụ một file rõ ràng thuộc component khác), **vẫn gán theo ánh xạ**, rồi ghi vào `note` (tag `mapping_doubt`). Đừng tự đổi ánh xạ.

## 3. Định nghĩa "có cạnh A→B"

**R1 (chiều):** A→B nghĩa là **A gọi hoặc phụ thuộc B**: A là bên gọi/bên dùng, B là bên bị gọi/bên cung cấp. Không vẽ theo chiều dữ liệu chảy.

Gán `yes` khi code **main** (không phải test) của A có ít nhất một trong các bằng chứng sau trỏ tới B:
1. Gọi phương thức, tạo đối tượng, kế thừa, hoặc khai báo field/biến/tham số có kiểu do B khai báo.
2. Dùng một interface mà B cung cấp (B cài đặt interface đó), và wiring của hệ thống nối chỗ dùng đó tới B. Ở MediaStore, interface nằm trong `mediastore.basic/interfaces/` (không thuộc ai); việc nối "A cần interface X, do EJB của B cung cấp" nằm trong `ejbconfig.xml` (khối `<RequiredInterface>` / `<providingEJBName>`) và `config/Main.java` (`addRequiredInterface`). Gặp trường hợp này, ghi tag `via_interface`.
3. Chỉ có wiring trong file cấu hình nối A tới B, không thấy chỗ dùng trong code của A: gán `yes`, tag `wiring_only`, evidence trỏ vào dòng config.

Evidence: ghi **một** dòng mạnh nhất, ưu tiên dòng nằm trong code của A (dòng gọi hơn dòng import). Dạng `đường/dẫn/từ/repo/root:dòng`.

### Ví dụ "có" (lấy từ phần code không nằm trong sheet)
- `mediastore.web` không phải component trong ánh xạ, nhưng minh họa đúng mẫu: `mediastore.web/src/.../beans/LoginBean.java:53` gọi `WebBeanManager.initRequiredInterface("IFacade", IFacade.class).login(...)`, và `ejbconfig.xml:154-169` cùng `Main.java:113` (`webbean.addRequiredInterface(RIfacade)`) nối nhu cầu `IFacade` của webbean tới EJB facade. Nếu web là một component, cạnh Web→Facade là `yes` (`via_interface`). Đây là mẫu chung của MediaStore: các EJB gọi nhau qua interface + wiring.

## 4. Các trường hợp đặc biệt

| Trường hợp | Nhãn | Tag `note` |
|---|---|---|
| A **chỉ** import/bắt (catch/throws) một exception do B khai báo, không dùng gì khác của B | `no` | `exception_only` |
| Chỉ có tham chiếu từ B tới A (chiều ngược) | `no` | `reverse_only` |
| A hoặc B không có code (DownloadLoadBalancer, ParallelWatermarking, FileStorage) | `no` | `no_code` |
| A là DB (kho dữ liệu), dù code của DbManager có tham chiếu ra ngoài | `no` | `sink` |
| X→DB: code của X gọi `DbManager` hoặc thao tác JDBC/SQL thuộc DB | `yes` | (không cần) |
| Tham chiếu chỉ nằm trong code test (`src/test/`...) | `no` | `test_only` |
| Tham chiếu chỉ nằm trong comment hoặc code đã comment | `no` | `comment_only` |
| Chỉ dùng kiểu dữ liệu chung trong `mediastore.basic/data` (không thuộc ai) | không tạo cạnh tới ai | |
| Không chắc sau khoảng 10 phút | `unsure` | ghi lý do ngắn |

Giải thích:
- **R2 (kho dữ liệu):** với DB chỉ tính X→DB, không bao giờ DB→X.
- **Exception-only** bị gán `no` theo quy ước của hướng dẫn này: dùng một kiểu exception chưa được coi là phụ thuộc kiến trúc. Tag giữ lại để nhóm chấm lại được nếu sau này đổi quy ước (các quy ước R3-R8 vẫn đang chờ người dùng quyết định). Lưu ý: quy ước này **trùng** với quy ước của bộ kiểm, nên ở điểm này GT người và bộ kiểm giống nhau theo định nghĩa. Phần độc lập nằm ở việc người đọc code thật, không ở quy ước.
- **Component không có code:** nhãn `no` nghĩa là "không có cạnh trong code". Mô hình thiết kế (PCM, SAD) có thể vẽ cạnh đó; đó là chuyện khác, không gán ở đây.
- MediaStore hiện **không có code test** (không tìm thấy file Java trong thư mục test), nên tag `test_only` có lẽ không dùng tới. Vẫn giữ để dùng lại cho dự án khác.

### Ví dụ "không" (lấy từ phần code không nằm trong sheet)
- Exception-only: `mediastore.web/src/.../beans/RegisterBean.java:26` import `UserAlreadyExistsException` (file thuộc DB theo ánh xạ) và chỉ dùng nó ở `catch` dòng 91. Nếu web là component, cạnh Web→DB **chỉ dựa vào dòng này** sẽ là `no` (`exception_only`). Muốn `yes` phải có lời gọi thật tới code của DB.
- Sink: DB→Cache: `no` (`sink`), không cần đọc code.
- Không có code: DownloadLoadBalancer→Cache: `no` (`no_code`).
- File không thuộc ai: `config/Main.java` khai báo mọi EJB và wiring. Riêng việc một tên component xuất hiện trong `Main.java` không tạo cạnh; chỉ dòng `X.addRequiredInterface(RI...)` mới là wiring cho X (tag `wiring_only` nếu không có bằng chứng nào khác).

## 5. Quy trình gợi ý cho một dòng A→B
1. Mở các file của A theo bảng ở mục 2.
2. Grep trong các file đó: tên lớp của B, tên interface mà B cài đặt (xem `implements` trong file của B), tên biến giữ interface đó.
3. Nếu chỉ thấy qua interface, kiểm `ejbconfig.xml`: EJB của A có `RequiredInterface` trỏ `providingEJBName` là EJB của B không.
4. Nếu không thấy gì từ A tới B, thử chiều ngược để ghi tag `reverse_only` (không bắt buộc).
5. Điền `label`, `evidence`, `note`. Mỗi dòng nên mất khoảng 2-10 phút.

## 6. Sau khi gán
- Lưu bản của từng người riêng (ví dụ `labeling_sheet.<người>.csv`), không ghi đè sheet gốc.
- Ghi tổng thời gian gán, số `unsure`, và kappa trước khi bàn.
- Chỉ sau bước này mới đối chiếu với `gt_edges.json` của bộ kiểm và với output của agent.
