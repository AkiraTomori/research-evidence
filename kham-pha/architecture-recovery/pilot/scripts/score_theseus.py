#!/usr/bin/env python3
"""Chấm mũi tên Code of Theseus (sơ đồ C4 Container, khối mermaid đầu tiên sau '# Containers') với GT verified.
Ánh xạ alias -> component GT viết tay (MAP). Alias không có trong MAP bị bỏ qua.
Dùng: score_theseus.py <c4.md> <gt_edges.json> <project>
"""
import json, re, sys
MAP = {
 "mediastore": {"facade": "Facade", "um": "UserManagement", "udb": "UserDBAdapter", "mm": "MediaManagement",
                "ma": "MediaAccess", "pk": "Packaging", "cache": "Cache", "re": "Reencoding",
                "tw": "TagWatermarking", "aw": "AudioWatermarking", "db": "DB"},
 "teastore": {"webui": "WebUI", "auth": "Auth", "image": "ImageProvider", "recommender": "Recommender",
              "persistence": "Persistence", "registry": "Registry"},
}
doc, gtf, proj = sys.argv[1:4]
txt = open(doc).read()
sec = txt[txt.index("# Containers"):]
block = re.search(r"```mermaid(.*?)```", sec, re.S).group(1)
m = MAP[proj]
pred = {f"{m[a]}->{m[b]}" for a, b in re.findall(r"Rel\(\s*(\w+)\s*,\s*(\w+)", block) if a in m and b in m and m[a] != m[b]}
gt = json.load(open(gtf))["edges"]; comps = set(m.values())
ver = {e["edge"] for e in gt if e["status"].startswith("verified") and all(x in comps for x in e["edge"].split("->"))}
tp = pred & ver
print(f"{proj}: pred={len(pred)} gt_verified_in_scope={len(ver)} TP={len(tp)} P={len(tp)/max(len(pred),1):.2f} R={len(tp)/max(len(ver),1):.2f}")
print("FP:", sorted(pred - ver)); print("FN:", sorted(ver - pred))
