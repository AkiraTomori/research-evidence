#!/usr/bin/env python3
"""Chạy pipeline ArchView (artifact gốc) bằng subscription.

Giữ nguyên: hàm extract_contents / chunk_text và 2 prompt tóm tắt (Summary_extraction.py);
prompt_builder và vòng sửa lỗi tối đa 3 lần (viewGeneration.py, cấu hình ArchView/Claude_3.5_Sonnet).
Thay đổi (ghi trong meta.json):
  - Gemini 2.0 Flash (tóm tắt) và claude-3-5-sonnet (sinh view) -> `claude -p --model sonnet`, không tool;
    không đặt được temperature 0.7 / max_tokens 1024 qua CLI.
  - Repo lấy từ thư mục cục bộ thay vì git clone.
  - Metadata view (trong paper lấy từ chú thích của ảnh GT) không có cho MediaStore/TeaStore:
    dùng một bộ metadata cố định "component view" (METADATA bên dưới).
  - Code Python do LLM sinh được chạy trong Docker (`archview-render`, --network none) thay vì chạy trực tiếp.
Dùng: run_archview_subscription.py <archview_experiments_dir> <repo_dir> <repo_name> <out_dir>
"""
import importlib.util, json, os, shutil, subprocess, sys, tempfile, time, types
from pathlib import Path

exp, repo, name, out = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(), sys.argv[3], Path(sys.argv[4]).resolve()
out.mkdir(parents=True, exist_ok=True)
calls = []

def claude(prompt, system=None):
    cmd = ["claude", "-p", "--model", "sonnet", "--output-format", "json", "--no-session-persistence",
           "--strict-mcp-config", "--setting-sources", "", "--tools", ""]
    if system:
        cmd += ["--system-prompt", system]
    t0 = time.time()
    p = subprocess.run(cmd, input=prompt, capture_output=True, text=True, cwd=tempfile.gettempdir())
    r = json.loads(p.stdout or "{}")
    calls.append({"rc": p.returncode, "seconds": round(time.time() - t0, 1), "cost_usd_equiv": r.get("total_cost_usd"),
                  "usage": r.get("usage"), "is_error": r.get("is_error")})
    if p.returncode or r.get("is_error"):
        raise RuntimeError(f"claude rc={p.returncode}: {p.stderr[-300:]} {str(r)[:300]}")
    return r["result"]

# --- stub google.generativeai so Summary_extraction imports unchanged ---
class _Resp:
    def __init__(self, t): self.text = t
class _Model:
    def __init__(self, *_a, **_k): pass
    def generate_content(self, parts, generation_config=None):
        return _Resp(claude("\n".join(parts)))
genai = types.ModuleType("google.generativeai"); genai.configure = lambda **k: None; genai.GenerativeModel = _Model
google = types.ModuleType("google"); google.generativeai = genai
sys.modules["google"] = google; sys.modules["google.generativeai"] = genai
os.environ.setdefault("CLAUDE_API_KEY", "unused-subscription-run")

def load(path, mod):
    spec = importlib.util.spec_from_file_location(mod, path); m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m); return m

summ = load(exp / "Repo_Summary_Extraction" / "Summary_extraction.py", "av_summary")
work = Path(tempfile.mkdtemp())
local = work / name
shutil.copytree(repo, local, ignore=shutil.ignore_patterns(".git"))
summ.clone_repository = lambda link: str(local)
summary = summ.get_chatgpt_response(f"https://github.com/local/{name}")
(out / "summary.md").write_text(summary)

METADATA = {
    "Repository Name": name, "summary": summary,
    "Concern": "Show the main components of the system and the dependencies between them",
    "Behavior": "Static structure: which component calls or depends on which other component",
    "Granularity": "component", "Components Nature": "components / services / modules",
    "Connectors Nature": "method calls, interface dependencies, REST calls",
    "QAs": "maintainability", "Architecture Scope": "entire system",
    "Architectural Notation": "boxes_and_arrows", "Architectural Styles": "as implemented in the repository",
    "Shapes": "rectangles", "Colored?": "no", "Connectors Direction": "unidirectional",
    "Legend?": "no", "Nested Components?": "no", "Explicit Ports/Interfaces?": "no", "Explicit Connectors?": "yes",
}

code_dir = exp / "promptTechniques" / "ArchView" / "Claude_3.5_Sonnet" / "Code"
os.chdir(code_dir)  # prompt_builder đọc diagrams_import_reference.txt theo đường dẫn tương đối
vg = load(code_dir / "viewGeneration.py", "av_viewgen")
os.chdir(work)  # các file sinh ra (approach_claude_python/, error.log) nằm trong thư mục tạm
shutil.copy(code_dir / "diagrams_import_reference.txt", work / "diagrams_import_reference.txt")

vg.view_generator = lambda system_prompt, user_prompt: claude(user_prompt, system=system_prompt)
attempts = []
def docker_compiler(repo_name, input_path, output_dir="./approach_claude_python_images"):
    os.makedirs(output_dir, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=work) as td:
        shutil.copy(input_path, Path(td) / "view.py")
        r = subprocess.run(["docker", "run", "--rm", "--network", "none", "-v", f"{td}:/out", "archview-render",
                            "python3", "/out/view.py"], capture_output=True, text=True, timeout=300)
        gen = [f for f in Path(td).iterdir() if f.name != "view.py"]
        ok = r.returncode == 0 and bool(gen)
        attempts.append({"ok": ok, "stderr": r.stderr[-500:]})
        if not ok:
            return False, r.stderr or "Script ran successfully but generated no output file."
        for f in gen:
            shutil.copy(f, out / f.name)
        return True, str(gen[0])
vg.code_compiler = docker_compiler
failed = vg.process_view(name, METADATA)
for f in (work / "approach_claude_python").glob("*.py"):
    shutil.copy(f, out / "view.py")
(out / "meta.json").write_text(json.dumps({
    "repo": str(repo), "name": name, "date": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
    "model": "claude sonnet via claude -p", "original_models": ["gemini-2.0-flash", "claude-3-5-sonnet-20241022"],
    "metadata_fixed": {k: v for k, v in METADATA.items() if k != "summary"}, "failed_after_3": bool(failed),
    "render_attempts": attempts, "calls": calls,
    "claude_version": subprocess.run(["claude", "--version"], capture_output=True, text=True).stdout.strip()}, indent=1))
shutil.rmtree(work, ignore_errors=True)
print("done", name, "failed" if failed else "ok", sum(c["cost_usd_equiv"] or 0 for c in calls))
