#!/usr/bin/env python3
"""Chạy CIAO (artifact gốc) bằng subscription: thay đúng hàm gọi OpenAI bằng `claude -p`.

Giữ nguyên: prompt.json, cách dựng system/assistant/user message, repomix flatten.
Thay đổi (ghi trong meta.json):
  - model: GPT-5 -> claude sonnet (qua `claude -p`, không tool)
  - repomix include: thêm **/*.java (cấu hình gốc chỉ có py/html/css/js)
  - chỉ chạy các section được chọn (mặc định 3.1 và 4)
  - prefill assistant không có trong CLI -> đặt assistant_payload ở đầu user message
Dùng: python3 run_ciao_subscription.py <ciao_system_dir> <repo_dir> <out_dir> [sections...]
"""
import asyncio, importlib.util, json, os, shutil, subprocess, sys, tempfile, time
from pathlib import Path

ciao_dir, repo, out = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(), Path(sys.argv[3]).resolve()
sections = sys.argv[4:] or ["3.1", "4"]
out.mkdir(parents=True, exist_ok=True)

work = Path(tempfile.mkdtemp(dir=os.environ.get("TMPDIR", "/tmp")))
for f in ("main.py", "prompt.json", "repomix.config.json"):
    shutil.copy(ciao_dir / f, work / f)
cfg = json.loads((work / "repomix.config.json").read_text())
cfg["include"] = cfg["include"] + ["**/*.java"]
# Thêm 2026-12-23 (bản CIAO-adapted cho repo lớn, ghi vào meta.json): CIAO_INCLUDE thay danh sách include,
# CIAO_TOKEN_LIMIT thay ngưỡng TOKEN_LIMIT=400_000 của CIAO. Không đặt hai biến này thì hành vi như cũ.
if os.environ.get("CIAO_INCLUDE"):
    cfg["include"] = os.environ["CIAO_INCLUDE"].split(",")
if os.environ.get("CIAO_IGNORE_EXTRA"):  # vd. "**/src/test/**": mẫu gốc chỉ bỏ tests/** và **/Test/**
    cfg["ignore"]["customPatterns"] = cfg["ignore"]["customPatterns"] + os.environ["CIAO_IGNORE_EXTRA"].split(",")
(work / "repomix.config.json").write_text(json.dumps(cfg, indent=2))

os.environ.setdefault("OPENAI_API_KEY", "unused-subscription-run")
spec = importlib.util.spec_from_file_location("ciao_main", work / "main.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
orig_limit = m.TOKEN_LIMIT
if os.environ.get("CIAO_TOKEN_LIMIT"):
    m.TOKEN_LIMIT = int(os.environ["CIAO_TOKEN_LIMIT"])

calls = []

async def call_claude(messages, model, **_):
    system = "\n\n".join(x["content"] for x in messages if x["role"] == "system")
    user = "\n\n".join(x["content"] for x in messages if x["role"] in ("assistant", "user"))
    t0 = time.time()
    p = await asyncio.create_subprocess_exec(
        "claude", "-p", "--model", "sonnet", "--output-format", "json", "--no-session-persistence",
        "--strict-mcp-config", "--setting-sources", "", "--tools", "", "--system-prompt", system,
        stdin=asyncio.subprocess.PIPE, stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.PIPE,
        cwd=str(work))
    so, se = await p.communicate(user.encode())
    r = json.loads(so.decode() or "{}")
    calls.append({"rc": p.returncode, "seconds": round(time.time() - t0, 1),
                  "usage": r.get("usage"), "cost_usd_equiv": r.get("total_cost_usd"),
                  "is_error": r.get("is_error"), "stderr": se.decode()[-300:]})
    if p.returncode or r.get("is_error"):
        raise RuntimeError(f"claude rc={p.returncode} {se.decode()[-300:]} {str(r)[:300]}")
    return r["result"]

m.call_openai_with_retry = call_claude

async def run():
    os.chdir(work)
    proc = subprocess.run(["npx", "-y", "repomix@1.19.0", str(repo), "-c", str(work / "repomix.config.json"),
                           "-o", str(work / "full_code.txt")], capture_output=True, text=True)
    if proc.returncode:
        sys.exit(proc.stderr)
    code = (work / "full_code.txt").read_text()
    mem = json.loads((work / "prompt.json").read_text())
    sem = asyncio.Semaphore(2)
    chosen = [(sid, sp) for sid, sp in m.walk(mem["doc_template"]) if sid in sections]
    res = await asyncio.gather(*[m.generate_section(sid, sp, code, mem["user_profile"], mem["global_guidelines"],
                                                    mem["md_safety"], sem) for sid, sp in chosen])
    (out / "documentation.md").write_text("\n\n".join(filter(None, res)))
    (out / "meta.json").write_text(json.dumps({
        "repo": str(repo), "sections": sections, "flattened_chars": len(code),
        "flattened_tokens_cl100k": m.prompt_token_count(code), "model": "claude sonnet via claude -p",
        "original_model": m.MODEL_NAME, "repomix": "1.19.0", "include": cfg["include"],
        "token_limit": m.TOKEN_LIMIT, "token_limit_original": orig_limit, "ignore_custom": cfg["ignore"]["customPatterns"],
        "date": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "claude_version": subprocess.run(["claude", "--version"], capture_output=True, text=True).stdout.strip(),
        "calls": calls}, indent=1))

asyncio.run(run())
shutil.rmtree(work)
