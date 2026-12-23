# Danh mục repository và benchmark

[← Tổng quan khám phá](00-tom-tat.md) · [← Trang chính](../../RESEARCH_CONTEXT.md)

> Kiểm tra ngày **2026-12-11**, chỉ ở mức đọc tài liệu và metadata: GitHub API (license, ngày push, ngôn ngữ), README, Hugging Face API. **Chưa clone hay chạy bất kỳ repository nào.** Theo [quy tắc của nhóm](../../tham-khao/04-tieu-chi-paper-baseline.md), không kết luận baseline khả thi chỉ từ README, nên **mọi mục đều có kết quả `Not run`**.
> Các trường dưới đây lấy từ [mẫu kiểm tra baseline](../../tham-khao/mau/kiem-tra-baseline.md), cộng thêm phân loại tái lập theo brief.

## Phân loại tái lập dùng trong file này

| Nhãn | Ý nghĩa |
|---|---|
| Fully reproducible (theo tài liệu) | Có code, dữ liệu, script đánh giá; chạy được bằng CPU hoặc chi phí API thấp. **Chưa xác nhận bằng cách chạy thật.** |
| Partially reproducible | Có code và dữ liệu, nhưng thiếu một phần (script, lệnh chạy, cấu hình) hoặc cần API |
| Code available but expensive | Có đủ artifact nhưng cần GPU lớn hoặc API đắt |
| Dataset available, evaluation unavailable | Có dữ liệu, không có script đánh giá |
| Paper only | Không có artifact dùng được |

Ràng buộc phần cứng và ngân sách của nhóm vẫn là `TBD` ([01](../../01-boi-canh-va-uu-tien.md)). Bảng dưới đánh giá theo giả định "không có GPU lớn, ngân sách API thấp".

## Bảng tổng hợp

