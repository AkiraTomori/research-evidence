"""Chấm sơ đồ module (Fig 3.1-1) và class (Fig 3.1-4..8) của CIAO-adapted-r1 trên apollo. Không dùng LLM.
Luật chiều mũi tên như score.py của thí nghiệm Dokovic: đầu '<' và '>' -> 2 cạnh; chỉ '<' -> đảo; còn lại giữ chiều viết."""
import json, re, os, sys, glob, collections, csv
W = os.path.dirname(os.path.abspath(__file__)); R = sys.argv[1]
doc = open(f"{W}/../CIAO-adapted-r1/documentation.md").read()
figs = {re.search(r"@startuml\s+(\S+)", b).group(1): b for b in re.findall(r"@startuml.*?@enduml", doc, re.S)}
ALIAS = r'[\w.$]+'
KW = r'rectangle|class|interface|component|node|database|queue|cloud|artifact|storage|actor|entity|object|enum|abstract|card|file|package'
NODE = re.compile(r'^(?:' + KW + r')\s+(?:"(?P<q>[^"]+)"|\[(?P<b>[^\]]+)\]|(?P<bare>' + ALIAS + r'))(?:\s+as\s+(?P<alias>' + ALIAS + r'))?')
SHORT = re.compile(r'^\[(?P<b>[^\]]+)\]\s+as\s+(?P<alias>' + ALIAS + r')')
ARROW = r'(?P<arrow>[<*o#x+^]?\|?[-.]+(?:[A-Za-z]+|\[[^\]]*\])?[-.]*\|?[>*o#x+^]?)'
ep = lambda n: r'(?:"(?P<%sq>[^"]+)"|(?P<%sa>%s))' % (n, n, ALIAS)
EDGE = re.compile(r'^' + ep("f") + r'\s*(?:"[^"]*"\s*)?' + ARROW + r'\s*(?:"[^"]*"\s*)?' + ep("t") + r'(?:\s*:\s*(?P<label>.*))?$')
def parse(b):
    lab, E = {}, []
    for l in b.splitlines():
        s = l.strip()
        m = SHORT.match(s) or NODE.match(s)
        if m and m.groupdict().get('alias'):
            lab[m.group('alias')] = (m.groupdict().get('b') or m.groupdict().get('q') or '').split('\\n')[0].strip(); continue
        m = EDGE.match(s)
        if m and not s.startswith(('package', 'skinparam', 'title')):
            f = m.group('fa') or m.group('fq'); t = m.group('ta') or m.group('tq'); a = m.group('arrow')
            kind = 'ke_thua' if '|>' in a or '<|' in a else ('cham' if '.' in a else 'lien')
            pr = [(t, f)] if a.startswith('<') and not a.endswith('>') else ([(f, t), (t, f)] if a.startswith('<') else [(f, t)])
            E += [(x, y, kind, (m.group('label') or '').strip()) for x, y in pr]
    return lab, E
def gt(k):
    return {tuple(r['edge'].split('->')): r for r in json.load(open(f"{W}/gt_{k}/gt_edges.json"))['edges']}
out = []
# ---------- module
lab, E = parse(figs['fig-3-1-1-module-view']); G = gt('module')
pom = {}
for p in glob.glob(f"{R}/**/pom.xml", recursive=True):
    t = open(p).read(); a = re.search(r"<artifactId>([^<]+)</artifactId>", t.split("</parent>")[-1]).group(1)
    pom[a] = {d for g, d in re.findall(r"<dependency>\s*<groupId>([^<]+)</groupId>\s*<artifactId>([^<]+)</artifactId>", t)}
A2ART = {"assembly": "apollo-assembly", "cs": "apollo-configservice", "admin": "apollo-adminservice", "portal": "apollo-portal", "biz": "apollo-biz",
         "common": "apollo-common", "aannot": "apollo-audit-annotation", "aapi": "apollo-audit-api", "aimpl": "apollo-audit-impl",
         "astarter": "apollo-audit-spring-boot-starter", "sqlconv": "apollo-build-sql-converter", "e2e": "portal-ui-regression-client",
         "core": "apollo-core", "oapi": "apollo-openapi", "client": "apollo-client"}
EXT = {"core": r"com\.ctrip\.framework\.apollo\.core\b", "foundation": r"com\.ctrip\.framework\.foundation\b",
       "tracer": r"com\.ctrip\.framework\.apollo\.tracer\b", "oapi": r"com\.ctrip\.framework\.apollo\.openapi\.(api|model)\b",
       "client": r"com\.ctrip\.framework\.apollo\.(Config|ConfigService|ConfigChangeListener|model)\b"}
MODDIR = {"assembly": "apollo-assembly", "cs": "apollo-configservice", "admin": "apollo-adminservice", "portal": "apollo-portal", "biz": "apollo-biz",
          "common": "apollo-common", "aannot": "apollo-audit/apollo-audit-annotation", "aapi": "apollo-audit/apollo-audit-api",
          "aimpl": "apollo-audit/apollo-audit-impl", "astarter": "apollo-audit/apollo-audit-spring-boot-starter",
          "sqlconv": "apollo-build-sql-converter", "e2e": "e2e/portal-e2e/release-regression/sdk-client"}
