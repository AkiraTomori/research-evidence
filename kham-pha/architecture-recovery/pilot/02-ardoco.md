# Pilot B1/B2 trên ArDoCo (MediaStore, TeaStore), 2026-12-23

Trạng thái: **khám phá**, mỗi cấu hình chạy 1 lần. Đây không phải kết luận.

## Cách chạy

- **Code:** MediaStore3 `94c398f`, TeaStore `bdc4902`, đúng commit mà benchmark ghi. Đã bỏ thư mục `Model/` (chứa sẵn đáp án PCM) và mọi file `.md`. Code nằm ở `artifacts/ardoco_ws/`, không commit.
- **4 cấu hình mỗi dự án:** B1 (LLM trực tiếp) / B2 (tác tử đơn), mỗi loại chạy *chỉ code* và *code + SAD*. Model sonnet, chạy bằng subscription.
- **Ground truth quan hệ lấy từ PCM** ([scripts/pcm_gt.py](scripts/pcm_gt.py)): AssemblyConnector trong file `.system`, quan hệ A → B nghĩa là A cần interface do B cung cấp.
- **Ánh xạ tên deterministic** ([scripts/score_ardoco.py](scripts/score_ardoco.py)): component của LLM được gán cho component PCM chứa nhiều file evidence nhất, theo gold standard SAM↔code của ArDoCo. Không ánh xạ thủ công.
- Kết quả thô: [runs-ardoco/score-all.txt](runs-ardoco/score-all.txt), [runs-ardoco/mediastore/score-vs-ejbconfig.txt](runs-ardoco/mediastore/score-vs-ejbconfig.txt).

## Kết quả

| | Node P/R | Quan hệ so với PCM P/R | Quan hệ so với wiring trong code P/R | Evidence hợp lệ |
|---|---|---|---|---|
| MediaStore, cả 4 cấu hình | 1.00/0.71 | 0.67/0.55 | **1.00/1.00** | 100% |
| TeaStore, cả 4 cấu hình | 1.00/0.55 | **0.00/0.00** | 1.00/0.33 (so với GT verified dựng sau, [04](04-gt-kiem-chung.md)) | 100% |

Bốn cấu hình cho điểm cấu trúc **giống hệt nhau**. Thêm SAD không thay đổi sơ đồ; nó chỉ làm xuất hiện thêm `spec_conflicts`.

## Phát hiện chính: mô hình tham chiếu không khớp code ở mức quan hệ

**MediaStore.**
- Ba quan hệ bị chấm "sai" (`AudioWatermarking/Cache/TagWatermarking → MediaAccess`) đều có trong file cấu hình triển khai `mediastore.basic/ejbconfig.xml`.
- Ngược lại, chuỗi `MediaManagement → TagWatermarking → Reencoding` trong PCM **không có** trong cấu hình đó.
- Nếu chấm theo wiring trích deterministic từ `ejbconfig.xml` ([gt_ejbconfig.json](runs-ardoco/mediastore/gt_ejbconfig.json)) thì cả 4 cấu hình đạt P = R = 1.00.
- Bốn component PCM không ai phủ được (`DB`, `FileStorage`, `DownloadLoadBalancer`, `ParallelWatermarking`) không phải là module EJB riêng trong code. Hai cái cuối cũng không nằm trong cấu hình `ms_base` của PCM.

**TeaStore.**
- PCM vẽ Registry làm trung tâm (`WebUI → Registry → Persistence`…).
- Code thì cho thấy WebUI gọi thẳng `Service.PERSISTENCE` và `Service.RECOMMENDER` qua load balancer (ví dụ `webui/servlet/IndexServlet.java:56`), còn module Registry không gọi Persistence.
- LLM vẽ đúng theo code, nhưng bị chấm 0 so với PCM.

**Diễn giải (giả thuyết):** PCM là mô hình hiệu năng hoặc mô hình thiết kế (một cấu hình có thể có), không phải ảnh chụp của code. Có hai hệ quả:

1. **Không dùng được PCM của ArDoCo làm ground truth quan hệ** mà không kiểm chứng lại với code. Muốn đánh giá đề tài khách quan thì cần GT quan hệ có bằng chứng trong code.
2. Chính sự lệch "mô hình/tài liệu ↔ code ở mức quan hệ" là loại mâu thuẫn mà ArDoCo **chưa phát hiện** (chỉ làm mức phần tử, xem [A13](../wp01/01-ma-tran-tai-lieu.md)). Ở đây có 2 trường hợp thật, kiểm chứng được deterministic. Đây là ứng viên gap mạnh nhất tìm được đến giờ, củng cố cho G3.

## Kiểm tra mở rộng: BigBlueButton và TEAMMATES (chỉ đối chiếu PCM với code, không chạy LLM)

Hai dự án này không có file `.system`, nên quan hệ PCM được suy từ interface (A cần interface do B cung cấp). Code lấy bằng sparse checkout đúng commit của benchmark (TEAMMATES `b24519a`, BBB `8fa2507`).

**TEAMMATES** (Java). Phụ thuộc lấy deterministic từ câu `import` ([scripts/teammates_code_deps.py](scripts/teammates_code_deps.py), [kết quả](runs-ardoco/teammates/gt_code_imports.json)):
- 9/10 quan hệ PCM có import hỗ trợ. `E2E → UI` không có import: test E2E gọi UI qua trình duyệt/HTTP, tức là cạnh lúc chạy, không xác định được bằng phân tích tĩnh.
- Có **13 phụ thuộc trong code mà PCM không vẽ**. Đáng chú ý:
  - `Logic → UI`: `logic/api/TaskQueuer.java:16-17` import DTO của tầng UI. Đây là **vi phạm phân tầng thật**.
  - `UI → GAE Datastore`: chỉ import `DatastoreException` (`ui/servlets/WebApiServlet.java:11`), tức là phụ thuộc yếu.
  - Phần còn lại là Client/E2E/Test Driver dùng nhiều tầng, hợp lý với code tiện ích và code test.

