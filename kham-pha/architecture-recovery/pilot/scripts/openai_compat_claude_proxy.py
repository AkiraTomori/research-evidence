#!/usr/bin/env python3
"""Proxy cục bộ tương thích OpenAI /chat/completions -> `claude -p` (subscription).

Dùng để chạy artifact gọi endpoint OpenAI-compatible (R2ABench direct.py, L1 judge) mà không sửa code của họ.
- message role=system -> --system-prompt; các message còn lại nối thành prompt.
- response_format json_schema -> --json-schema; trả structured_output dạng chuỗi JSON.
- temperature bị bỏ qua (CLI không hỗ trợ). Model luôn là sonnet; tên model trong request chỉ ghi log.
Mỗi request ghi một dòng vào log JSONL (thời gian, chi phí quy đổi, usage).
Dùng: openai_compat_claude_proxy.py <port> <log.jsonl>
"""
import json, subprocess, sys, tempfile, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PORT, LOG = int(sys.argv[1]), sys.argv[2]

class H(BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        msgs = body.get("messages", [])
        def text(c): return c if isinstance(c, str) else "\n".join(p.get("text", "") for p in c)
        system = "\n\n".join(text(m["content"]) for m in msgs if m["role"] in ("system", "developer"))
        prompt = "\n\n".join(text(m["content"]) for m in msgs if m["role"] not in ("system", "developer"))
        cmd = ["claude", "-p", "--model", "sonnet", "--output-format", "json", "--no-session-persistence",
               "--strict-mcp-config", "--setting-sources", "", "--tools", ""]
        if system: cmd += ["--system-prompt", system]
        rf = body.get("response_format") or {}
        if rf.get("type") == "json_schema":
            cmd += ["--json-schema", json.dumps(rf["json_schema"].get("schema", rf["json_schema"]))]
        t0 = time.time()
        p = subprocess.run(cmd, input=prompt, capture_output=True, text=True, cwd=tempfile.gettempdir())
        try: r = json.loads(p.stdout)
        except Exception: r = {"is_error": True, "result": p.stdout[-500:]}
        content = json.dumps(r["structured_output"]) if r.get("structured_output") is not None else r.get("result", "")
        with open(LOG, "a") as f:
            f.write(json.dumps({"t": time.strftime("%FT%TZ", time.gmtime()), "req_model": body.get("model"),
                                "schema": bool(rf), "rc": p.returncode, "is_error": r.get("is_error"),
                                "seconds": round(time.time() - t0, 1), "cost_usd_equiv": r.get("total_cost_usd"),
                                "usage": r.get("usage")}) + "\n")
        if p.returncode or r.get("is_error"):
            self.send_response(500); self.end_headers(); self.wfile.write(json.dumps({"error": str(r)[:500]}).encode()); return
        out = {"id": "proxy", "object": "chat.completion", "model": body.get("model"),
               "choices": [{"index": 0, "message": {"role": "assistant", "content": content}, "finish_reason": "stop"}]}
        data = json.dumps(out).encode()
        self.send_response(200); self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data))); self.end_headers(); self.wfile.write(data)

ThreadingHTTPServer(("127.0.0.1", PORT), H).serve_forever()
