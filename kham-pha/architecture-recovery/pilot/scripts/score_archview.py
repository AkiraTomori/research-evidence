#!/usr/bin/env python3
"""Chấm mũi tên ArchView (code graphviz `g.edge('a','b')` trong view.py) với GT verified.
Ánh xạ node id -> component GT viết tay (MAP). Node không có trong MAP bị bỏ qua.
Chấm chặt: cạnh đi qua node trung gian không ánh xạ (ví dụ thư viện registryclient) không được tính bắc cầu.
Dùng: score_archview.py <view.py> <gt_edges.json> <project>
"""
import json, re, sys
MAP = {
 "mediastore": {"facade": "Facade", "user": "UserManagement", "userdb": "UserDBAdapter", "media": "MediaManagement",
                "access": "MediaAccess", "packaging": "Packaging", "cache": "Cache", "reenc": "Reencoding",
                "tagwm": "TagWatermarking", "audiowm": "AudioWatermarking", "db": "DB"},
 "teastore": {"webui": "WebUI", "auth": "Auth", "img": "ImageProvider", "rec": "Recommender",
              "pers": "Persistence", "reg": "Registry"},
}
code, gtf, proj = sys.argv[1:4]
m = MAP[proj]
pred = {f"{m[a]}->{m[b]}" for a, b in re.findall(r"\.edge\(\s*'(\w+)'\s*,\s*'(\w+)'", open(code).read())
        if a in m and b in m and m[a] != m[b]}
gt = json.load(open(gtf))["edges"]; comps = set(m.values())
ver = {e["edge"] for e in gt if e["status"].startswith("verified") and all(x in comps for x in e["edge"].split("->"))}
tp = pred & ver
print(f"{proj}: pred={len(pred)} gt_verified_in_scope={len(ver)} TP={len(tp)} P={len(tp)/max(len(pred),1):.2f} R={len(tp)/max(len(ver),1):.2f}")
print("FP:", sorted(pred - ver)); print("FN:", sorted(ver - pred))
