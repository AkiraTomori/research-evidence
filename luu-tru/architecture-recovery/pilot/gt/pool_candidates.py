"""Gộp cạnh ứng viên cho việc gán nhãn mù (thử trên MediaStore).

Nguồn: ứng viên của build_gt.py (PCM, answer key, B1/B2 drift + recovery, quét code),
cộng cạnh dự đoán của CIAO, ArchView, Code of Theseus (suy từ score: TP = GT verified - FN, cộng FP),
cộng mẫu ngẫu nhiên (seed cố định) từ các cặp có hướng chưa ai đề xuất, giữa các component có code.
File nhãn cho người gán (labeling_sheet.csv) KHÔNG chứa nguồn hay status của bộ kiểm.
Chạy: python3 pool_candidates.py  (từ thư mục pilot/gt)
"""
import csv, json, random, re
from pathlib import Path

HERE = Path(__file__).parent
OUT = HERE / "out/mediastore"
SEED, N_RANDOM = 20261223, 20

comps = json.load(open(HERE / "../runs-ardoco/mediastore/gt_pcm.json"))["components"]
gt = json.load(open(OUT / "gt_edges.json"))["edges"]
verified = {e["edge"] for e in gt if e["status"] == "verified"}

pool = {}  # edge -> set(sources)
for e in gt:
    pool.setdefault(e["edge"], set()).update(e["sources"] or ["chi_code_scan"])
    pool[e["edge"]].add("verifier:" + e["status"])

def from_score(path, name):
    txt = Path(path).read_text()
    lists = {k: re.findall(r"'([^']+)'", v) for k, v in re.findall(r"^(FP|FN): (\[.*\])", txt, re.M)}
    pred = (verified - set(lists["FN"])) | set(lists["FP"])
    for edge in pred:
        pool.setdefault(edge, set()).add(name)

from_score(HERE / "../runs-ardoco/mediastore/CIAO-r1/score.txt", "CIAO")
from_score(HERE / "../runs-ardoco/mediastore/ArchView-r1/score.txt", "ArchView")
from_score(HERE / "../theseus/score_mediastore.txt", "Theseus")

# Chỉ bốc ngẫu nhiên giữa các component có file code trong gold standard ArDoCo;
# component không có code (DownloadLoadBalancer, ParallelWatermarking, FileStorage) cho nhãn "không" hiển nhiên.
gs = (HERE / "../../../../artifacts/ardoco_benchmark/mediastore/goldstandards/goldstandard_sam_2016-code_2016.csv").read_text()
owned = sorted({l.split(",")[1].removeprefix("Component: ") for l in gs.splitlines()[1:] if ",Component: " in l})
all_pairs = [f"{a}->{b}" for a in comps for b in comps if a != b]
owned_pairs = [f"{a}->{b}" for a in owned for b in owned if a != b]
rest = sorted(set(owned_pairs) - set(pool))
rnd = random.Random(SEED).sample(rest, N_RANDOM)

rows = []
for edge in sorted(pool):
    rows.append({"edge": edge, "stratum": "proposed", "sources": sorted(pool[edge])})
for edge in sorted(rnd):
    rows.append({"edge": edge, "stratum": "random", "sources": []})

json.dump({"seed": SEED, "n_components": len(comps), "n_pairs": len(all_pairs), "owned_components": owned, "n_owned_pairs": len(owned_pairs),
           "n_proposed": len(pool), "n_unproposed_owned": len(rest), "n_random": N_RANDOM,
           "rows": rows}, open(OUT / "candidate_pool.json", "w"), indent=1, ensure_ascii=False)

# Phiếu gán nhãn mù: xáo thứ tự, bỏ nguồn và status.
blind = [r["edge"] for r in rows]
random.Random(SEED + 1).shuffle(blind)
with open(OUT / "labeling_sheet.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["id", "source", "target", "label(yes/no/unsure)", "evidence(file:line)", "note"])
    for i, edge in enumerate(blind, 1):
        a, b = edge.split("->")
        w.writerow([i, a, b, "", "", ""])

by_src = {}
for r in rows:
    for s in r["sources"]:
        by_src[s] = by_src.get(s, 0) + 1
print(f"components={len(comps)} owned={len(owned)} pairs={len(all_pairs)} owned_pairs={len(owned_pairs)} proposed={len(pool)} unproposed_owned={len(rest)} random={N_RANDOM}")
for s, n in sorted(by_src.items()):
    print(f"  {s:32s} {n}")
for r in rows:
    if r["stratum"] == "proposed":
        print(f"  {r['edge']:36s} {','.join(r['sources'])}")