| Tên | Loại | Repo / Dataset | License (nguồn) | Ngôn ngữ dữ liệu | Script đánh giá | Yêu cầu model | Độ phức tạp setup | Phân loại |
|---|---|---|---|---|---|---|---|---|
| **ARB** (P01) | Benchmark retrieval | [GitHub](https://github.com/eyuansu62/agent-retrieval-bench), [HF](https://huggingface.co/datasets/eyuansu71/agent_retrieval_bench) | Code MIT (GitHub API); data "other" + DATA_LICENSE.md (HF API) | Py, Go, Rust, TS, Java, JS | Có (`arb eval-baseline`) | BM25/lexical/RepoMap: CPU. Embedding: GPU khuyến nghị (`Unknown` cụ thể) | Thấp–Trung bình | Fully reproducible (theo tài liệu) cho baseline lexical; embedding: `Not verified` |
| **IssueLoc-Bench** (P04) | Benchmark localization + runner | [GitHub](https://github.com/mohammad-nour-alawad/IssueLoc-bench) | MIT (GitHub API) | Không ghi rõ (SWE-bench: Python) | Có (`eval-agent`, `paired-stats`) | Endpoint LLM tương thích OpenAI; paper dùng 4×RTX 6000 Ada | Trung bình (Docker tùy chọn) | Code available but expensive (tự host) / Partially (qua API) |
| **SWE-QA** (P05) | Benchmark QA | [GitHub](https://github.com/peng-weihan/SWE-QA-Bench), [HF](https://huggingface.co/datasets/swe-qa/SWE-QA-Benchmark) | Code Apache-2.0; data Apache-2.0 (HF) | Python | Có judge script; README không có lệnh chạy | OpenAI API bắt buộc; Voyage API cho RAG | Trung bình | Partially reproducible |
| **SWE-QA-Pro** (P07) | Benchmark QA + training | [GitHub](https://github.com/TIGER-AI-Lab/SWE-QA-Pro) | MIT (GitHub API) | Python | `Not verified` | API judge; training cần A100 | Cao (sandbox SWE-Rebench) | Partially (eval) / Expensive (training) |
| **RepoProbe** (P06) | Benchmark QA checklist | [GitHub](https://github.com/Tencent-Hunyuan/RepoProbe) | README: code Apache-2.0, data CC BY 4.0 (GitHub API: NOASSERTION) | 15 ngôn ngữ | Có (`evaluator.py`, `scorer.py`) | Agent chạy trong Docker + LLM judge (Claude Sonnet 4.5 trong paper) | Trung bình–Cao | Partially reproducible; chi phí `Unknown` |
| **StackRepoQA** (P09) | Benchmark QA | [Zenodo](https://doi.org/10.5281/zenodo.18276514) | `Not verified` | Java | Paper nói có code + output + prompt | Claude 3.5 Sonnet, GPT-4o | `Not verified` | Partially reproducible |
| **DeepRepoQA** (P20) | Phương pháp QA | [GitHub](https://github.com/peng-weihan/DeepRepoQA), Zenodo 10.5281/zenodo.21063159 | Apache-2.0 (GitHub API) | Python (+30 câu Java) | `Not verified` | ~79k token input/câu | Trung bình | Partially reproducible |
| **RepoShapley** (P10) | Phương pháp filtering | [GitHub](https://github.com/yuhuo03/RepoShapley) | Apache-2.0 | Python (+Java/C#/TS ở phụ lục) | `Not verified` | Huấn luyện 8×H100 (2.2–28.6h) | Cao | Code available but expensive |
| **RepoGraph** (P02) | Phương pháp graph | [GitHub](https://github.com/ozyyshr/RepoGraph) | Apache-2.0 | Python | Qua SWE-bench harness | GPT-4o; Docker | Trung bình–Cao | Partially reproducible |
| **Aider RepoMap** (P03) | Công cụ | [GitHub](https://github.com/Aider-AI/aider) | Apache-2.0 | Đa ngôn ngữ (tree-sitter) | Không áp dụng | Không cần LLM để dựng map | Thấp | Fully reproducible (công cụ) |
| **LocAgent** (P16) | Phương pháp + Loc-Bench | [GitHub](https://github.com/gersteinlab/LocAgent) | Apache-2.0 | Python | `Not verified` | LLM API hoặc model 32B fine-tune | `Not verified` | `Needs investigation` |
| **TDAD** (P22) | Công cụ impact analysis | [GitHub](https://github.com/pepealonso95/TDAD) | Paper ghi MIT; GitHub API trả `null`: cần xem file LICENSE | Python | Có log và record thí nghiệm (theo paper) | Qwen3-Coder 30B Q4 qua llama.cpp | Trung bình (SWE-bench Docker) | Partially reproducible |
| **Codetrip** (P24) | Công cụ + harness | [GitHub](https://github.com/mengshi02/codetrip) | MIT | Go | Có `benchmarks/live_context` (theo paper) | Không cần LLM | Trung bình | Partially reproducible (`Not verified`) |
| **supercoder-eval** (P23) | Kết quả + kit | [GitHub](https://github.com/TransformerOptimus/supercoder-eval) | MIT | Go/Java/Python | Một phần; patch, trace, prompt không phát hành | Claude Opus 4.7 | Cao | Partially, expensive |
| **AOCI** (P14) | Index + dữ liệu | Zenodo 10.5281/zenodo.19677251 | `Not verified` | Node/Go/TS | Có scoring script (theo paper) | 3 LLM + Opus judge | `Not verified` | Partially (có xung đột lợi ích) |
| **SemRef** (P26) | Phương pháp recovery | [Zenodo 16150876](https://zenodo.org/records/16150876) | `Not verified` | Java/C/C++ | `Not verified` | GPT-4o-mini (~$2.72 cho Chromium) | `Not verified` | Partially reproducible |
| **arch-eval-benchmark** (P27) | Benchmark kiến trúc | [GitHub](https://github.com/panrusheng/arch-eval-benchmark) | CC0-1.0 | 8 project | `Not verified` | — | — | Dataset available, evaluation `Not verified` |
| **Stale context harness** (P13) | Harness + 17 mẫu | Không có URL công khai | — | Python | Có trong artifact chưa công bố | Qwen2.5-Coder-7B, gpt-4.1-mini | Thấp (nếu có artifact) | **Paper only** (tự xây lại được vì quy mô nhỏ) |
| **FeatLens** (P12) | Phương pháp | Không có URL | — | Python | — | DeepSeek-V3.2, GPT-5-mini | — | Paper only |
| **CODEFILTER** (P11) | Phương pháp | Không thấy link | — | Python | — | Huấn luyện 4×A100 | — | Paper only |
| **RepoEviQA** (P21) | Benchmark | Không thấy link | — | 5 ngôn ngữ | — | — | — | Paper only |
| **DependEval** (P08) | Benchmark | [GitHub](https://github.com/ink7-sudo/DependEval) (từ footnote paper) | GitHub API: không nhận diện | 8 ngôn ngữ | EMR, graph F1; Multi-file Editing dùng LLM judge | LLM API cho model và judge | `Not verified` | Partially reproducible |

## Chi tiết các baseline ứng viên quan trọng nhất

Ba mục dưới được chọn vì gắn với các [gap candidate](05-ung-vien-gap.md) và có chi phí thấp nhất theo tài liệu.

### Baseline: ARB với BM25 / lexical / RepoMap

- Ngày kiểm tra / người kiểm tra: 2026-12-11 / agent (chỉ đọc README và paper)
- Paper: Agent Retrieval Bench, 2026, arXiv 2607.24882 (preprint)
- Source code: https://github.com/eyuansu62/agent-retrieval-bench (commit: chưa ghi, push gần nhất 2026-10-27)
- Benchmark / dataset: HF `eyuansu71/agent_retrieval_bench`, 5 bản phát hành theo subset, có checksum
- Input / Output: tín hiệu workflow + corpus repository tại base commit → danh sách file có thứ hạng, hoặc từ chối
- Dependencies: Python ≥ 3.10, `pip install -e .`; extra `[embedding]` cho model embedding
- Phần cứng / thời gian chạy / chi phí: baseline lexical không cần GPU (theo README); dung lượng corpus ~392K file / 7.9M chunk: dung lượng tải `Unknown`
- Evaluation metrics: Recall@k, MRR, BCY@4k–32k, selective success@20
- Khác biệt giữa paper và implementation: README ghi RepoMap đã được sửa thành deterministic sau khi paper công bố, điểm RepoMap trong paper "may differ" khi chạy lại
- Kết quả: **Not run**
- Bằng chứng: —
- Phân tích lỗi / phương án thay thế: nếu embedding lớn không chạy được, dùng jina-code-embeddings-0.5b (0.5B tham số) như paper

### Baseline: SWE-QA (direct / RAG / agent)

- Ngày kiểm tra: 2026-12-11 (README)
- Paper: SWE-QA, Findings of ACL 2026
- Source code: https://github.com/peng-weihan/SWE-QA-Bench
- Benchmark / dataset: HF `swe-qa/SWE-QA-Benchmark`; `clone_repos.sh` checkout repo tại commit cố định
- Dependencies: Python 3.12, `uv`; `uv sync --extra baseline`
- Phần cứng / chi phí: **OpenAI API bắt buộc**, Voyage AI cho RAG; chi phí `Unknown`. Tham chiếu: P15 báo $0.32–$0.74 mỗi câu đúng với Gemini/Qwen
- Khác biệt: bản ACL có 720 câu / 15 repo; 576 câu / 12 repo là v1 (P05 Sec. 2.4–2.5). Judge trong paper là Claude Sonnet 4.5, chấm 5 lần
- Kết quả: **Not run**
- Phương án thay thế: chạy trên một tập con (ví dụ 2–3 repo) với model rẻ; dùng judge rẻ hơn nhưng phải đo đồng thuận với người

### Baseline: Stale-context diagnostic (tự xây lại theo P13)

- Paper: 2605.14478 (submitted IST)
- Source code: **không có URL công khai**; paper mô tả `experiments/stale_repo_rag_pilot/` và file `data/curated_v3_neutralized.jsonl`
- Input / Output: prompt hoàn thành lời gọi wrapper + snippet stale/current → code; oracle regex
- Phần cứng: Qwen2.5-Coder-7B-Instruct (chạy được trên GPU tầm trung hoặc qua API), gpt-4.1-mini
- Kết quả: **Not run**
- Phương án: liên hệ tác giả xin artifact, hoặc tự khai thác lại cặp commit cha/con từ 5 repo đã nêu (quy mô 17 mẫu nên tự xây là khả thi)

## Ghi chú về độ tin cậy

- License đọc từ GitHub API (`license.spdx_id`). `NOASSERTION` hoặc `null` **không** có nghĩa là không có license; phải mở file LICENSE.
- Số star chỉ ghi để tham khảo hoạt động, **không** dùng để đánh giá giá trị nghiên cứu.
- Repo có ít hoặc không có star (IssueLoc-Bench 0, Codetrip 0, RepoShapley 1) chưa có ai kiểm chứng độc lập: rủi ro tái lập cao hơn.
