# Đi sâu F3, F4, F5: chạy mỗi cấu hình 5 lần

Chạy ngày 2026-12-24 · $10.72 mới theo giá API (cộng $3.46 của các lần cũ được gộp) · Trạng thái: thăm dò

## Cách làm

- Mỗi cấu hình giữ nguyên đầu vào, prompt và runner đã đóng băng của thí nghiệm gốc. Chỉ chạy thêm cho đủ 5 lần, rồi gộp với lần cũ ([run_all.sh](run_all.sh)).
- Đóng băng script chấm trước khi chạy: [prereg_sha256.txt](prereg_sha256.txt). Không đặt ngưỡng; báo tỉ lệ qua các lần ([score.py](score.py)).

| | Thí nghiệm gốc | Cấu hình | Số lần |
|---|---|---|---|
| F3 | [bang-chung-ngoai-repo](../bang-chung-ngoai-repo/README.md) | 5 app × 2 điều kiện (có/không repo config) | 5 mỗi cấu hình, 50 lần |
| F4 | [kiem-so-do](../../luu-tru/architecture-recovery/pilot/kiem-so-do/README.md), [bon-cho-ho](../../luu-tru/architecture-recovery/pilot/kiem-so-do/bon-cho-ho/README.md) | Sơ đồ chủ repo apollo, mall × 2 prompt (gốc, dặn đọc build mặc định) | 5 mỗi cấu hình, 20 lần |
| F5 | [sinh-so-do-class](../sinh-so-do-class/README.md) | 4 package, chế độ sơ đồ cho tài liệu | 5 mỗi package, 20 lần |

## Kết quả

### F3: suy luận thay cho bằng chứng, lặp lại trên đúng một cạnh giả

| Điều kiện | Cạnh cần repo config được nói "có" | Trong đó trích file repo config | Cạnh giả bị nhận |
|---|---|---|---|
| Không có repo config | 59/65 | 0 | **4/75** |
| Có repo config | 60/65 | 35 | **0/75** |

- Cả 4 lần nhận sai đều là **cùng một cạnh**: `api_gateway->comments_webservice` (rohitghatol), 4/5 lần. Lý do vẫn là "gateway + Eureka tự tạo route cho mọi service". Khi có repo config, agent bác cạnh này 5/5 lần.
- Không có repo config, agent vẫn nói "có" cho 59/65 cạnh cần config mà **không trích được dòng nào làm bằng chứng trực tiếp**. Phần lớn là suy luận đúng, nhưng chính suy luận đó làm nhận sai cạnh giả.
- Đếm cạnh giả đã loại các cạnh có node `user` (lỗi ánh xạ node đã biết).

### F4: quan hệ có điều kiện theo profile/build không bao giờ được ghi "conditional"

| Quan hệ (nhãn: có điều kiện) | Prompt gốc (5 lần) | Prompt dặn đọc build mặc định (5 lần) |
|---|---|---|
| apollo `AdminService->ConfigService` (chỉ đúng ở chế độ Eureka; build mặc định dùng database discovery) | supported 3, not_supported 2 | not_supported 5 |
| mall `MallAdmin/MallPortal/MallSearch->Logstash` (cờ `logstash.enableInnerLog=false` mặc định) | conditional 15/15 | conditional 15/15 |

- Với quan hệ bật/tắt bằng **cờ cấu hình**, agent ghi đúng "conditional" 30/30 lần.
- Với quan hệ phụ thuộc **chế độ build/profile** (apollo), agent **không ghi "conditional" lần nào trong 10 lần**. Với prompt gốc, kết luận còn **đổi qua lại giữa các lần** (3 "có", 2 "không"): lần nói "có" dựa vào Eureka đang bật theo mặc định trong code; lần nói "không" thì tìm lời gọi HTTP và không thấy. Đây là quan hệ đầu tiên thấy kết luận không ổn định qua các lần chạy.
- Giới hạn: kiểu profile/build mới có **1 quan hệ**. Cần thêm quan hệ cùng kiểu mới nói được về tỉ lệ.

### F5: khoảng 6% quan hệ "theo khái niệm", lặp lại trên cùng quan hệ

| Package | Quan hệ không có tham chiếu trực tiếp, theo từng lần |
|---|---|
| apollo | 0/41 ở cả 5 lần |
| JabRef | 0/79, 0/84, 3/52, 7/78, 3/74 |
| maven `model.building` | 3/69, 7/64, 4/67, 1/49, 7/55 |
| maven `project` | 9/68, 6/73, 10/71, 7/58, 7/59 |
| **Tổng** | **74/1205 (6.1%)** |

- Một số quan hệ **lặp lại ≥ 3/5 lần**, ví dụ `ProjectUtils->MavenProject`, `ModelUtils->MavenProject`, `DefaultModelProcessor->ModelSource`, `UrlModelSource->ModelSource2`, `FieldEditors->FieldNameLabel`.
- **Kiểm tay 6 quan hệ lặp lại nhiều nhất:** file nguồn không nhắc tên class đích lần nào, kể cả trong comment. Đây là quan hệ agent tự thêm, có vẻ đoán theo tên class ("Utils của Project thì dùng MavenProject").
- Phụ thuộc repo: apollo không có, maven `project` cao nhất (khoảng 12%).

## Đọc kết quả thế nào

| | Lặp lại qua nhiều lần? | Mức độ | Cơ chế chặn có thể |
|---|---|---|---|
| F3 | Có, cùng một cạnh 4/5 lần | Nhận sai 4/75 cạnh giả khi thiếu repo config; 0/75 khi có | Tự tải repo config theo `config.server.git.uri`; trạng thái "không kiểm được" khi chỉ có suy luận |
| F4 | Có: 0/10 lần ghi "conditional" ở kiểu profile/build; kết luận đổi qua lại | 1 quan hệ (n nhỏ); kiểu cờ cấu hình thì đúng 30/30 | Trích profile/chế độ build trước, gắn điều kiện vào quan hệ |
| F5 | Có, cùng quan hệ ≥ 3/5 lần | 6.1% quan hệ của sơ đồ sinh ra | Kiểm từng quan hệ sau khi sinh (quét deterministic hoặc V0); 6/6 mẫu không có tham chiếu nào |

Cả ba đều là failure case **tái lập được, có hệ thống** (lặp lại trên cùng quan hệ), không phải nhiễu của một lần chạy.

## Giới hạn

- F3: 13 cạnh cần repo config, 15 cạnh giả có thể đếm mỗi lần; tất cả là app Spring Cloud cũ.
- F4: chỉ 4 quan hệ có điều kiện, trong đó 1 quan hệ kiểu profile/build.
- F5: kiểm "có tham chiếu" bằng tìm tên trong code; mới kiểm tay 6 quan hệ.
- Gộp lần cũ với lần mới: cùng đầu vào, prompt và phiên bản Claude Code (2.1.348), nhưng chạy ở hai thời điểm khác nhau trong cùng ngày.
