#!/usr/bin/env python3
"""Chấm mũi tên CIAO (section 3.1, PlantUML) với GT verified (gt/out/<p>/gt_edges.json).
Ánh xạ alias -> component GT viết tay (MAP bên dưới), alias không có trong MAP bị bỏ qua (không tính FP).
Interface `() "I" as I` + `I -- X` được quy về component cung cấp X.
Dùng: score_ciao.py <documentation.md> <gt_edges.json> <project>
"""
import json, re, sys
MAP = {
 "mediastore": {"FAC": "Facade", "UM": "UserManagement", "UDA": "UserDBAdapter", "MM": "MediaManagement",
                "MA": "MediaAccess", "PK": "Packaging", "CA": "Cache", "RE": "Reencoding",
                "TW": "TagWatermarking", "AW": "AudioWatermarking", "DB": "DB"},
 "teastore": {"webui": "WebUI", "auth": "Auth", "image": "ImageProvider", "reco": "Recommender",
              "pers": "Persistence", "registry": "Registry"},
}
doc, gtf, proj = sys.argv[1:4]
txt = open(doc).read()
uml = re.search(r"@startuml.*?@enduml", txt, re.S).group(0)  # sơ đồ đầu tiên của section 3.1
m = MAP[proj]
prov = {}
for a, b in re.findall(r"^\s*(\w+)\s+--\s+(\w+)\s*$", uml, re.M):
    prov[a] = b
pred = set()
for a, arrow, b in re.findall(r"^\s*(\w+)\s+(-->|\.\.>|->)\s+(\w+)", uml, re.M):
    b = prov.get(b, b)
    if a in m and b in m and m[a] != m[b]:
        pred.add(f"{m[a]}->{m[b]}")
gt = json.load(open(gtf))["edges"]
comps = set(m.values())
ver = {e["edge"] for e in gt if e["status"].startswith("verified")
       and all(x in comps for x in e["edge"].split("->"))}
tp = pred & ver
print(f"{proj}: pred={len(pred)} gt_verified_in_scope={len(ver)} TP={len(tp)} "
      f"P={len(tp)/max(len(pred),1):.2f} R={len(tp)/max(len(ver),1):.2f}")
print("FP:", sorted(pred - ver)); print("FN:", sorted(ver - pred))
print("GT ngoài phạm vi alias (bỏ qua):",
      sorted(e["edge"] for e in gt if e["status"].startswith("verified")) and
      sorted({e["edge"] for e in gt if e["status"].startswith("verified")} - ver))
