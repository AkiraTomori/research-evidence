# Architecture: kiến trúc hệ thống

Kiến trúc tổng thể và các nhóm tính năng chính của hệ thống sinh và đánh giá sơ đồ kiến trúc phần mềm có kiểm chứng bằng bằng chứng.

Tài liệu liên quan: [PROPOSAL.md](PROPOSAL.md) (bài toán, khảo sát, đánh giá), [REPORT.md](REPORT.md) (số liệu từng thí nghiệm). Ngày viết: 2026-12-24.

Tài liệu này mô tả kiến trúc mục tiêu. Phần đã chạy được hiện nay là MVP nhỏ `archcheck.py` (một script Python 193 dòng): Java, mức class, một package mỗi lần chạy, chưa có mức microservice và chưa có giao diện. Cột "Trạng thái" ở Mục 3 ghi rõ khối nào có trong MVP, khối nào mới là script thí nghiệm, khối nào chưa có. Các con số ở Mục 6 phần lớn đo bằng script thí nghiệm riêng cho từng failure case, chưa đo trên MVP.

## 1. Tổng quan kiến trúc

Hệ thống nhận một repo Java và trả về một sơ đồ kiến trúc dạng Mermaid. Điểm khác với các công cụ sinh sơ đồ hiện có (GitDiagram, Swark, DeepWiki, CIAO) là mọi mũi tên trên sơ đồ phải có bằng chứng: một vị trí `file:dòng` trong code cho thấy thành phần A thật sự dùng thành phần B. Mũi tên không tìm được bằng chứng thì bị bỏ khỏi sơ đồ và ghi vào bảng "quan hệ bị bỏ".

Hệ thống chạy được ở hai chế độ:

- Chế độ sinh: agent đọc code và đề xuất sơ đồ, có thể kèm một đặc tả viết bằng ngôn ngữ tự nhiên để agent ưu tiên các thành phần mà đặc tả nhắc tới.
- Chế độ đánh giá: người dùng đưa vào một sơ đồ có sẵn (do người hoặc AI vẽ), hệ thống kiểm từng mũi tên và báo mũi tên nào có bằng chứng, mũi tên nào không.

Kiến trúc đi theo ba nguyên tắc, mỗi nguyên tắc rút ra từ một kết quả đo được:

1. Quét bằng script trước, agent sau. Phần nào kiểm được bằng script thông thường (không dùng LLM) thì làm trước, vì script rẻ và chạy lại bao nhiêu lần cũng ra cùng kết quả. Agent chỉ nhận phần script không tự quyết được. Lý do: agent chạy một mình có những lần chạy sót âm thầm, tức là trả kết quả trông bình thường nhưng sót từ 3 quan hệ có thật trở lên mà không báo (10/20 lần trên tập test, khi kiểm sơ đồ cài lỗi 250 mũi tên). Script thì không có kiểu lỗi này.
2. Không tin một lần chạy agent. Kết quả của agent luôn được máy kiểm lại: đếm xem agent đã trả lời đủ chưa, đọc lý do để bắt kết luận cẩu thả, và kiểm dòng code agent dẫn ra có nhắc tên thành phần đích không. Quan hệ đáng ngờ được gửi lại cho agent.
3. Mỗi khối gắn với một failure case. Không thêm khối nào chỉ vì "nên có". Mỗi khối được thêm vì nhóm đã thấy agent sai ở đúng chỗ đó, có ví dụ và đo lại nhiều lần (F1–F5, xem Mục 5).

Về chữ "đa tác tử" trong tên đề tài: hệ thống có hai vai agent tách biệt, agent sinh và agent kiểm, chạy ở hai lượt riêng với prompt riêng. Agent kiểm không thấy lý do của agent sinh, chỉ thấy danh sách mũi tên cần kiểm. Nhóm không thêm nhiều agent cùng làm một việc, vì các số đo hiện có không cho thấy cách đó tốt hơn (Mục 6).

## 2. Sơ đồ kiến trúc

Để tách "hệ thống gồm những thành phần nào" khỏi "một yêu cầu đi qua các thành phần đó thế nào", kiến trúc được trình bày bằng hai sơ đồ: sơ đồ thành phần (Mục 2.1) và sơ đồ luồng xử lý (Mục 2.2). Mục 2.3 vẽ phần mở rộng cho mức microservice, chưa hiện thực.

### 2.1. Sơ đồ thành phần