def ext_hit(a, b):
    for dp, _, fs in os.walk(f"{R}/{MODDIR[a]}"):
        if "/src/test" in dp: continue
        for fn in fs:
            if fn.endswith(".java"):
                for i, l in enumerate(open(os.path.join(dp, fn), errors="ignore"), 1):
                    if l.startswith("import ") and re.search(EXT[b], l): return f"{os.path.relpath(os.path.join(dp, fn), R)}:{i}"
    return None
mc = collections.Counter(); seen = set()
for a, b, kind, l in E:
    if (a, b) in seen: continue
    seen.add((a, b))
    declared = A2ART.get(b) in pom.get(A2ART.get(a), set())
    if kind == 'cham' and l: st = 'chu_thich_khong_phai_phu_thuoc'
    elif b in EXT and a in MODDIR: st = 'import_co' if ext_hit(a, b) else 'import_khong'
    elif (a, b) in G: st = 'import_co'
    else: st = 'import_khong'
    mc[(st, declared)] += 1; out.append(["module", "fig-3-1-1", a, b, kind, l, st, declared])
code_pairs = {k for k in G}
drawn = {(a, b) for a, b, *_ in E}
missing = sorted(f"{a}->{b}" for a, b in code_pairs if (a, b) not in drawn)
print("== Mức module (Fig 3.1-1):", len(seen), "mũi tên")
for (st, dec), n in sorted(mc.items()): print(f"   {st:<32} khai báo trực tiếp trong pom={dec}: {n}")
print("   cặp module có import mà sơ đồ không vẽ:", missing)
# ---------- class
G = gt('class'); ver = {k for k, r in G.items() if r['status'] in ('verified', 'weak_exception_only')}
adj = collections.defaultdict(set)
for a, b in ver: adj[a].add(b)
def reach(a, b):
    st, sn = [a], {a}
    while st:
        x = st.pop()
        for y in adj[x]:
            if y == b: return True
            if y not in sn: sn.add(y); st.append(y)
    return False
comps = json.load(open(f"{W}/class_pcm.json"))['components']; bys = collections.defaultdict(list)
for c in comps: bys[c.rsplit('.', 1)[1]].append(c)
FIGMOD = {"fig-3-1-4-configservice": ["configservice", "metaservice", "biz"], "fig-3-1-5-adminservice": ["adminservice", "biz"],
          "fig-3-1-6-biz": ["biz"], "fig-3-1-7-portal": ["portal", "openapi"], "fig-3-1-8-audit": ["audit"]}
tot = collections.Counter()
for fig, mods in FIGMOD.items():
    lab, E = parse(figs[fig]); c = collections.Counter(); seen = set(); drawn_cls = set()
    def cls(x):
        name = re.split(r'[\s(]', lab.get(x, x).strip())[0]
        cand = bys.get(name, [])
        if len(cand) > 1: cand = [q for q in cand if any(f".{m}." in q for m in mods)]
        return cand[0] if len(cand) == 1 else None
    for a, b, kind, l in E:
        A, B = cls(a), cls(b)
        if not A or not B: c['khong_anh_xa_duoc'] += 1; continue
        if A == B or (A, B) in seen: continue
        seen.add((A, B)); drawn_cls |= {A, B}
        r = G.get((A, B))
        if r and r['status'] in ('verified', 'weak_exception_only'): st = 'co_bang_chung'
        elif kind == 'cham' and l: st = 'chu_thich_dang_ky_listener_annotate'
        elif reach(A, B): st = 'gian_tiep'
        elif (B, A) in ver: st = 'nguoc_chieu'
        else: st = 'khong_co_duong'
        c[st] += 1; out.append(["class", fig, A, B, kind, l, st, ""])
    rec = [k for k in ver if k[0] in drawn_cls and k[1] in drawn_cls]
    hit = [k for k in rec if k in seen]
    chk = sum(v for k, v in c.items() if k != 'khong_anh_xa_duoc')
    print(f"== {fig}: chấm {chk} mũi tên | {dict(c)} | precision {c['co_bang_chung']/chk:.2f} | recall trong các class đã vẽ {len(hit)}/{len(rec)} = {len(hit)/max(1,len(rec)):.2f}")
    tot.update(c); tot['rec'] += len(rec); tot['hit'] += len(hit)
chk = sum(v for k, v in tot.items() if k not in ('khong_anh_xa_duoc', 'rec', 'hit'))
print(f"== Tổng mức class: chấm {chk} | precision {tot['co_bang_chung']/chk:.2f} | recall trong các class đã vẽ {tot['hit']}/{tot['rec']} = {tot['hit']/tot['rec']:.2f} | {dict(tot)}")
with open(f"{W}/edges_scored.csv", "w", newline="") as f:
    csv.writer(f).writerows([["level", "figure", "from", "to", "arrow_kind", "label", "status", "declared_in_pom"]] + out)
