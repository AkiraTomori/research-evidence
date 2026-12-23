# Quy trình tìm và chọn đề tài (Topic Discovery Framework)

[← Về trang chính](../RESEARCH_CONTEXT.md)

> **Nguồn:** Training của giảng viên, [Training lúc bắt đầu đồ án / khóa luận](https://app.notion.com/p/tdquang7/Training-l-c-b-t-u-n-kh-a-lu-n-4238139672a080aca969fd05a0176cab), các trang con *"Cách tìm đề tài đồ án / khóa luận khi chưa biết gì"* và *"Các gợi ý bắt đầu đồ án / khóa luận"*. Truy cập 2026-12-11.
> File này là **khung làm việc** lấy từ training, không phải quyết định của nhóm. Quyết định của nhóm nằm ở [01](../01-boi-canh-va-uu-tien.md) và [07](../07-nhat-ky-quyet-dinh.md).

## Tư tưởng chung

- Không cần tìm "đề tài hoàn hảo" hay "vấn đề nghiên cứu lớn" ngay từ đầu. Mục tiêu: **vùng quan tâm → vài ý tưởng → kiểm tra nhanh → một đề tài đủ tốt và làm được**.
- Khóa luận **không bắt đầu từ số 0**: bắt đầu từ một paper hoặc ứng dụng tương tự đã có, rồi **cải tiến / áp dụng / mở rộng**.
- Câu hỏi khởi đầu không phải *"Nên làm đề tài gì?"* mà là *"Mình quan tâm đến những vấn đề nào và muốn tìm hiểu thêm?"*. Ví dụ, thích AI thì đừng quyết ngay "làm chatbot AI"; hãy mở rộng thành nhiều hướng (AI hỗ trợ học tập, Computer Vision, AI Agent, RAG, nhận diện tiếng Việt, AI cho doanh nghiệp Việt Nam…) để có **bản đồ các khả năng**.
- Khóa luận là **một chuyến đi, không phải một cú đoán**: không cần biết điểm cuối từ ngày đầu, chỉ cần biết bước tiếp theo đáng đi là gì.
- Không biến việc chọn đề tài thành cuộc thi với người khác. Mục tiêu là một vấn đề **đủ tò mò để theo đuổi, đủ khả năng để giải quyết, đủ thời gian để hoàn thành và đủ nghiêm túc để học được điều gì đó**.

## Quy trình

```text
MAP → SHORTLIST → PROBE → COMPARE → COMMIT → BUILD → ADAPT
```

| Bước | Việc cần làm |
|---|---|
| 🗺️ **MAP** | Hiểu lĩnh vực, liệt kê nhiều khả năng (Lookahead Table). |
| 🔎 **SHORTLIST** | Chọn 3–5 hướng đáng quan tâm. |
| 🧪 **PROBE** | Thử nghiệm nhỏ, đọc một số tài liệu, trao đổi với người dùng/giảng viên. |
| ⚖️ **COMPARE** | So sánh giá trị, tính mới, khả thi, dữ liệu, khả năng đánh giá. |
| 🎯 **COMMIT** | Chọn một hướng. |
| 🔨 **BUILD** | Làm prototype, experiment và viết khóa luận. |
| 🔄 **ADAPT** | Nếu bằng chứng cho thấy giả định ban đầu sai, điều chỉnh đề tài. |

Phiên bản ngắn: **Khám phá → Thu hẹp → Thử nhỏ → So sánh → Chọn → Làm**.

### Phễu thu hẹp

```text
~10 lĩnh vực quan tâm → 5 hướng đáng tìm hiểu → 3 ý tưởng cụ thể → 1–2 ý tưởng làm thử → 1 đề tài
```

Tránh kiểu *100 ý tưởng → chọn đại 1 → làm 4 tháng*. Phễu giúp phát hiện ý tưởng không ổn sau vài ngày/tuần thay vì sau vài tháng.

## Bước 1 — MAP: Lookahead Table

Chọn 5–10 hướng thú vị và chấm sơ bộ (thang 1–5, không cần chính xác):

| Hướng | Có ích? | Có mới? | Có làm được? | Có dữ liệu? | Mình hiểu đến đâu? |
|---|---|---|---|---|---|
| *Ví dụ trong training:* AI học tập | 4 | 3 | 5 | 5 | 3 |
| RAG | 4 | 2 | 5 | 5 | 4 |
| AI Agent | 5 | 5 | 3 | 3 | 1 |

- Bảng chỉ để thấy *"có những con đường nào trước mặt"*.
- Cột **"Mình hiểu đến đâu?"** đặc biệt quan trọng. Điểm thấp **không** có nghĩa đề tài xấu, chỉ có nghĩa chưa biết đủ để đánh giá.

## Bước 2 — PROBE: năm câu hỏi cho mỗi ý tưởng

Trước khi cam kết, mỗi ý tưởng phải trả lời được năm câu. Ghi lại bằng [mẫu thẻ ý tưởng](mau/the-y-tuong.md).

| # | Mục | Câu hỏi | Gợi ý |
|---|---|---|---|
| ① | **Problem** (vấn đề) | Chính xác muốn giải quyết vấn đề nào? | Không viết "Xây dựng hệ thống AI thông minh". Viết cụ thể, ví dụ "Sinh viên gặp khó khăn khi tìm tài liệu phù hợp cho một chủ đề cụ thể". |
| ② | **Existing Work** (công trình đã có) | Người khác đã giải quyết đến đâu? | Google Scholar, arXiv, GitHub, khóa luận trước, sản phẩm hiện có. Không cần đọc 50 paper. |
| ③ | **Research Gap** (khoảng trống) | Còn thiếu gì? | Xem danh sách dạng gap bên dưới. Gap nhỏ nhưng rõ là đủ. |
| ④ | **Cheap Experiment** (thử nghiệm rẻ) | Có kiểm tra được trong **1–2 tuần** thay vì 3 tháng không? | Xem danh sách bên dưới. |
| ⑤ | **Kill Criterion** (tiêu chí loại bỏ) | Điều gì xảy ra thì bỏ hướng này? | Đặt **trước** khi làm. |

**Các dạng gap thường gặp:** tính năng còn thiếu; dữ liệu chưa được khai thác; cách tiếp cận hiện tại chưa tốt; chưa áp dụng cho bối cảnh Việt Nam; chưa có so sánh giữa các phương pháp; hệ thống hiện tại khó dùng; một limitation mà nghiên cứu trước đã tự chỉ ra.

**Các dạng cheap experiment:** làm prototype nhỏ; dùng dataset có sẵn; thử một model; dựng một baseline; phỏng vấn 5–10 người dùng; tái hiện một phương pháp từ paper; so sánh hai cách tiếp cận.

Nếu thử nhỏ mà thấy *không có dữ liệu*, *kết quả quá tệ* hoặc *vấn đề không thực sự tồn tại*, đó là **kết quả tốt**: tiết kiệm được nhiều tháng.

**Ví dụ kill criterion:**

- Sau 2 tuần không thu thập được dữ liệu đủ tốt → đổi hướng.
- Baseline đã giải quyết vấn đề gần như hoàn hảo → tìm góc khác.
- Yêu cầu compute vượt khả năng → thu nhỏ bài toán.

Biết bỏ một ý tưởng không tốt cũng là một kỹ năng nghiên cứu.

## Bước 3 — COMPARE: năm tiêu chí

| Tiêu chí | Câu hỏi |
|---|---|
| 🎯 **Problem** | Có vấn đề thật không? |
| 💡 **Value** | Giải quyết được thì có ích gì? |
| 🔬 **Technical Depth** | Có đủ chiều sâu kỹ thuật để thành khóa luận không? |
| 🛠️ **Feasibility** | Với thời gian, kỹ năng, dữ liệu và máy tính hiện có, làm được không? |
| 📏 **Evaluation** | Cuối cùng chứng minh giải pháp tốt hơn hoặc hữu ích hơn bằng cách nào? |

**Evaluation là tiêu chí sinh viên hay bỏ quên.** Ý tưởng hay mà không biết đo thành công/thất bại bằng gì thì khó thành khóa luận tốt. Chi tiết về evaluation ở [05](05-danh-gia-khoa-luan.md).

Thang điểm và trọng số chính thức của nhóm: `TBD`.

### Đề tài tốt không cần "độc nhất vô nhị"

Một đề tài tốt cần: vấn đề đủ rõ, có giá trị, làm được, có cách đánh giá, phù hợp thời gian và năng lực. Không bắt buộc "chưa ai trên thế giới làm". Các dạng đóng góp chấp nhận được:

- Áp dụng một phương pháp tốt vào một bài toán cụ thể.
- Cải thiện một phần của hệ thống hiện có.
- So sánh các phương pháp một cách có hệ thống.
- Xây dựng sản phẩm và đánh giá bằng dữ liệu thực tế.
- Giải quyết một vấn đề cụ thể của người dùng Việt Nam.

## Bước 4 — COMMIT: so sánh 2–3 ứng viên

Khi còn 2–3 ứng viên, lập bảng (ví dụ trong training):

| Tiêu chí | Đề tài A | Đề tài B | Đề tài C |
|---|---|---|---|
| Có hứng thú | ⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| Vấn đề có ý nghĩa | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ |
| Có tài liệu tham khảo | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐ |
| Có thể làm prototype | ⭐⭐⭐⭐⭐ | ⭐⭐ | ⭐⭐⭐⭐ |
| Có thể đánh giá | ⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| Phù hợp thời gian | ⭐⭐⭐⭐⭐ | ⭐⭐ | ⭐⭐⭐ |
| **Rủi ro** | Thấp | Cao | Trung bình |

Đừng chọn vì "nghe cool nhất". Chọn đề tài có **tỷ lệ giá trị / rủi ro** tốt.

## Lộ trình giai đoạn 1: Khảo sát & định hướng (0 → 3 tháng)

### Mục tiêu tổng

1. Chọn được **1–2 hướng đề tài**.
2. Hiểu rõ bài toán và tìm ra **research gap**.
3. Chạy được **baseline** (code có sẵn). Cách chọn paper và baseline: [04](04-tieu-chi-paper-baseline.md).

### Tuần 1 — output bắt buộc

1. **Nguồn cập nhật:** ít nhất 1 kênh YouTube (AI/tech), 1 nguồn paper, 1 nguồn GitHub trending.
2. **10 hướng đề tài.** Training đưa ví dụ (Chatbot RAG, OCR hóa đơn, hệ gợi ý sản phẩm, phân tích CV, GUI agent, speech-to-text tiếng Việt, phát hiện gian lận, AI hỗ trợ học tập, smart travel, AI test UI tự động) nhưng **lưu ý các ví dụ này đã lỗi thời hoặc bão hòa**, chỉ để hình dung.
3. **Phân tích từng hướng** theo bảng:

   | Hướng | Mạnh | Yếu | Chưa có (gap) |
   |---|---|---|---|
   | *Ví dụ:* RAG chatbot | Dễ demo | Dữ liệu khó | Privacy |
   | OCR hóa đơn | Thực tế | Lỗi cao | Tiếng Việt |
   | GUI agent | Mới | Khó | Thiếu dataset |

   Với mỗi hướng tự trả lời: làm có quá khó không? Có demo được không? Có dữ liệu không?

**Ràng buộc:** mỗi hướng phải có **link paper, link code, ảnh chụp demo**.

### Tuần 2

- Chọn **top 3**.
- Bắt đầu chạy thử **1 hướng**.

### Kỳ vọng đúng ở giai đoạn này

- Không cần code đẹp, không cần tối ưu, không cần đúng 100%.
- **Số lượng > chất lượng**: khám phá càng nhiều càng tốt.
- Ba việc cốt lõi: **xem nhiều, chọn đúng, chạy được baseline**.

> Theo training: phần lớn sinh viên thất bại khóa luận không phải vì code dở mà vì **chọn sai đề tài ngay từ đầu**.