```mermaid
flowchart LR
  subgraph IN[Đầu vào]
    REPO[Repo Java]
    SPEC[Đặc tả ngôn ngữ tự nhiên<br/>tùy chọn]
    DIAG[Sơ đồ có sẵn cần kiểm<br/>tùy chọn]
  end

  subgraph CORE[Lõi hệ thống: archcheck]
    IDX[Chỉ mục class<br/>tìm class của package]
    GEN[Agent sinh]
    PRE[Quét trước<br/>tìm tên class trong code]
    INH[Quét kế thừa<br/>class cha, interface]
    VER[Agent kiểm<br/>+ chạy lại có chọn lọc]
    FIL[Lọc bằng chứng<br/>±3 dòng, luật getter]
    OUT[Xuất kết quả]
  end

  subgraph LLM[Agent: Claude Code]
    CC[claude -p<br/>Sonnet, chỉ Read/Grep/Glob]
  end

  subgraph RES[Đầu ra]
    MMD[diagram.mmd]
    REP[report.md<br/>bảng bằng chứng]
    JSON[result.json<br/>dữ liệu + chi phí]
  end

  REPO --> IDX
  SPEC --> GEN
  DIAG --> PRE
  IDX --> GEN
  GEN --> PRE
  PRE --> INH
  INH --> VER
  VER --> FIL
  FIL --> OUT
  GEN -. gọi .-> CC
  VER -. gọi .-> CC
  OUT --> MMD
  OUT --> REP
  OUT --> JSON
```

Bốn khối chính:

- Đầu vào: repo Java, kèm tùy chọn một file đặc tả (chế độ sinh) hoặc một sơ đồ có sẵn (chế độ đánh giá).
- Lõi hệ thống: chuỗi các bước xử lý nối tiếp. Chỉ hai bước gọi agent (agent sinh, agent kiểm); các bước còn lại là script Python không dùng LLM.
- Agent: Claude Code chạy không tương tác bằng lệnh `claude -p`, model Sonnet, chỉ được dùng ba công cụ đọc file, tìm chữ và tìm file. Mỗi lượt chạy trên một bản sao của repo và bị giới hạn $3.
- Đầu ra: sơ đồ Mermaid, báo cáo Markdown có bảng bằng chứng, file JSON chứa toàn bộ dữ liệu.

### 2.2. Sơ đồ luồng xử lý một yêu cầu

```mermaid
flowchart TD
  A[Yêu cầu đến] --> B[Tìm các class của package]
  B --> C{Có sơ đồ có sẵn?}
  C -- Có: chế độ đánh giá --> E[Lấy danh sách mũi tên từ sơ đồ]
  C -- Không: chế độ sinh --> D[Agent sinh đọc code<br/>đề xuất mũi tên<br/>thêm đặc tả nếu có]
  D --> E
  E --> F{Quét trước:<br/>tên B có trong code của A?}
  F -- Có --> K[Xác nhận trực tiếp<br/>ghi file:dòng]
  F -- Không --> G{Quét kế thừa:<br/>class cha của A nhắc B?}
  G -- Có --> L[Xác nhận gián tiếp<br/>ghi chuỗi bằng chứng]
  G -- Không --> H[Gửi cho agent kiểm]
  H --> I{Agent trả lời đủ<br/>và lý do không yếu?}
  I -- Không --> J[Chạy lại một lần<br/>chỉ các mũi tên bị gắn cờ]
  J --> M
  I -- Có --> M{Kết luận là supported<br/>hoặc conditional?}
  M -- Không --> N[Bỏ khỏi sơ đồ<br/>ghi vào bảng quan hệ bị bỏ]
  M -- Có --> O{Dòng code agent dẫn<br/>có nhắc tên B?}
  O -- Có --> K
  O -- Không --> P[Nhóm gián tiếp / cần xem]
  K --> Q[Xuất sơ đồ, báo cáo, JSON]
  L --> Q
  P --> Q
  N --> Q
```

Diễn giải: phần lớn mũi tên được quyết định ngay ở bước quét trước, không tốn tiền. Agent kiểm chỉ nhận các mũi tên script không tự xác nhận được. Nếu agent bỏ sót mũi tên nào hoặc bác một mũi tên với lý do kiểu "chưa mở file", "không thấy import", mũi tên đó được gửi lại một lần. Sau cùng, mọi kết luận "có" của agent đều bị kiểm lại bằng script: dòng code được dẫn phải nhắc tên thành phần đích, nếu không thì mũi tên chỉ được vẽ ở dạng "gián tiếp / cần xem".

### 2.3. Phần mở rộng cho mức microservice (chưa hiện thực)

Ở mức microservice, các service gọi nhau qua HTTP, Eureka, Feign, gateway và config, không import class của nhau. Vì vậy cần thêm ba bộ quét. Cả ba đã có script ở dạng thí nghiệm, chưa ghép vào công cụ.

