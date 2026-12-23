# WP02: Audit hệ thống và repository hiện có

[← Tóm tắt WP01](../00-tom-tat.md) · [Kế hoạch WP02 gốc](../wp01/04-cau-hoi-mo-va-ke-hoach-wp02.md)

| | |
|---|---|
| Ngày thực hiện | 2026-12-23 |
| Người thực hiện | Agent (Claude) |
| Ràng buộc | Người dùng **chưa duyệt ngân sách API** và việc tải TransArC (~50 GB) → chỉ chạy những gì không tốn API, chỉ tải gói nhỏ |
| Chi phí API đã dùng | **$0** |
| Bằng chứng thô | [bang-chung/](bang-chung/) (log, output, bảng kiểm tra) · Script: [scripts/](scripts/) · Artifact tải về: `artifacts/` (không commit, có trong `.gitignore`) |

## Kết luận nhanh

1. **Code2DFD chạy lại được trên cả 17 app** (CPU, mỗi app 1–10 giây). Đây là baseline static đầu tiên nhóm tái lập được, mức **một phần**: precision cạnh khớp với paper, nhưng recall cạnh (0.75) thấp hơn số paper báo cáo (0.84, đã đối chiếu PDF Table 5). *Cập nhật 2026-12-23: đã giải thích được, tái lập 314/27/61 so với paper 314/27/62 (repo config ngoài đổi, paper dùng bản clone piomin, GT callista thêm 10 cạnh logstash), xem [wp03/03](../wp03/03-code2dfd-fn-va-tai-lap.md).*
2. **microSecEnD dùng được làm ground truth, nhưng phải làm sạch trước.** Tên node không nhất quán giữa các file, có cạnh thiếu, có trace trỏ sai file, và không ghi commit SHA.
3. **Phát hiện ảnh hưởng tới novelty của G1:** replication package của Code2UML (cập nhật 2026-10-30) đã có **kiểm chứng tất định từng quan hệ trong class diagram** kèm evidence file:dòng. Vì vậy G1 phải thu hẹp lại (xem mục 6).
4. Chưa chạy được baseline LLM nào (CIAO, ArchView, Code2UML generation) vì chưa có ngân sách API. *Cập nhật sau WP02: đã chạy baseline LLM thăm dò bằng subscription, xem [pilot](../pilot/00-ket-qua-pilot.md). Ngày 2026-12-23 chạy được cả CIAO và Code2UML generation bằng subscription ([pilot/06](../pilot/06-artifact-subscription.md)).*

**Gate 2 (dataset và baseline tái lập được): GO** (người dùng xác nhận 2026-12-23; trước đó CONDITIONAL GO). Xem mục 7.

---

## 1. Câu hỏi nghiên cứu của WP02

| ID | Câu hỏi |
|---|---|
| RQ2.1 | Các artifact được nêu trong WP01 có tồn tại, tải được và đúng như paper mô tả không? |
| RQ2.2 | Artifact nào chạy lại được trên máy của nhóm, và tốn bao nhiêu? |
| RQ2.3 | Có ground truth nào ở mức kiến trúc, chấm tự động được, có evidence trong code không? Chất lượng ra sao? |
| RQ2.4 | Có điều gì trong artifact làm thay đổi đánh giá novelty ở WP01 không? |

## 2. Việc đã làm, chưa làm, bị chặn

