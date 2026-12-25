# Mức component: kiểm quan hệ module theo cách TN18 (4 repo mới)

Ngày 2026-12-25. Viết và đóng băng (SHA-256) trước khi chạy agent nào trên 4 repo này. Nhãn gán mù xong và được băm trước khi chạy.

## Câu hỏi

Ở mức component (module Maven), cách "bằng chứng máy + agent phân loại phần còn lại + luật quyết định" có kiểm quan hệ trong sơ đồ DeepWiki đúng và ổn định không, và có hơn (a) chỉ kiểm theo code, (b) agent một mình không?

## Dữ liệu

- 4 repo chưa dùng ở thí nghiệm nào: alibaba/Sentinel `a3f40ba`, jeecgboot/JeecgBoot `909c804`, macrozheng/mall-swarm `04c442f`, xuxueli/xxl-job `693d276`. Sơ đồ DeepWiki lấy qua MCP. 152 quan hệ module → module ([may.py](may.py), [repos.json](repos.json), [may.json](may.json)).
- Quy ước chốt trước khi xem dữ liệu: [QUY-UOC.md](QUY-UOC.md).
- Đáp án theo quy ước:
  - Máy thấy A dùng B (code theo Spoon, dependency trong pom, qua module con của B): **đúng** (61 quan hệ). Đây là đúng theo định nghĩa của quy ước.
  - Module A không có code (pom cha) và máy không thấy đường nào: **sai** (63 quan hệ; 61 là quan hệ chứa cha → con).
  - Còn lại (A có code, máy không thấy): **gán mù** bởi agent mới không có ngữ cảnh ([nhan/](nhan/HUONG-DAN-NHAN.md)); R, C là đúng; N, P, W là sai; "?" bị bỏ khỏi phần chấm (28 quan hệ).

## Cấu hình

| | Cách | Chi phí |
|---|---|---|
| Chỉ theo code | Spoon gom lên module | $0 |
| Gom bằng máy | code + pom + qua module con | $0 (báo kèm) |
| Agent một mình | prompt V0 (`prompt_cu.txt`), mọi quan hệ, 5 lượt | LLM |
| **Mới** | bằng chứng máy; A không có code thì bỏ; phần còn lại agent trả loại (`prompt_moi.txt`), luật giữ `runtime_call`, `code_or_build`; 5 lượt | LLM |

Hai cấu hình có agent: một lần gọi + một lần hỏi lại quan hệ chưa trả lời; sonnet; Read/Grep/Glob ([run.py](run.py)). Chấm: [cham.py](cham.py), theo lượt.

## Luật (cho cấu hình mới)

1. Giữ sai ≤ 5% số lượt.
2. Giữ đúng ≥ 85% số lượt.
3. Số quan hệ đổi kết luận giữa 5 lượt ≤ 10%.
4. Độ đúng cao hơn cả "agent một mình" và "chỉ theo code" ít nhất 5 điểm phần trăm.

**Đạt** = 1–4 đúng. **Trung lập** = 1–3 đúng, 4 sai. **Không đạt** = một trong 1–3 sai. Báo kèm (không thuộc luật): riêng 28 quan hệ gán mù; so với "gom bằng máy".

## Giới hạn biết trước

- Phần máy là đúng/sai theo định nghĩa của quy ước, nên cấu hình mới đúng ở phần này theo cách dựng. Phép đo thật nằm ở (a) so với agent một mình và chỉ theo code, (b) 28 quan hệ gán mù.
- Nhãn gán mù do Claude (cùng họ model với agent); 4 repo; một model; quy ước "phụ thuộc" chọn theo mục đích sơ đồ cho lập trình viên, khác nghĩa mà DeepWiki có thể dùng.