```mermaid
flowchart LR
  REPO[Repo microservice] --> CFG[Tải repo config riêng<br/>theo spring.cloud.config.server.git.uri]
  REPO --> GW[Bộ quét gateway<br/>route khai báo / ngầm định / bị chặn]
  REPO --> COND[Bộ quét điều kiện<br/>@Profile, @ConditionalOnProperty]
  CFG --> VER[Agent kiểm<br/>có thêm lựa chọn implicit]
  GW --> VER
  COND --> VER
  VER --> FIL[Lọc bằng chứng]
  FIL --> OUT[Sơ đồ service<br/>mỗi mũi tên có trạng thái]
```

## 3. Các thành phần

| Thành phần | Làm gì | Dùng LLM? | Chi phí | Failure case xử lý | Trạng thái |
|---|---|---|---|---|---|
| Chỉ mục class | Đi qua repo, lấy mọi file `.java` thuộc package (bỏ thư mục test và `package-info.java`) | Không | $0 | | ✅ Có trong MVP |
| Agent sinh | Đọc code, đề xuất mũi tên A → B kèm nhãn ngắn. Có đặc tả thì thêm vào prompt | Có | Khoảng $0.03–0.06 mỗi package | | ✅ Có trong MVP |
| Quét trước | Tìm tên class B trong thân code của A, bỏ dòng `import`, `package` và comment. Thấy thì xác nhận, ghi tối đa 3 vị trí | Không | $0 | F1, F2 | ✅ Có trong MVP |
| Quét kế thừa | Đi lên class cha và interface của A, tối đa 3 tầng, tính cả class ngoài package; bỏ phần generic khi đọc khai báo. Tên class trùng nhiều file thì không đoán | Không | $0 | Quan hệ gián tiếp lẫn vào sơ đồ trực tiếp | ✅ Có trong MVP |
| Agent kiểm | Kiểm từng mũi tên còn lại, trả một trong bốn kết luận (supported, conditional, not_supported, no_code) kèm bằng chứng và lý do | Có | Tùy số mũi tên còn lại | F1, F3, F4 | ✅ Có trong MVP |
| Chạy lại có chọn lọc | Gửi lại các mũi tên agent không trả lời, hoặc bác với lý do yếu (regex bắt "not verified", "did not open", "no import", "not found"...) | Có | +9.5% (dev) đến +15.7% (test) | F1 | ✅ Có trong MVP, chạy lại tối đa 1 lần; lần chạy lại cũng có thể đi tắt |
| Lọc bằng chứng | Chỉ giữ supported và conditional. Kiểm ±3 dòng quanh dòng agent dẫn có nhắc tên B không; không nhắc, hoặc lý do có chữ "indirect"/"transitive", thì chuyển sang nhóm gián tiếp / cần xem | Không | $0 | F5, quan hệ qua getter | ✅ Có trong MVP |
| Xuất kết quả | Viết `diagram.mmd`, `report.md`, `result.json`; ghi chi phí và thời gian từng bước | Không | $0 | | ✅ Có trong MVP |
| Tải repo config riêng | Tìm và tải repo config theo `spring.cloud.config.server.git.uri` hoặc đường dẫn cục bộ | Không | $0 | F3 | 📝 Có script thí nghiệm, chưa ghép; không đạt luật trên tập test F3 |
| Bộ quét gateway | Phân loại quan hệ gateway → service: khai báo, ngầm định, bị chặn | Không | $0 | F3 | 📝 Có script thí nghiệm, chưa ghép; luật chưa đạt (1 nhãn bộ quét sai) |
| Bộ quét điều kiện | Tìm class và bean bị khóa bởi `@Profile`, `@ConditionalOnProperty`, `@ConditionalOnExpression` | Không | $0 | F4 | 📝 Có script thí nghiệm, chưa ghép; chưa đọc YAML, XML, script build |
| Giao diện | Xem sơ đồ và bảng bằng chứng | Không | | | ❌ Chưa xây |

## 4. Trạng thái quan hệ và ký hiệu trên sơ đồ

