"""Tạo config cho build_gt.py: (1) component = module Maven, (2) component = class (FQN). Chỉ code main."""
import os, re, csv, json, sys
R = sys.argv[1]; W = os.path.dirname(os.path.abspath(__file__))
MOD = {"assembly": "apollo-assembly", "cs": "apollo-configservice", "admin": "apollo-adminservice", "portal": "apollo-portal",
       "biz": "apollo-biz", "common": "apollo-common", "aannot": "apollo-audit/apollo-audit-annotation",
       "aapi": "apollo-audit/apollo-audit-api", "aimpl": "apollo-audit/apollo-audit-impl",
       "astarter": "apollo-audit/apollo-audit-spring-boot-starter", "sqlconv": "apollo-build-sql-converter",
       "e2e": "e2e/portal-e2e/release-regression/sdk-client"}
with open(f"{W}/module_gs.csv", "w", newline="") as f:
    csv.writer(f).writerows([["id", "name", "path"]] + [["x", "Component: " + a, p] for a, p in MOD.items()])
json.dump({"components": list(MOD), "edges_system": [], "edges_interface": []}, open(f"{W}/module_pcm.json", "w"))
rows = []
for dp, _, fs in os.walk(R):
    rel = os.path.relpath(dp, R)
    if "/src/main/java" not in "/" + rel + "/": continue
    for fn in fs:
        if not fn.endswith(".java") or fn == "package-info.java": continue
        fp = os.path.join(dp, fn); m = re.search(r"^\s*package\s+([\w.]+)\s*;", open(fp, errors="ignore").read(), re.M)
        if m: rows.append(["x", f"Component: {m.group(1)}.{fn[:-5]}", os.path.relpath(fp, R)])
with open(f"{W}/class_gs.csv", "w", newline="") as f: csv.writer(f).writerows([["id", "name", "path"]] + rows)
json.dump({"components": [r[1][11:] for r in rows], "edges_system": [], "edges_interface": []}, open(f"{W}/class_pcm.json", "w"))
json.dump({"module": {"repo": R, "goldstandard": "module_gs.csv", "pcm": "module_pcm.json"},
           "class": {"repo": R, "goldstandard": "class_gs.csv", "pcm": "class_pcm.json"}}, open(f"{W}/config.json", "w"), indent=1)
print(len(MOD), "module,", len(rows), "class")
