#!/usr/bin/env python3
"""Độ nhạy của L1 (R2ABench, protocol v2) theo judge ghép node.
Với mỗi case: (1) chấm offline bằng cache gpt-5.4-mini đã phát hành; (2) chấm lại với judge Claude qua proxy.
Cache mới ghi vào out_dir, không đụng file phát hành. Chạy với cwd = gốc R2ABench.
Dùng: r2abench_judge_sensitivity.py <out_dir> <proxy_base_url> <n_per_dataset> [seed]
"""
import csv, json, random, subprocess, sys
from pathlib import Path
out, url, n = Path(sys.argv[1]).resolve(), sys.argv[2], int(sys.argv[3]); seed = int(sys.argv[4]) if len(sys.argv) > 4 else 7
out.mkdir(parents=True, exist_ok=True)
rows = [r for r in csv.DictReader(open("Results/manifest.csv")) if r["model_id"] == "claude-sonnet-4-6"
        and r["workflow"] == "direct" and r["l0_valid"] == "True" and r["alignment_path"]]
random.seed(seed)
PY = sys.executable
pick, skipped = [], []
for d in ("E-R2A", "G-R2A"):
    pool = [x for x in rows if x["dataset"] == d]; random.shuffle(pool); k = 0
    for r in pool:
        if k == n: break
        o1 = out / f"{r['id']}_gpt.json"
        subprocess.run([PY, "-B", "evaluation_script/l1_structural.py", "--pred", r["pred_path"], "--gt", r["ref_path"],
                        "--requirements", r["requirements_path"], "--alignment-cache", r["alignment_path"],
                        "--llm-model", "gpt-5.4-mini", "--out", str(o1)], check=True, capture_output=True)
        if (json.loads(o1.read_text()).get("l1_comparable_reference_edge_count") or 0) > 0:
            pick.append(r); k += 1
        else:
            skipped.append(r["id"])
print("skipped (no comparable reference edges):", len(skipped), flush=True)
res = []
for r in pick:
    base = ["--pred", r["pred_path"], "--gt", r["ref_path"], "--requirements", r["requirements_path"]]
    o1, o2 = out / f"{r['id']}_gpt.json", out / f"{r['id']}_claude.json"
    p = subprocess.run([PY, "-B", "evaluation_script/l1_structural.py", *base, "--enable-judge",
                        "--alignment-cache", str(out / f"{r['id']}_alignment_claude.json"),
                        "--llm-model", "claude-sonnet-via-cli", "--llm-base-url", url, "--llm-api-key-env", "PROXY_KEY",
                        "--out", str(o2)], capture_output=True, text=True, env={"PROXY_KEY": "unused", "PATH": "/usr/bin:/bin"})
    a = json.loads(o1.read_text())
    b = json.loads(o2.read_text()) if o2.exists() else {"error": p.stderr[-300:]}
    def g(d, k):
        for src in (d, d.get("metrics", {}) if isinstance(d.get("metrics"), dict) else {}):
            if k in src: return src[k]
    row = {"id": r["id"], "dataset": r["dataset"], "sample": r["sample_id"]}
    for k in ("l1_node_coverage", "l1_edge_precision", "l1_edge_recall", "l1_edge_f1"):
        row[k + "_gpt"], row[k + "_claude"] = g(a, k), g(b, k)
    if "error" in b: row["claude_error"] = b["error"]
    res.append(row); print(json.dumps(row), flush=True)
(out / "summary.json").write_text(json.dumps({"seed": seed, "skipped_no_ref_edges": skipped, "rows": res}, indent=1))