| Trạng thái | Nghĩa | Ký hiệu Mermaid | Ai gán |
|---|---|---|---|
| Có, trực tiếp | Code của A nhắc B, bản build mặc định có quan hệ này | `-->` | Quét trước, hoặc agent kiểm khi dòng được dẫn nhắc tên B |
| Có điều kiện | Chỉ có khi bật profile, cờ hoặc cấu hình | `-.->` | Agent kiểm; về sau thêm bộ quét điều kiện |
| Gián tiếp / cần xem | A không nhắc B, nhưng class cha của A nhắc B; hoặc agent xác nhận mà dòng được dẫn không nhắc tên B (ví dụ đi qua getter) | `--o` | Quét kế thừa, luật lọc bằng chứng |
| Ngầm định | Gateway tự route tới service, không dòng code nào nhắc tên service | Dự kiến `-.->` với nhãn "ngầm định" | Bộ quét gateway và lựa chọn `implicit` của agent (chưa ghép) |
| Bị bỏ | Không tìm được bằng chứng (not_supported), không kiểm được (no_code) hoặc agent không trả lời | Không vẽ, ghi vào bảng | Lọc bằng chứng |

Mỗi dòng trong `report.md` có: mũi tên, kết luận, ai xác nhận (quét trước, quét kế thừa, agent lần 1 hoặc lần 2), bằng chứng `file:dòng`, cờ khớp (✅ dòng được dẫn nhắc tên đích, 📝 không nhắc) và lý do.

## 5. Các nhóm tính năng chính

| Nhóm tính năng | Mục tiêu | Thành phần liên quan |
|---|---|---|
| Sinh sơ đồ có kiểm chứng | Từ code (và đặc tả nếu có) ra sơ đồ mà mọi mũi tên đều có bằng chứng | Agent sinh, quét trước, quét kế thừa, agent kiểm, lọc bằng chứng |
| Đánh giá sơ đồ có sẵn | Kiểm sơ đồ người hoặc AI vẽ, chỉ ra mũi tên không có bằng chứng | Quét trước, quét kế thừa, agent kiểm, lọc bằng chứng |
| Phát hiện và cứu lần chạy sót âm thầm | Agent bỏ dở hoặc kết luận mà không đọc code thì máy phát hiện và gửi lại, thay vì trả kết quả sai cho người dùng | Quét trước, chạy lại có chọn lọc |
| Gỡ quan hệ bịa | Quan hệ agent tự thêm "theo khái niệm" bị gỡ trước khi lên sơ đồ | Agent kiểm, lọc bằng chứng |
| Phân loại trạng thái quan hệ | Tách quan hệ trực tiếp, có điều kiện, gián tiếp, ngầm định để người đọc biết mũi tên nào chắc chắn, mũi tên nào phụ thuộc cấu hình | Quét kế thừa, lọc bằng chứng; về sau thêm bộ quét gateway và điều kiện |
| Minh bạch chi phí | Ghi chi phí và thời gian của từng bước gọi agent | Xuất kết quả |

## 6. Các quyết định kiến trúc đáng chú ý

Các số liệu dưới đây đo bằng script thí nghiệm trên sơ đồ cài lỗi có nhãn Spoon, chưa đo trên MVP, trừ khi ghi rõ.

| Quyết định | Phương án khác đã cân nhắc | Vì sao chọn phương án hiện tại |
|---|---|---|
| Quét deterministic trước, agent sau | Agent kiểm toàn bộ sơ đồ một mình | Trên 8 sơ đồ class (2013 quan hệ), agent một mình đúng 94.4% (dev) và 83.6% (test); quét trước + agent + chạy lại đúng 97.6% và 97.2%. Bước quét không tốn tiền |
| Quét theo tên class trong thân code | Quét theo `import` như Arrowproof, archproof | Theo import sót gần hết quan hệ cùng package (381/422 lần sót), chỉ đúng 77.7–79.8%. Thêm bước tìm tên trong thân code thì lên 97.5% / 96.5% |
| Chạy lại có chọn lọc, chỉ các mũi tên bị gắn cờ | Chia sơ đồ lớn ra nhiều lượt agent | Chia nhỏ đạt 97.6% nhưng chi phí gấp 3. Chạy lại có chọn lọc chỉ thêm 9.5–15.7% chi phí và cứu 9/10 lần sót âm thầm trên tập test |
| Agent kiểm lại sơ đồ vừa sinh, rồi script kiểm lại bằng chứng của agent | Chỉ giữ mũi tên có trong đồ thị phụ thuộc tĩnh của Spoon | Đồ thị tĩnh gỡ hết quan hệ bịa nhưng gỡ nhầm 72 quan hệ có thật. Agent kiểm lại gỡ 95.3% quan hệ bịa, gỡ nhầm 0.3% (tập test) |
| Hai vai agent tách biệt, không thêm agent cho cùng một việc | Nhiều agent chia việc như Code2UML (5 agent), ArchView | Gói replication của Code2UML: nhiều agent precision 0.35, một agent 0.671, đắt hơn khoảng 18 lần. Bài C4 agents (arXiv 2510.22787): một agent tốt hơn, nhiều agent tốn khoảng 12 lần token |
| Dùng agent có sẵn (Claude Code, Sonnet), không tự huấn luyện | Huấn luyện hoặc fine-tune model riêng | Agent có sẵn đã kiểm đúng 97–99% ở lần chạy bình thường; vấn đề còn lại là độ tin cậy giữa các lần chạy, giải được bằng lớp hệ thống. Nhóm không có dữ liệu huấn luyện, không có GPU |
| Agent chỉ được đọc (Read, Grep, Glob), chạy trên bản sao repo | Cho agent chạy lệnh build, chạy test | Giữ agent không sửa được repo của người dùng, và giới hạn chi phí mỗi lượt ($3) |
| Luật getter: dòng được dẫn không nhắc tên đích thì không vẽ là quan hệ trực tiếp | Tin kết luận "có" của agent | Ở tập dev, agent xác nhận `LifecycleDebugLogger -> TaskSegment` chỉ qua `projectBuild.getTaskSegment()`. Luật này được chốt trước tập test |
| Thêm trạng thái "có điều kiện", "ngầm định" | Chỉ có "có" và "không" | Với prompt chỉ có có/không, cùng một cạnh ngầm định bị chia đôi giữa các lần chạy (10 có, 20 không trên 30 lượt). Thêm lựa chọn `implicit` thì agent nhất quán 30/30 |
| Chỉ hỗ trợ Java trong giai đoạn này | Nhiều ngôn ngữ | Mọi đáp án có nhãn mà nhóm có đều là Java; không có cách chấm cho ngôn ngữ khác |

