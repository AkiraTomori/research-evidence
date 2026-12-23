"""Agent server cho Web-Bench (agentMode "http"), gọi Claude Code headless.

Cùng hợp đồng với agents/server của Web-Bench: POST /agent nhận {files, task, error},
ghi files vào một thư mục làm việc mới, chạy agent, đọc lại files và trả về.
Khác bản gốc ở hai chỗ:
- Không có giới hạn 60 giây (bản gốc giết lệnh sau 60 giây).
- Gửi header ngay và gửi khoảng trắng định kỳ, để fetch của Node không hết thời gian chờ
  (mặc định 300 giây) khi agent chạy lâu. res.json() bỏ qua khoảng trắng đầu.

Claude Code chỉ được dùng công cụ đọc/ghi file trong thư mục làm việc, không chạy lệnh,
giống Web-Agent của paper (LLM sửa file, harness tự build và test).

Chạy: python3 claude_agent_server.py <work_dir> <log_jsonl> [model]
"""
import json
import os
import subprocess
import sys
import threading
import time
import uuid
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

WORK_DIR, LOG = sys.argv[1], sys.argv[2]
MODEL = sys.argv[3] if len(sys.argv) > 3 else "sonnet"
TIMEOUT_S = 900
IGNORE_DIRS = {"node_modules", ".next", "dist", "build", ".git", "__pycache__", "coverage"}

PROMPT_HEAD = (
    "You are working in the root directory of a web project (the current directory). "
    "Implement the task below by editing or creating files in this directory.\n\n"
)


def build_prompt(task, error):
    p = PROMPT_HEAD + "# Task\n" + task + "\n"
    if error:
        p += "\n# Error Context\n" + error + "\n"
    return p


def write_files(ws, files):
    for rel, content in files.items():
        safe = os.path.normpath(rel)
        if safe.startswith("..") or os.path.isabs(safe):
            continue
        full = os.path.join(ws, safe)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, "w", encoding="utf-8") as f:
            f.write(content)


def read_files(ws):
    out = {}
    for root, dirs, names in os.walk(ws):
        dirs[:] = [d for d in dirs if d not in IGNORE_DIRS and not d.startswith(".")]
        for n in names:
            if n.startswith("."):
                continue
            full = os.path.join(root, n)
            try:
                with open(full, "r", encoding="utf-8") as f:
                    out[os.path.relpath(full, ws)] = f.read()
            except (UnicodeDecodeError, OSError):
                pass
    return out


def run_claude(ws, prompt):
    cmd = [
        "claude", "-p", prompt, "--model", MODEL, "--output-format", "json",
        "--no-session-persistence", "--strict-mcp-config", "--setting-sources", "",
        "--max-budget-usd", "3",
        "--tools", "Read,Write,Edit,Glob,Grep",
        "--allowedTools", "Read", "Glob", "Grep", "Edit(./**)", "Write(./**)",
    ]
    t0 = time.time()
    try:
        r = subprocess.run(cmd, cwd=ws, capture_output=True, text=True, timeout=TIMEOUT_S)
        return r.returncode, r.stdout, r.stderr, time.time() - t0
    except subprocess.TimeoutExpired:
        return -1, "", f"timeout {TIMEOUT_S}s", time.time() - t0


class H(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def do_POST(self):
        req = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        tid = time.strftime("%Y%m%d-%H%M%S-") + uuid.uuid4().hex[:6]
        ws = os.path.join(WORK_DIR, tid)
        os.makedirs(ws)
        write_files(ws, req.get("files") or {})
        prompt = build_prompt(req.get("task", ""), req.get("error"))

        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        done = threading.Event()

        def beat():
            while not done.wait(60):
                try:
                    self.wfile.write(b" ")
                    self.wfile.flush()
                except OSError:
                    return

        threading.Thread(target=beat, daemon=True).start()
        start = time.strftime("%Y-%m-%dT%H:%M:%S")
        code, out, err, dur = run_claude(ws, prompt)
        done.set()

        cost = turns = None
        try:
            j = json.loads(out)
            cost, turns = j.get("total_cost_usd"), j.get("num_turns")
        except (ValueError, TypeError):
            pass
        with open(LOG, "a", encoding="utf-8") as f:
            f.write(json.dumps({"taskId": tid, "start": start, "dur_s": round(dur, 1),
                                "exit": code, "cost_usd": cost, "turns": turns,
                                "has_error_ctx": bool(req.get("error")),
                                "task_head": req.get("task", "")[:80]}) + "\n")
        resp = {"taskId": tid, "files": read_files(ws), "trajectory": out[-20000:],
                "stdout": out[-20000:], "stderr": err[-5000:], "exit_code": code,
                "error": None if code == 0 else err[-2000:], "start_time": start,
                "end_time": time.strftime("%Y-%m-%dT%H:%M:%S")}
        self.wfile.write(json.dumps(resp).encode())


if __name__ == "__main__":
    os.makedirs(WORK_DIR, exist_ok=True)
    ThreadingHTTPServer(("127.0.0.1", 8000), H).serve_forever()
