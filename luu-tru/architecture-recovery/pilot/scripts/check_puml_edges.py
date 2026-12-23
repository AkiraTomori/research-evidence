#!/usr/bin/env python3
"""Kiểm mũi tên class diagram (PlantUML) với source Java: A->B có căn cứ nếu thân file A
(bỏ comment/import/package) nhắc tên kiểu B (use), hoặc A extends/implements B.
Dùng: check_puml_edges.py <repo_dir> <puml_dir_or_file>...
"""
import re, sys, pathlib, collections
repo = pathlib.Path(sys.argv[1])
files = collections.defaultdict(list)
for p in repo.rglob("*.java"):
    if "/test/" not in str(p): files[p.stem].append(p)
def body(p):
    s = p.read_text(errors="ignore"); s = re.sub(r"/\*.*?\*/", "", s, flags=re.S); s = re.sub(r"//[^\n]*", "", s)
    return "\n".join(l for l in s.split("\n") if not l.strip().startswith(("import ", "package ")))
ARROW = re.compile(r'^\s*"?([\w.]+)"?\s*(?:"[^"]*"\s*)?(<\|--|<\|\.\.|--\|>|\.\.\|>|\*--|--\*|o--|--o|-->|<--|\.\.>|<\.\.|--|\.\.)\s*(?:"[^"]*"\s*)?"?([\w.]+)"?', re.M)
pumls = [q for a in sys.argv[2:] for q in (pathlib.Path(a).rglob("*.puml") if pathlib.Path(a).is_dir() else [pathlib.Path(a)])]
edges = set()
for f in pumls:
    for a, arr, b in ARROW.findall(f.read_text(errors="ignore")):
        a, b = a.split(".")[-1], b.split(".")[-1]
        if arr.startswith("<"): a, b = b, a
        if a != b: edges.add((a, b, "inherit" if "|" in arr else "assoc"))
out = collections.Counter(); bad = []
for a, b, k in sorted(edges):
    if a not in files or b not in files:
        out["endpoint_not_in_repo"] += 1; continue
    ok = any(re.search(r"\b" + re.escape(b) + r"\b", body(p)) for p in files[a])
    rev = any(re.search(r"\b" + re.escape(a) + r"\b", body(p)) for p in files[b])
    key = "supported" if ok else ("reverse_only" if rev else "unsupported")
    out[(k, key)] += 1
    if key != "supported": bad.append((k, a, b, key))
print(f"puml={len(pumls)} edges={len(edges)}", dict(out))
for x in bad: print("  ", x)