## 7. Ghi chú về phạm vi triển khai hiện tại

Thiết kế trên là kiến trúc mục tiêu. Tại thời điểm viết (2026-12-24), bản đã chạy được là MVP nhỏ `archcheck.py` (193 dòng Python): Java, mức class trong một package, cả chế độ sinh lẫn đánh giá. Trên tập test riêng (4 package mới × 5 lần, luật chốt trước), MVP bỏ nhầm 0/478 quan hệ có thật, không giữ quan hệ trực tiếp nào thiếu dấu vết trong code, và không có lượt nào bị lỗi (lượt không xuất ra được kết quả). Cả tập test tốn $1.89 theo giá API.

Hai chỗ yếu đã biết, chưa sửa:

1. Bằng chứng agent dẫn ở file khác vẫn được tính, nên 2 quan hệ qua getter lọt vào nhóm trực tiếp ở 1 lượt của tập test. Cách sửa dự kiến: chỉ tính bằng chứng trong file của A hoặc trong chuỗi kế thừa của A.
2. Chạy lại mới làm một lần. Trên tập test F1, lần chạy lại của maven r3 cũng đi tắt nên còn thiếu 3 quan hệ. Cách sửa dự kiến: áp lại luật gắn cờ lên lần chạy lại, tối đa 2 vòng.

3. Với mũi tên đi qua đăng ký listener hoặc qua bản cài đặt của interface nguồn, agent kiểm lúc giữ lúc bỏ giữa các lượt (6/7 và 6/8 mũi tên trên dữ liệu DeepWiki có nhãn tay nháp, REPORT TN15). Hướng xử lý dự kiến: thêm bộ quét deterministic cho các đường nối này (đăng ký listener, bean duy nhất của interface) để không phụ thuộc lần chạy agent.

Mỗi cách sửa cần đo trên dữ liệu mới, vì dữ liệu hiện có đã được dùng để tìm ra chỗ yếu.

Phần chưa có: mức microservice (bộ quét gateway, bộ quét điều kiện, tải repo config ở Mục 2.3), giao diện. Agent hiện dùng Claude Code với model Sonnet qua subscription; đây không phải lựa chọn cố định, có thể thay model khác miễn giữ đúng vai trò trong kiến trúc.

## Tài liệu tham khảo kiến trúc

- [1] Dokovic, Rakocevic, *Automated C4 Diagram Generation from Source Code: Static-Analysis Grounding and the Consistency of LLM Output*, luận văn thạc sĩ, Mälardalen University, 2026. Nguồn nhãn Spoon và 540 sơ đồ C3 nhóm chấm lại.
- [2] Văduva và cộng sự, Code2UML, arXiv 2605.24453, 2026.
- [3] Collaborative LLM Agents for C4, arXiv 2510.22787.
- [4] Arrowproof (https://github.com/ahmtsahin/arrowproof), archproof (https://github.com/NebulaTris/archproof).
- [5] Code2DFD và dataset microSecEnD. https://github.com/tuhh-softsec/code2DFD
