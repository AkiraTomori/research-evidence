# Chạy công cụ trên sơ đồ DeepWiki (sơ đồ người dùng phàn nàn)

Chạy ngày 2026-12-24 · $4.90 theo giá API · 3 repo × 5 lượt · Đóng băng trước khi chạy: [PREREG.md](PREREG.md), [prereg_sha256.txt](prereg_sha256.txt) (kiểm lại sau khi chạy: 9/9 OK)

## Kết luận

✅ **Theo luật đã chốt: ĐẠT.** F 41.6% (≥ 3%), M1 bỏ nhầm 0/540, M2 gỡ được 85.0% (≥ 80%), 0/15 lượt lỗi.

📝 **Nhưng 41.6% không có nghĩa là 41.6% mũi tên bịa.** Phân tích sau khi thấy kết quả (chỉ để đọc) cho thấy phần lớn mũi tên "không căn cứ" là quan hệ có thật ở mức khác: đi qua interface (controller gọi interface, mũi tên vẽ tới class `Impl`), quan hệ dữ liệu qua id, gọi HTTP giữa service, luồng nghiệp vụ. Mũi tên sai thật (nhầm sang class tên gần giống, hoặc class không dùng nhau) có, nhưng ít hơn nhiều. Con số chính xác chưa đo được vì mới kiểm tay 12 mũi tên.

📝 **Chỗ yếu của công cụ lộ ra:** với mũi tên qua interface (DI), công cụ không nhất quán, giữ 96/170 lượt, bỏ 74. Đây là câu hỏi quy ước (mũi tên tới `Impl` có tính không) mà sản phẩm phải chốt.

## Cách làm

- Sơ đồ: wiki DeepWiki của apollo, spring-boot-admin, mall, maven, JabRef, lấy qua MCP chính thức `mcp.deepwiki.com` (trang web DeepWiki chặn truy cập tự động bằng trang kiểm tra bot, nên không dùng). 81–342 khối Mermaid mỗi repo.
- Chỉ lấy mũi tên trong `flowchart`/`graph`/`classDiagram` mà hai đầu là tên một class Java có đúng 1 file trong bản code mới nhất ([make_inputs.py](make_inputs.py)). Node khái niệm, module, database bị loại.
- Bản code: shallow clone ngày 2026-12-24 (apollo `3e4d152`, spring-boot-admin `d59da03`, mall `dcaa93b`, maven `6aa55cb3`, JabRef `6ddcfc7`). Nhãn: Spoon chạy trên đúng bản đó.
- maven, JabRef bị loại khỏi phần chấm: Spoon không dựng được mô hình trên code mới (đã thử mức Java 21, 17, 11; lỗi trong JDT). Bản code cũ trên máy (maven 3.9.15) lệch phiên bản với DeepWiki (Maven 4).
- GitDiagram bị loại: sơ đồ vẽ ở mức khái niệm ("Admin endpoints", "Release management"), gần như không có node là class.
- Công cụ: [run_eval.py](run_eval.py) dùng nguyên hàm của `mvp-nho/archcheck.py`, chỉ khác là class lấy từ hai đầu mũi tên (khác package được).

## Mũi tên chấm được

| Repo | Mũi tên trong sơ đồ (thô) | Mũi tên class → class khác nhau |
|---|---|---|
| apollo | 2220 | 82 |
| spring-boot-admin | 983 | 93 |
| mall | 384 | 68 |
| (maven, chỉ mô tả) | 1615 | 49 |
| (JabRef, chỉ mô tả) | 772 | 85 |

Phần chấm được chỉ khoảng 7% số mũi tên thô của 3 repo chính (243/3587). Phần còn lại nối khái niệm, module, database. Kết luận chỉ nói về phần class → class.

## Kết quả theo luật ([score.py](score.py))

| Nhóm (theo Spoon, không dùng agent) | apollo | spring-boot-admin | mall | Tổng |
|---|---|---|---|---|
| S: Spoon có A → B | 36 | 34 | 38 | 108 |
| R: chỉ có B → A (ngược chiều) | 10 | 11 | 6 | 27 |
| N có tham chiếu tên trong code (nghi Spoon sót) | 2 | 3 | 1 | 6 |
| U: không Spoon, không tham chiếu, không qua kế thừa | 34 | 44 | 23 | 101 (41.6%) |

| Chỉ số | Kết quả | Ngưỡng |
|---|---|---|
| F | 101/243 = 41.6% (Wilson 35.5–47.8%) | ≥ 3% ✅ |
| M1 bỏ nhầm mũi tên S | 0/540 | ≤ 2% ✅ |
| M2 mũi tên U không ở nhóm trực tiếp | 429/505 = 85.0% (Wilson 81.6–87.8%) | ≥ 80% ✅ |
| Lượt lỗi | 0/15 | ≤ 2 ✅ |

