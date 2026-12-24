# Câu hỏi mở và bước tiếp theo (cập nhật 2026-12-24)

[← Về trang chính](RESEARCH_CONTEXT.md)

Toàn bộ kết quả của domain sơ đồ: [tổng hợp](kham-pha/00-tong-hop-so-do-kien-truc.md). Câu hỏi mở cũ trước ngày 2026-12-24: [luu-tru/architecture-recovery/08](luu-tru/architecture-recovery/08-cau-hoi-mo-va-buoc-tiep.md).

## Quyết định còn mở (của người dùng, nhóm và giảng viên)

1. **Giữ, thu hẹp hay đổi đề tài đã đăng ký.** Phạm vi ứng viên nếu giữ: [tổng hợp, mục 5](kham-pha/00-tong-hop-so-do-kien-truc.md) (kiểm từng quan hệ bằng bằng chứng, failure case F1–F5, đánh giá so với LLM trực tiếp, kiểm qua import, agent đơn). Hướng khác đã xét: [06](06-huong-nghien-cuu.md).
2. **Giảng viên có chấp nhận dạng đóng góp "đánh giá + công cụ"** khi agent mạnh đã kiểm đúng 97–99%, và có đồng ý không claim multi-agent không.
3. **Thực tập và khóa luận có dùng chung đề tài không.**
4. **Đánh giá không có chuyên gia (D9):** chỉ claim thuộc tính kiểm được bằng code; cần giảng viên đồng ý.

## Câu hỏi kỹ thuật còn mở

1. Lần chạy lại cũng đi tắt (maven r3 ở [tập test](kham-pha/tap-test/README.md)): gắn cờ lại lần chạy lại, tối đa 2 vòng, có cứu được không, tốn thêm bao nhiêu? Cần dữ liệu mới để đo, vì tập test hiện tại đã thành dev cho câu này. (Tập test 2026-12-24: cơ chế F1/F2 cứu 9/10 lần hỏng, 83.58% → 97.20%, +15.7% chi phí; F5 đạt.)
2. F2 đã rõ ([di-sau-f2](kham-pha/di-sau-f2/README.md)): lỗi riêng, nhỏ (0.86%), chủ yếu do kết luận theo import, quét trước chặn hết. Còn mở: vì sao tập trung ở apollo.
3. Cơ chế chặn F3 có tác dụng trên tập dev ([chan-f3-f5](kham-pha/chan-f3-f5/README.md)) nhưng **không đạt trên [tập test](kham-pha/tap-test-f3/README.md)**: kiểu "gateway suy route từ mặc định" (`zuul->service_b`) không bị config chặn. Cơ chế nào chặn được: unknown bắt buộc khi kết luận chỉ dựa vào hành vi mặc định? Cần thêm app có gateway để đo. F5 đã đạt trên tập test.
5. Vì sao tỉ lệ đi tắt trên tập test (10/20) cao hơn nhiều tập dev (2/20), và khác mạnh theo repo (spring-boot-admin 0/5, apollo và JabRef 4/5)?
4. F4 ([di-sau-f4](kham-pha/di-sau-f4/README.md)): định nghĩa đã chốt (bất kể mặc định); agent làm tốt với điều kiện bằng annotation (86.6%). Còn mở: điều kiện nằm ngoài Java (script build, YAML, XML) như apollo Eureka, mall Logstash.

## Bước tiếp theo (đề xuất, chưa duyệt)

1. Nhóm xem kết quả [tập test](kham-pha/tap-test/README.md): theo luật đã chốt là **thu hẹp claim** (F5 đạt; F1/F2 cứu 9/10 lần hỏng). Quyết định có đo cách sửa "gắn cờ lại lần chạy lại" trên dữ liệu mới không.
3. **Việc chính (đề tài loại ứng dụng):** nối các thành phần đã có (quét deterministic, agent sinh, agent kiểm, chạy lại có chọn lọc, tải config) thành MVP chạy từ đầu đến cuối.