**BigBlueButton** (đa ngôn ngữ, giao tiếp qua Redis). Kiểm từng cạnh bằng regex trong code của component nguồn ([scripts/bbb_edge_markers.py](scripts/bbb_edge_markers.py), [kết quả](runs-ardoco/bigbluebutton/edge_markers.json)). Đây là heuristic thô: hai lần bắt nhầm (`redistribute`, `successfully`) đã được sửa.
- 8/12 quan hệ PCM có dấu hiệu trong code. Một số dấu hiệu khá yếu, ví dụ chỉ là logger `io.lettuce` trong `logback.xml`.
- 4 quan hệ **không kiểm được**:
  - `WebRTC-SFU`, `kurento`: code không nằm trong repo (chỉ có file placeholder).
  - `Presentation Conversion → Redis PubSub`: chỉ đi gián tiếp qua `IBbbWebApiGWApp`.
  - `Recording Service → Redis DB`: thư mục mà gold standard ánh xạ (`bbb-recording-imex`) không dùng Redis.
- Quan hệ có trong code mà PCM không vẽ:
  - `HTML5 Client → WebRTC-SFU`: client mở websocket tới `SFU_URL` (`video-provider/service.js:239`).
  - `BBB web → Redis DB`: `bbb-redis-messaging.xml:31` dùng `RedisStorageService`.
  - (`Apps → FreeSWITCH` chỉ thấy đường dẫn trong config và comment, không tính là cạnh trực tiếp.)
- Gold standard ánh xạ `HTML5 Client` và `HTML5 Server` vào **cùng thư mục** `bigbluebutton-html5/`, và `FreeSWITCH` vào thư mục con của `FSESL`. Vì vậy ánh xạ component→code theo thư mục không tách được các cặp này.

### Tổng hợp 4 dự án

| Dự án | Quan hệ PCM có bằng chứng trong code | Quan hệ trong code mà PCM thiếu | Kiểu lệch |
|---|---|---|---|
| MediaStore | 6/11 | 3 | PCM mô tả một cấu hình triển khai khác code |
| TeaStore | **3/6** (*sửa 2026-12-23: trước ghi 0/6, sai*: `WebUI/Auth → Registry` có qua registryclient, `Recommender → SlopeOneRecommender` có trong `RecommenderSelector`; chỉ 3 quan hệ `Registry → X` không có) | 10+ (gọi thẳng `Service.X`, đăng ký Registry, kế thừa) | PCM vẽ Registry làm trung tâm, code gọi thẳng |
| TEAMMATES | 9/10 | 13 (1 vi phạm phân tầng, 1 yếu) | PCM là kiến trúc dự định; code có lối tắt |
| BigBlueButton | 8/12 (4 không kiểm được) | 2 | Thiếu kênh client↔SFU; một phần code nằm ngoài repo |

**Nhận định (giả thuyết):** cả 4 dự án đều lệch PCM↔code ở mức quan hệ, nhưng theo 4 kiểu khác nhau: cấu hình khác, trừu tượng hóa, vi phạm phân tầng, thiếu kênh. Hiện tượng này **không phải ngoại lệ**. Có hai hệ quả cho đề tài:
1. Mọi đánh giá "sơ đồ sinh ra so với mô hình tham chiếu" ở mức quan hệ đều phải xử lý chuyện tham chiếu có thể sai so với code.
2. Phân loại quan hệ thành "có bằng chứng trực tiếp / gián tiếp / lúc chạy / không có trong code" là việc làm deterministic được, và chưa thấy ai làm trên benchmark này.

Giới hạn: heuristic import và regex chưa được người thứ hai kiểm tra; n = 4 dự án.

## Điểm gãy khác

- **Điều kiện code + SAD không giúp gì cho cấu trúc.** `spec_conflicts` sinh ra (MediaStore: 1–8, TeaStore: 0–7) phần lớn là `unclear`. **Chưa có cách chấm khách quan**, vì gold standard UME/MME của ArDoCo ở mức phần tử và MME là mâu thuẫn nhân tạo.
- **B2 không khám phá sâu hơn B1:** 8–10 lượt, cho cùng kết quả.
- **TeaStore làm phẳng ra khoảng 890 KB mà B1 vẫn chạy được** (28–97 giây). Về sau, CIAO trên mall chạy được với 983K token Claude mỗi lượt, nên giới hạn thực tế qua CLI là khoảng 1M token.
- **Không có evidence nào trỏ sai file hay dòng**, đúng như pilot microSecEnD. Kiểm nội dung ở [04](04-gt-kiem-chung.md): B2-code MediaStore có 9/19 trích dẫn sai thành phần.

## Các việc tiếp theo đã làm

1. Dựng GT quan hệ từ code cho TeaStore và chấm lại: [04](04-gt-kiem-chung.md).
2. Kiểm BigBlueButton, TEAMMATES: cả 4 dự án đều lệch (mục trên).
3. Cho LLM tự phát hiện mâu thuẫn mức quan hệ khi đưa PCM và code: làm tốt, không gắn cờ nhầm ([03](03-phat-hien-lech.md)).
