"""Bằng chứng máy mức component theo QUY-UOC.md (không dùng LLM).
Tách quan hệ module -> module từ wiki DeepWiki (khớp chặt tên thư mục module hoặc artifactId, có/không tiền tố dự án),
rồi dò các đường code, pom, qua_con (đúng) và nguoc, chua (cờ cho phần sai).
Dùng: python3 -I may.py repos.json   -> may.json"""
import os, re, sys, json, collections
H = os.path.dirname(os.path.abspath(__file__)); A = os.path.join(H, '..', '..', '..', 'artifacts')
# Hàm tách quan hệ: chép nguyên từ so-do-deepwiki/make_inputs.py
NODE = re.compile(r'([A-Za-z_][\w.]*)\s*(\[\[|\[\(|\(\(|\[|\(|\{\{|\{|>)\s*"?(.*?)"?\s*(\]\]|\)\]|\)\)|\]|\)|\}\}|\})')
ARROW = re.compile(r'\s*(?:--\s*[^->|]+?\s*)?(-->|-\.->|==>|--o|--x|-\.-|---)\s*(?:\|[^|]*\|)?\s*')
def clean(s):
    s = re.sub(r'<[^>]+>', '\n', s).replace('\\n', '\n'); s = s.strip().strip('"`').strip()
    return s.split('\n')[0].strip()
def flow_edges(b):
    labels, edges = {}, []
    for line in b.splitlines()[1:]:
        line = line.strip()
        if not line or line.startswith(('%%', 'subgraph', 'end', 'style', 'classDef', 'class ', 'click', 'linkStyle', 'direction')): continue
        for m in NODE.finditer(line): labels.setdefault(m.group(1), clean(m.group(3)))
        flat = NODE.sub(lambda m: m.group(1), line)
        parts = ARROW.split(flat)
        if len(parts) < 3: continue
        toks = [p for i, p in enumerate(parts) if i % 2 == 0]
        for x, y in zip(toks, toks[1:]):
            for a in x.split('&'):
                for c in y.split('&'):
                    a2, c2 = a.strip().split()[-1:] or [''], c.strip().split()[:1] or ['']
                    edges.append((a2[0], c2[0]))
    return labels, edges
norm = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())
CFG = json.load(open(sys.argv[1])); OUT = {}
for key, v in CFG.items():
    repo = os.path.realpath(os.path.join(A, v['repo'])); pre = v['prefix']
    poms = {}
    for dp, ds, fs in os.walk(repo):
        ds[:] = [d for d in ds if d not in ('node_modules', '.git', 'target')]
        if 'pom.xml' in fs: poms[os.path.realpath(dp)] = open(os.path.join(dp, 'pom.xml'), errors='ignore').read()
    def aid(t):
        t2 = re.sub(r'<parent>.*?</parent>', '', t, flags=re.S); m = re.search(r'<artifactId>([^<]+)</artifactId>', t2); return m.group(1).strip() if m else None
    mod = {d: os.path.basename(d) for d in poms if d != repo}
    a2m = {aid(poms[d]): m for d, m in mod.items() if aid(poms[d])}
    names = {}
    for d, m in mod.items():
        for n in {m, aid(poms[d]) or m}:
            names.setdefault(norm(n), m)
            if n.startswith(pre): names.setdefault(norm(n[len(pre):]), m)
    children = collections.defaultdict(set)
    for d, m in mod.items():
        for c in re.findall(r'<module>([^<]+)</module>', poms[d]):
            cd = os.path.realpath(os.path.join(d, c.strip()))
            if cd in mod: children[m].add(mod[cd])
    def desc(m, seen=None):
        seen = seen or set()
        for c in children.get(m, ()):
            if c not in seen: seen.add(c); desc(c, seen)
        return seen
    pomdep = collections.defaultdict(set)
    for d, m in mod.items():
        body = poms[d].split('<dependencies>', 1)[-1] if '<dependencies>' in poms[d] else ''
        body = re.sub(r'<dependencyManagement>.*?</dependencyManagement>', '', body, flags=re.S)
        for x in re.findall(r'<artifactId>([^<]+)</artifactId>', body):
            if x.strip() in a2m and a2m[x.strip()] != m: pomdep[m].add(a2m[x.strip()])
    def mod_of(p):
        dd = os.path.dirname(os.path.realpath(p))
        while dd.startswith(repo) and dd not in poms: dd = os.path.dirname(dd)
        return mod.get(dd)
    q2mod = {}
    for dp, ds, fs in os.walk(repo):
        ds[:] = [d for d in ds if d not in ('node_modules', '.git', 'target', 'test')]
        for f in fs:
            if f.endswith('.java'):
                p = os.path.join(dp, f); mm = re.search(r'^\s*package\s+([\w.]+)', open(p, errors='ignore').read(), re.M)
                if mm: q2mod[mm.group(1) + '.' + f[:-5]] = mod_of(p)
    codedep = collections.Counter()
    if v.get('spoon') and os.path.exists(os.path.join(A, v['spoon'])):
        cls = json.load(open(os.path.join(A, v['spoon'])))['classes']; byn = collections.defaultdict(list)
        for c in cls: byn[c['name']].append(c)
        for c in cls:
            ma = q2mod.get(c['qualified_name'])
            for n in c['depends_on_internal']:
                cand = byn.get(n, []); same = [x for x in cand if x['package'] == c['package']]
                t = same[0] if same else cand[0] if len(cand) == 1 else None
                mb = t and q2mod.get(t['qualified_name'])
                if ma and mb and ma != mb: codedep[(ma, mb)] += 1
    uses = lambda a, b: codedep[(a, b)] > 0 or b in pomdep[a]
    txt = open(os.path.join(A, 'deepwiki_dl', v['md'])).read(); E = collections.Counter(); raw = 0
    for blk in re.findall(r'```mermaid\n(.*?)```', txt, re.S):
        kind = blk.strip().split()[0] if blk.strip() else ''
        if kind not in ('graph', 'flowchart'): continue
        labels, edges = flow_edges(blk)
        for a, c in edges:
            raw += 1; x, y = norm(labels.get(a) or a), norm(labels.get(c) or c)
            if x in names and y in names and names[x] != names[y]: E[f'{names[x]}->{names[y]}'] += 1
    rows = []
    for e in sorted(E):
        a, b = e.split('->'); r = {'canh': e, 'code': codedep[(a, b)] > 0, 'pom': b in pomdep[a],
             'qua_con': bool(children.get(b)) and any(uses(a, d) for d in desc(b)), 'nguoc': uses(b, a), 'chua': b in desc(a)}
        r['may_dung'] = r['code'] or r['pom'] or r['qua_con']; rows.append(r)
    OUT[key] = {'repo': repo, 'module_dirs': {m: os.path.relpath(d, repo) for d, m in mod.items()}, 'edges': rows}
    print(key, 'module', len(mod), '| quan hệ thô', raw, '| module->module', len(rows), '| máy thấy đúng', sum(r['may_dung'] for r in rows),
          '| còn lại', sum(not r['may_dung'] for r in rows), '| spoon', bool(codedep))
json.dump(OUT, open(os.path.join(H, 'may.json'), 'w'), indent=1)