Chỉ báo cáo: mũi tên ngược chiều bị bỏ 133/135 lượt; mũi tên N có tham chiếu được giữ trực tiếp 30/30.

## Phân tích sau khi thấy kết quả: U gồm những gì ([phan_tich_U.py](phan_tich_U.py))

| Loại (theo đồ thị Spoon) | Số mũi tên | Công cụ xử lý (gộp 5 lượt) |
|---|---|---|
| Qua interface hoặc lớp cha của B (DI, đa hình), ví dụ `OmsOrderController -> OmsOrderServiceImpl` | 34 | giữ trực tiếp 59, giữ gián tiếp 37, bỏ 74 |
| A là interface/abstract, bản cài đặt của A mới dùng B, ví dụ `UmsMemberService -> JwtTokenUtil` | 11 | giữ trực tiếp 12, bỏ 43 |
| Hai bước (A → X → B) | 4 | bỏ 20 |
| Ngược chiều, qua interface hoặc hai bước | 12 | bỏ 60 |
| Không có đường nào trong Spoon | 40 | bỏ 188, giữ gián tiếp 7, giữ trực tiếp 5 |

Kiểm tay 12 mũi tên trong nhóm "không có đường nào":

| Mũi tên | Đọc code thấy | Loại |
|---|---|---|
| sba `StatusUpdater -> InstanceRegistry` | `StatusUpdater` dùng `InstanceRepository` (dòng 59), không nhắc `InstanceRegistry` | Sai: nhầm class tên gần giống |
| apollo `ConsumerPermissionValidator -> RolePermissionService` | Dùng `ConsumerRolePermissionService` (dòng 36) | Sai: nhầm class tên gần giống |
| apollo `ConfigController -> WatchKeysUtil` | Hai class không nhắc nhau | Sai |
| sba `InstanceRegistry -> StatusUpdater` | Hai class không nhắc nhau; nối qua sự kiện | Sai ở mức class (luồng sự kiện) |
| apollo `InstanceConfig -> Instance`, mall `PmsProduct -> PmsBrand` | Chỉ có field `instanceId`, `brandId` | Quan hệ dữ liệu qua id |
| apollo `AdminServiceAPI -> AdminServiceApplication` | Portal gọi admin service qua HTTP | Quan hệ giữa service |
| apollo `Release -> ReleaseMessage` | Hai entity không nhắc nhau | Luồng nghiệp vụ |
| sba `CompositeNotifier -> SlackNotifier` | Nhận `List<Notifier>` khi chạy | Inject qua danh sách (DI) |
| sba `ClientProperties -> ApplicationRegistrator`, `EndpointDetector -> InstanceWebClient`, mall `OmsPortalOrderServiceImpl -> OmsPromotionServiceImpl` | Hai class không nhắc nhau | Chưa rõ (có thể nhiều bước qua interface hoặc cấu hình) |

Khoảng 4/12 sai rõ ở mức class; phần lớn còn lại là quan hệ có thật nhưng ở mức khác. Mẫu nhỏ, không suy ra tỉ lệ.

## Ý nghĩa cho đề tài

- ✅ Lần đầu đo trên sơ đồ do công cụ thật sinh ra (không phải sơ đồ cài lỗi). Công cụ không bỏ nhầm mũi tên có thật nào (0/540) và bỏ 94% lượt của nhóm "không đường nào".
- 📝 Sơ đồ DeepWiki trộn nhiều mức: phụ thuộc code, DI, dữ liệu, HTTP, sự kiện. Một nhãn "có/không" theo phụ thuộc code không đủ để gọi mũi tên là bịa. Sản phẩm cần chốt quy ước cho mũi tên qua interface và có trạng thái cho quan hệ ở mức khác (giống F3, F4).
- 📝 Nhu cầu "sơ đồ AI vẽ sai" có bằng chứng đo được ở mức class (ít nhất các ca nhầm class tên gần giống), nhưng tỉ lệ sai thật chưa biết.

## Giới hạn

- 3 repo, chỉ phần mũi tên class → class (khoảng 7% sơ đồ). Không chấm được maven, JabRef, GitDiagram.
- DeepWiki không cho biết commit đã lập chỉ mục; bản code là bản mới nhất ngày 2026-12-24. Mũi tên tới class đã đổi tên hoặc xóa bị loại (nhóm "không có trong bản code").
- Nhãn Spoon là phân tích tĩnh; mới kiểm tay 12 mũi tên; chưa có người kiểm thứ hai.
- Phân tích loại U viết sau khi thấy kết quả.
- Dữ liệu tải về (wiki DeepWiki, bản code, output Spoon) ở `artifacts/deepwiki_*`, không commit. Bản sao Spoon có thêm mức Java (`artifacts/tools/spoon/spoon_build21`) chỉ dùng để thử maven/JabRef, không dùng cho nhãn.