| Việc | Trạng thái | Ghi chú |
|---|---|---|
| Kiểm tra metadata (dung lượng, license, ngày cập nhật) của 10 repo GitHub và 5 bản ghi Zenodo | ✅ | [clone-sha.txt](bang-chung/clone-sha.txt) |
| Tải 9 repo nhỏ + CIAO (Zenodo), ghi commit SHA | ✅ | |
| Audit microSecEnD: cấu trúc, tính nhất quán, evidence-location | ✅ | Mục 4 |
| Chạy Code2DFD trên 17 app, so với ground truth | ✅ | Mục 5 |
| Chạy baseline Config-Aware của ToCS (3 seed) | ✅ | Mục 3 |
| Đọc kỹ replication package Code2UML | ✅ | Mục 6 |
| Kiểm tra nội dung CIAO, ArchAgent benchmark, ArDoCo benchmark, SARIF, Code of Theseus | ✅ | Mục 3 |
| Chạy CIAO / Code2UML generation / ArchView | ✅ (2026-12-23) | CIAO, Code2UML và pipeline sinh của ArchView chạy bằng subscription, không cần API ([pilot/06](../pilot/06-artifact-subscription.md)) |
| Tải ArchView replication (820 MB) | ✅ (2026-12-23) | Người dùng cho tải; RQ1 tái hiện được ([pilot/01](../pilot/01-archview.md)) |
| Tải và chạy TransArC (~50 GB) | ⏸ Hoãn | Người dùng: "từ từ" (2026-12-23) |
| R2ABench (figshare) | ✅ (2026-12-23) | Agent bị chặn (403); người dùng tải tay. Thống kê tái lập được ([pilot/06 §4](../pilot/06-artifact-subscription.md#5-r2abench)) |
| Docker | ✅ | Ban đầu daemon tắt nên dùng venv; sau khi người dùng bật Docker, đã chạy lại Code2DFD bằng môi trường ghim: kết quả giống hệt (mục 5) |

## 3. Bảng audit artifact

| Artifact | Tồn tại? | License | Chạy được? | Ground truth chấm tự động? | Ghi chú quan trọng |
|---|---|---|---|---|---|
| **Code2DFD** (tool) | ✅ commit `c65b4a0` | Apache-2.0 (file LICENSE; GitHub ghi NOASSERTION) | ✅ **Có**, sau khi cài thêm `ruamel.yaml`, `six`, `httplib2`, vốn **thiếu trong requirements.txt** | — | Python 3.14 + thư viện mới hơn bản ghim; có SyntaxWarning nhưng chạy đúng |
| **microSecEnD** (dataset) | ✅ commit `63653e0` | Apache-2.0 | — | ✅ Có, sau khi làm sạch | 17 app, 182 node, 374 cạnh; xem mục 4 |
| **Code2UML** (replication) | ✅ commit `fac9fa8` | **Không có license** | Phần đánh giá lại: có thể (không gọi model). Phần sinh sơ đồ: cần Claude qua AWS Bedrock (tốn tiền) | ⚠️ Có "deterministic reference diagrams" cho class diagram | 917 file PlantUML sinh sẵn, **commit được ghim** cho 12 repo; có audit quan hệ (mục 6) |
| **CIAO** | ✅ Zenodo, sha256 `3d3d99c6…` | CC-BY-4.0 | Cần OpenAI API + Repomix | ❌ Không | 22 tài liệu sinh sẵn **chỉ có ảnh sơ đồ, không có mã PlantUML** → muốn trích cạnh phải chạy lại |
| **ArchView** | ✅ Zenodo 18772573 | CC-BY-4.0 | Chưa thử | ? | File zip 820 MB. *Đã tải 2026-12-23, xem [pilot/01-archview](../pilot/01-archview.md)* |
| **ArchAgent** benchmark | ✅ commit `288ed94` | CC0-1.0 | — | ❌ Không | Ground truth chỉ là **ảnh và PDF**, không ghi commit → không chấm tự động được. Supplement chỉ có 4 prompt, không có code |
| **ToCS** | ✅ commit `e617928` | MIT | ✅ Có, nhưng `pip install -e .` **bị lỗi**; phải cài thủ công | ✅ Có (theo cấu trúc generator) | Config-Aware F1 trung bình 0.615 so với 0.577 trong paper → tái lập **gần đúng** |
| **ArDoCo benchmark** | ✅ commit `e60ddb2` | MIT | — | ✅ Có (SAD↔SAM↔code) | Có gold standard **UME** (thành phần có trong model nhưng không có trong tài liệu): đúng loại mâu thuẫn mà G3 nhắm tới |
| **SARIF** | ✅ repo ẩn danh vẫn còn, commit `4d28be2` | **Không có license** | Chưa thử | ✅ Có (9 hệ thống) | Thực tế nặng 1.5 GB (GitHub báo 286 MB) *2026-12-23: binary demo (LFS) chạy được trong Docker Ubuntu 22.04, tất định nhưng không trùng kết quả công bố (17 vs 15 cụm); output không có mũi tên ([pilot/06 §6](../pilot/06-artifact-subscription.md#6-sarif))* |
| **SemRef** | ⚠️ | CC-BY-4.0 | ❌ | ❌ | **Bản ghi Zenodo 16150876 chỉ có một file placeholder 0 MB** → artifact chưa thực sự công bố |
| **Code of Theseus** | ✅ commit `d6ed1be` | MIT | Chưa thử (cần LLM) | ❌ (dùng LLM judge) | Dùng static analysis (Arcan) để dựng dependency graph *2026-12-23: chạy được (Arcan trong Docker + sinh C4 qua proxy). MediaStore P 0.50 / R 0.46 vì đồ thị tĩnh không có wiring `ejbconfig`; TeaStore P/R 1.00 ([pilot/06 §7](../pilot/06-artifact-subscription.md#7-code-of-theseus))* |
| **TransArC** | ✅ (đã kiểm tra trong WP01) | MIT | Chưa thử | ✅ | ~50 GB, chờ duyệt |

## 4. Audit chất lượng ground truth microSecEnD

Script: [audit_microsecend.py](scripts/audit_microsecend.py), [compare_dfd_trace.py](scripts/compare_dfd_trace.py), [validate_trace_locations.py](scripts/validate_trace_locations.py).

### 4.1. Tính nhất quán giữa các file

| Vấn đề | Số liệu | Bằng chứng |
|---|---|---|
| File traceability **không phải JSON hợp lệ** (dấu phẩy thừa) | 2/17 file | [microsecend-audit.txt](bang-chung/microsecend-audit.txt) |
| **Tên node khác nhau giữa DFD và trace** (`api-gateway` và `api_gateway`, khác hoa/thường) | Gần như mọi app; nếu không chuẩn hóa thì 339/397 cạnh trace "không khớp" | [microsecend-dfd-vs-trace.txt](bang-chung/microsecend-dfd-vs-trace.txt) |
| Sau khi chuẩn hóa tên: cạnh trong trace nhưng **không có trong DFD JSON** | 39/397, phần lớn là cạnh trả về `X -> user` | như trên |
| Cạnh trong DFD nhưng **không có trace** | 16/374 | như trên |
| Lỗi chính tả tên node trong trace | Ví dụ `product_servive`, `admin_dashboarrd`, `account_server` | như trên |
| Cạnh tự trỏ | `gateway_server -> gateway_server` | như trên |

### 4.2. Evidence-location: trace có trỏ đúng chỗ không?

Commit gốc của ground truth **không được công bố** (chỉ biết một commit cho apssouza22, ghi trong `config.ini` của Code2DFD). Mình lấy commit cuối cùng trước thời điểm `pushed_at` trong dataset làm "snapshot". Với apssouza22, cách này lệch 1 commit so với commit thật → **số liệu dưới đây có sai số nhỏ**.

| Trạng thái trace cạnh ở commit snapshot | Số lượng (/397) |
|---|---|
| Không phải URL (`implicit`, `implicit for weavescope`) | 51 |
| **Vị trí hợp lệ** (file có, dòng có, không rỗng) | 260 |
| File không tồn tại | 57 |
| Cột (span) vượt quá độ dài dòng | 18 |
| Số dòng vượt quá độ dài file | 6 |
| Dòng rỗng | 5 |

Nguyên nhân của 57 trường hợp "file không tồn tại" ([bảng chi tiết](bang-chung/microsecend-edge-trace-validation.tsv)):
- URL **chỉ ghi tên file, thiếu thư mục** (ví dụ `OrderKafkaListener.java`, trong khi repo có 2 file trùng tên ở 2 service khác nhau).
- File cấu hình **nằm ngoài repo** (có lẽ trong repo Spring Cloud Config riêng), ví dụ `api-gateway.yml`.
- Tên file kiểu bản sao của macOS: `pom 2.xml`, `NotificationServiceApplication 2.java`.
- 19 URL có đường dẫn bị lặp tên nhánh (`master/master/...`); script đã tự sửa các trường hợp này.

Ngoài ra, **84% trace trỏ theo tên nhánh** (`blob/master/...`) thay vì commit SHA; 5/17 app đã có commit mới sau snapshot. Vì vậy link trên GitHub có thể đã trỏ tới nội dung khác.

### 4.3. Evidence thường là **gián tiếp**

Trong 260 trace có vị trí hợp lệ, chỉ 86 dòng nhắc tới tên service ở đầu kia của cạnh ([kết quả](bang-chung/microsecend-edge-trace-content-heuristic.txt)). Xem mẫu ngẫu nhiên thì thấy phần lớn các dòng còn lại **vẫn là bằng chứng đúng, nhưng gián tiếp**:

| Loại bằng chứng | Ví dụ thực tế |
|---|---|
| Annotation của framework | `import org.springframework.cloud.client.discovery.EnableDiscoveryClient;` → cạnh `order -> eureka` |
| Dependency trong build | `<artifactId>spring-cloud-starter-netflix-eureka-client</artifactId>` → cạnh tới discovery server |
| Địa chỉ trong config | `defaultZone: http://localhost:8888/eureka/`, `uri: http://192.168.59.103:8888` |
| Tên logic | `serviceId: service-a` |
| Lời gọi HTTP | `restTemplate.getForObject(` |

**Ý nghĩa:** muốn kiểm chứng cạnh kiến trúc thì phải hiểu quy ước của framework (Spring Cloud, Eureka, Zuul, docker-compose). Khớp tên hay khớp import thôi là không đủ. Đây chính là chiều sâu kỹ thuật của G1.

## 5. Tái lập Code2DFD trên 17 app

Script: [run_code2dfd_all.sh](scripts/run_code2dfd_all.sh), [compare_code2dfd_gt.py](scripts/compare_code2dfd_gt.py). Log: [code2dfd-run-log.tsv](bang-chung/code2dfd-run-log.tsv). Output: [code2dfd-output/](bang-chung/code2dfd-output/).

| Cấu hình | Node P / R / F1 | Edge P / R / F1 | Edge TP / FP / FN |
|---|---|---|---|
| GT = DFD JSON | 0.977 / 0.951 / 0.964 | 0.887 / 0.757 / 0.817 | 283 / 36 / 91 |
| GT = DFD JSON ∪ cạnh trong trace | 0.977 / 0.951 / 0.964 | **0.975** / 0.753 / 0.850 | 311 / 8 / 102 |
| Paper, chỉ information flow (Table 5, đã đối chiếu PDF): cả 17 app 0.92/0.84; validation set 0.96/0.84 | — | 0.92 / 0.84 | — |
| **Tool bản 2023** (commit `fdd526b`, ngay sau paper), GT = DFD JSON | 0.973 / 0.973 / 0.973 | 0.877 / 0.778 / 0.824 | 291 / 41 / 83 |
| **Tool bản 2023**, GT = DFD JSON ∪ trace | 0.973 / 0.973 / 0.973 | 0.973 / 0.782 / 0.867 | 323 / 9 / 90 |

Thời gian chạy: 1.1–10.3 giây mỗi app, tổng khoảng 1 phút, chỉ dùng CPU.

**Đọc kết quả:**
- Phần lớn "false positive" khi dùng GT = DFD JSON thật ra là các cạnh `X -> user`, vốn **thiếu trong DFD JSON** nhưng có trong trace và trong file .txt. Đây là lỗi của ground truth, không phải của tool.
- **Điểm yếu thật của tool static là recall:** bỏ sót khoảng 25% cạnh. FN tập trung ở vài app: callistaenterprise (24), anilallewar (12), apssouza22 (12), rohitghatol (10). Nguyên nhân sẽ phân tích ở WP05–WP06.
- **Đã loại trừ nguyên nhân môi trường (kiểm tra bổ sung bằng Docker, 2026-12-23):** chạy lại trong container `python:3.10-slim` (Python 3.10.22) với đúng các phiên bản ghim trong `requirements.txt` (Flask 2.1.2, PyYAML 6.0, lxml 5.3.0, PyDriller 2.6), cộng 3 gói còn thiếu. Kết quả **giống hệt từng cạnh trên cả 17/17 app** ([diff](bang-chung/code2dfd-venv-vs-docker-diff.txt), [điểm](bang-chung/code2dfd-docker-vs-gt.txt), [môi trường](bang-chung/moi-truong-docker-pip-freeze.txt), [script](scripts/run_code2dfd_docker.sh)). Code2DFD là công cụ tất định, không phụ thuộc môi trường.
- Recall thấp hơn paper còn có thể do: (a) khác commit của app, (b) ground truth được sửa sau paper, (c) **phiên bản tool**: repo được cập nhật tới 2024-10, sau khi paper đăng (2023), (d) khác cách tính (paper tính trên tập validation 10 app). **Chưa xác định được.** *Cập nhật 2026-12-23: không phải (b) chính hay (d); nguyên nhân là môi trường trôi: repo config ngoài ở HEAD, bản clone piomin, cạnh logstash của callista ([wp03/03](../wp03/03-code2dfd-fn-va-tai-lap.md)).* 
- **Đã kiểm tra (c), phiên bản tool:** chạy bản `fdd526b` (2023-06-07, commit có trích dẫn paper) trong Docker, trên cùng mã nguồn ở commit snapshot. Recall cạnh **cao hơn 2–3 điểm** (0.778 so với 0.757), recall node 0.973 so với 0.951. Nghĩa là các bản sửa sau này của tool **làm giảm nhẹ** kết quả, ví dụ fernandoabcampos 20→17 TP, mdeket 16→14. Nhưng vẫn thấp hơn ~0.84 của paper → phiên bản tool chỉ giải thích **một phần nhỏ**. Bản 2023 cần tự tạo thư mục `output/*` thì mới chạy được (git không lưu thư mục rỗng). Bằng chứng: [điểm](bang-chung/code2dfd-v2023-vs-gt.txt), [output](bang-chung/code2dfd-v2023-output/), [môi trường](bang-chung/moi-truong-v2023-pip-freeze.txt), [script](scripts/run_code2dfd_v2023_docker.sh), [so sánh](scripts/compare_code2dfd_v2023_gt.py).
- Nguyên nhân còn lại có thể: (a) commit app khác với commit dựng GT, (b) GT được sửa sau paper, (d) paper chỉ tính trên 10 app validation. **Khuyến nghị dùng bản 2023 làm baseline chính** vì đó là phiên bản được đánh giá trong paper.

## 6. Phát hiện về novelty: Code2UML đã kiểm chứng quan hệ trong class diagram

Nguồn: `release/audits/` trong [uml-study-data](https://github.com/alingabriel743/uml-study-data) (commit `fac9fa8`, cập nhật 2026-10-30). Theo ghi chú trong file, phần này được làm để trả lời "Reviewer 3". **Paper v1 trên arXiv chưa có nội dung này.**

| Nội dung | Chi tiết |
|---|---|
| Họ làm gì | Với mỗi cạnh trong class diagram do LLM sinh, đối chiếu với source ở commit được ghim, ghi evidence file:dòng (`audit_relations.py`, `adjudicate_relations.py`) |
| Cạnh kế thừa (inheritance) | 999/1,106 kiểm được (90.3%); sau khi phân xử lại: **97.7%** đúng |
| Cạnh liên kết (association) | Chỉ **21.5%** cạnh kiểm được là xác nhận được (Java 36.6%, PHP 1.5%). **Chưa phân xử**; họ tự ghi rằng bảng symbol dựng bằng regex có lỗi, nên "not_found" chưa chắc là cạnh sai |
| Họ tự loại khỏi phạm vi | Association trong JS/Python; nội dung behavior/flow của **sequence, activity, use-case và architecture diagram** |
| Kiểm tra bởi người | Chưa có; file spot-check cho người còn đang chờ |

**Hệ quả cho G1:**
- "Kiểm chứng quan hệ kế thừa trong class diagram bằng static analysis" **đã có người làm**. Không thể nhận là đóng góp mới.
- Còn mở, và có bằng chứng cụ thể:
  - **G1a: quan hệ mức kiến trúc giữa các service** (REST, message broker, service discovery, config). Code2UML loại khỏi phạm vi; microSecEnD có ground truth.
  - **G1b: quan hệ association/dependency.** 78.5% cạnh không xác nhận được và chưa ai biết là do LLM bịa hay do bộ kiểm tra yếu. Kiểm tra được mà **không tốn API**, vì sơ đồ sinh sẵn và commit đã được ghim. Rủi ro: rất gần với việc nhóm Code2UML đang sửa bài.

## 7. Gate 2: CONDITIONAL GO

> Gate 2: *Relevant datasets and baselines are reproducible.*

| Tiêu chí | Kết quả |
|---|---|
| Có ít nhất một dataset dùng được | ✅ microSecEnD (cần làm sạch); ArDoCo benchmark (*cập nhật: đã dùng, có GT mũi tên kiểm chứng cho 3 dự án, [pilot/04](../pilot/04-gt-kiem-chung.md)*) |
| Có ít nhất một baseline static tái lập được | ✅ Code2DFD (một phần) |
| Có ít nhất một baseline LLM tái lập được | ❌ **Chưa**: cần ngân sách API. *Cập nhật 2026-12-23: ✅ B1/B2 ([pilot](../pilot/00-ket-qua-pilot.md)), CIAO và Code2UML generation chạy bằng subscription ([pilot/06](../pilot/06-artifact-subscription.md))* |
| Tiêu chí hoàn thành của WP02: ≥ 5 artifact có kết luận | ✅ 12 artifact |
| Tiêu chí hoàn thành: ≥ 1 cặp (hệ thống LLM, ground truth có truy vết) chạy từ đầu đến cuối | ❌ **Chưa đạt**. *Cập nhật 2026-12-23: ✅ B1/B2/CIAO trên GT verified MediaStore, TeaStore ([pilot/04](../pilot/04-gt-kiem-chung.md), [pilot/06](../pilot/06-artifact-subscription.md)); B2 trên JabRef ([pilot/05](../pilot/05-jabref-kiem-mu.md))* |

**Lý do không phải GO:** chưa chạy được hệ thống LLM nào, nên chưa thấy được failure mà G1 giả định. **Lý do không phải NO-GO:** dataset và baseline static dùng được, chi phí để chạy một baseline LLM là nhỏ.

**Cập nhật 2026-12-23:** theo bằng chứng mới, cả hai tiêu chí còn thiếu đã đạt. **Người dùng xác nhận Gate 2 GO (2026-12-23).** Các việc chưa làm được ghi thành giới hạn: chưa có người thứ hai kiểm các mẫu agent tự đọc; CIAO/ArchView chạy bằng Sonnet thay model của paper; SARIF lệch kết quả công bố; TransArC hoãn.

## 8. Giới hạn

- Commit gốc của ground truth microSecEnD chưa biết chắc; dùng commit snapshot theo `pushed_at`.
- ~~Code2DFD chạy với thư viện mới hơn bản ghim~~ → đã kiểm tra lại bằng môi trường ghim trong Docker, kết quả giống hệt.
- Heuristic "dòng có nhắc tên service" chỉ là sàng lọc thô; mẫu 12 dòng do mình đọc, **chưa có người thứ hai kiểm tra**.
- Số liệu audit của Code2UML lấy từ file JSON của họ; mình **chưa chạy lại** script của họ. *Cập nhật 2026-12-23: script gốc không chạy được (thiếu module `independent_verification`); đã kiểm lại trực tiếp trên mã nguồn, xem [pilot/06](../pilot/06-artifact-subscription.md).*

## 9. Đề xuất cho bước tiếp theo

*Agent đề xuất, người dùng chưa phê duyệt.*

| # | Việc | WP | Chi phí |
|---|---|---|---|
| 1 | Làm sạch microSecEnD: chuẩn hóa tên, gộp cạnh DFD ∪ trace, ghi danh sách sửa đổi; chọn tập con app có commit rõ ràng | WP03 | CPU, khoảng 1 ngày người |
| 2 | **Chạy CIAO trên 3–5 app microSecEnD**, trích cạnh, so với GT đã làm sạch và với Code2DFD. Đây là cheap experiment quyết định của G1a | WP04 | **Khoảng $5–15 API** (CIAO trung bình $1.19/repo cho repo lớn hơn) |
| 3 | Chạy lại script audit của Code2UML; lấy một mẫu cạnh association "not_found" và kiểm tra bằng cách đọc code (2 người độc lập) để biết tỉ lệ thật | WP05 (G1b) | Không tốn API. *2026-12-23: script gốc không chạy được (thiếu module); kiểm lại cả 4 corpus (697 cạnh): 438 (63%, cận dưới) có dùng trong code; chưa có người thứ hai ([pilot/06 §3](../pilot/06-artifact-subscription.md#4-kiểm-lại-cạnh-not_found-trong-audit-của-code2uml))* |
| 4 | Phân loại nguyên nhân 91–102 cạnh Code2DFD bỏ sót | WP05–WP06 | CPU. *2026-12-23: xong; 33/102 có bằng chứng ở repo config riêng, 24 là giới hạn GT, 35 là điểm gãy thật của static analysis ([wp03/03](../wp03/03-code2dfd-fn-va-tai-lap.md))* |
| 5 | Tìm xem nhóm Code2UML đã đăng bản sửa (v2) chưa | WP01 bổ sung | Nhỏ. *2026-12-23: arXiv vẫn chỉ có v1 (23/05/2026); nội dung sửa chỉ có trong gói replication* |

### Cần người dùng quyết định

1. **Ngân sách API cho WP04.** Đề xuất: tối đa $20 để chạy CIAO trên 3–5 app. Không có khoản này thì G1a không kiểm chứng được.
2. Ưu tiên **G1a** (kiến trúc giữa các service; rủi ro trùng lặp thấp hơn, cần API) hay **G1b** (association trong class diagram; không tốn API, nhưng rất gần Code2UML)? Có thể làm song song.
3. Có cho tải ArchView (820 MB) không?
