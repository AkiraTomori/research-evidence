# Pilot B1/B2 trên ArDoCo (MediaStore, TeaStore), 2026-12-23

Trạng thái: **khám phá**, mỗi cấu hình chạy 1 lần. Đây không phải kết luận.

## Cách chạy

- **Code:** MediaStore3 `94c398f`, TeaStore `bdc4902`, đúng commit mà benchmark ghi. Đã bỏ thư mục `Model/` (chứa sẵn đáp án PCM) và mọi file `.md`. Code nằm ở `artifacts/ardoco_ws/`, không commit.
- **4 cấu hình mỗi dự án:** B1 (LLM trực tiếp) / B2 (tác tử đơn), mỗi loại chạy *chỉ code* và *code + SAD*. Model sonnet, chạy bằng subscription.
- **Ground truth mũi tên lấy từ PCM** ([scripts/pcm_gt.py](scripts/pcm_gt.py)): AssemblyConnector trong file `.system`, mũi tên A → B nghĩa là A cần interface do B cung cấp.
- **Ánh xạ tên tất định** ([scripts/score_ardoco.py](scripts/score_ardoco.py)): component của LLM được gán cho component PCM chứa nhiều file evidence nhất, theo gold standard SAM↔code của ArDoCo. Không ánh xạ thủ công.
- Kết quả thô: [runs-ardoco/score-all.txt](runs-ardoco/score-all.txt), [runs-ardoco/mediastore/score-vs-ejbconfig.txt](runs-ardoco/mediastore/score-vs-ejbconfig.txt).

## Kết quả

| | Node P/R | Mũi tên so với PCM P/R | Mũi tên so với wiring trong code P/R | Evidence hợp lệ |
|---|---|---|---|---|
| MediaStore, cả 4 cấu hình | 1.00/0.71 | 0.67/0.55 | **1.00/1.00** | 100% |
| TeaStore, cả 4 cấu hình | 1.00/0.55 | **0.00/0.00** | (chưa dựng GT từ code) | 100% |

Bốn cấu hình cho điểm cấu trúc **giống hệt nhau**. Thêm SAD không thay đổi sơ đồ; nó chỉ làm xuất hiện thêm `spec_conflicts`.

## Phát hiện chính: mô hình tham chiếu không khớp code ở mức mũi tên

**MediaStore.**
- Ba mũi tên bị chấm "sai" (`AudioWatermarking/Cache/TagWatermarking → MediaAccess`) đều có trong file cấu hình triển khai `mediastore.basic/ejbconfig.xml`.
- Ngược lại, chuỗi `MediaManagement → TagWatermarking → Reencoding` trong PCM **không có** trong cấu hình đó.
- Nếu chấm theo wiring trích tất định từ `ejbconfig.xml` ([gt_ejbconfig.json](runs-ardoco/mediastore/gt_ejbconfig.json)) thì cả 4 cấu hình đạt P = R = 1.00.
- Bốn component PCM không ai phủ được (`DB`, `FileStorage`, `DownloadLoadBalancer`, `ParallelWatermarking`) không phải là module EJB riêng trong code. Hai cái cuối cũng không nằm trong cấu hình `ms_base` của PCM.

**TeaStore.**
- PCM vẽ Registry làm trung tâm (`WebUI → Registry → Persistence`…).
- Code thì cho thấy WebUI gọi thẳng `Service.PERSISTENCE` và `Service.RECOMMENDER` qua load balancer (ví dụ `webui/servlet/IndexServlet.java:56`), còn module Registry không gọi Persistence.
- LLM vẽ đúng theo code, nhưng bị chấm 0 so với PCM.

**Diễn giải (giả thuyết):** PCM là mô hình hiệu năng hoặc mô hình thiết kế (một cấu hình có thể có), không phải ảnh chụp của code. Có hai hệ quả:

1. **Không dùng được PCM của ArDoCo làm ground truth mũi tên** mà không kiểm chứng lại với code. Muốn đánh giá đề tài khách quan thì cần GT mũi tên có bằng chứng trong code.
2. Chính sự lệch "mô hình/tài liệu ↔ code ở mức quan hệ" là loại mâu thuẫn mà ArDoCo **chưa phát hiện** (chỉ làm mức phần tử, xem [A13](../01-ma-tran-tai-lieu.md)). Ở đây có 2 trường hợp thật, kiểm chứng được tất định. Đây là ứng viên gap mạnh nhất tìm được đến giờ, củng cố cho G3.

## Điểm gãy khác

- **Điều kiện code + SAD không giúp gì cho cấu trúc.** `spec_conflicts` sinh ra (MediaStore: 1–8, TeaStore: 0–7) phần lớn là `unclear`. **Chưa có cách chấm khách quan**, vì gold standard UME/MME của ArDoCo ở mức phần tử và MME là mâu thuẫn nhân tạo.
- **B2 không khám phá sâu hơn B1:** 8–10 lượt, cho cùng kết quả.
- **TeaStore làm phẳng ra khoảng 890 KB mà B1 vẫn chạy được** (28–97 giây). Có thể model có context lớn; chưa xác minh giới hạn context thực tế khi chạy qua CLI.
- **Không có evidence nào trỏ sai file hay dòng**, đúng như pilot microSecEnD. Nội dung evidence vẫn chưa được kiểm chứng.

## Việc tiếp theo nên làm (đề xuất)

1. Dựng GT mũi tên từ code cho TeaStore (`Service.X` trong mỗi module), rồi chấm lại.
2. Xem các dự án ArDoCo còn lại (BigBlueButton, TEAMMATES) có lệch PCM↔code tương tự không, để biết hiện tượng này phổ biến hay chỉ là ngoại lệ.
3. Thử xem LLM có tự phát hiện được mâu thuẫn mức quan hệ khi đưa cả PCM/SAD lẫn code vào không. Đây là cheap experiment cho G3.
