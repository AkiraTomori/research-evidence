"""Thăm dò ($0): sơ đồ DeepWiki của 6 repo có bao nhiêu quan hệ mà hai đầu khớp tên module Maven.
Khớp chặt: nhãn node (chuẩn hóa: chữ thường, bỏ ký tự không phải chữ/số) bằng tên thư mục module, hoặc tên module bỏ tiền tố tên dự án.
Dùng: python3 -I dem.py"""
import os, re, sys, json, collections
H = os.path.dirname(os.path.abspath(__file__))
A = os.path.join(H, '..', '..', '..', 'artifacts')
R = {'apollo': ('mcp_apolloconfig_apollo.md', 'deepwiki_repos/apollo', 'apollo-'),
     'sba': ('mcp_codecentric_spring-boot-admin.md', 'deepwiki_repos/spring-boot-admin', 'spring-boot-admin-'),
     'mall': ('mcp_macrozheng_mall.md', 'deepwiki_repos/mall', 'mall-'),
     'eladmin': ('mcp_elunez_eladmin.md', 'bench_candidates/elunez_eladmin', 'eladmin-'),
     'powerjob': ('mcp_PowerJob_PowerJob.md', 'bench_candidates/PowerJob_PowerJob', 'powerjob-'),
     'novel': ('mcp_201206030_novel.md', 'bench_candidates/201206030_novel', 'novel-')}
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
out = {}
for key, (md, rd, pre) in R.items():
    repo = os.path.join(A, rd); mods = {}
    for dp, _, fs in os.walk(repo):
        if 'pom.xml' in fs and '/node_modules' not in dp and os.path.abspath(dp) != os.path.abspath(repo):
            m = os.path.basename(dp)
            if m == os.path.basename(repo): continue
            mods[norm(m)] = m; mods.setdefault(norm(m[len(pre):]) if m.startswith(pre) else norm(m), m)
    txt = open(os.path.join(A, 'deepwiki_dl', md)).read(); E = collections.Counter(); raw = 0
    for b in re.findall(r'```mermaid\n(.*?)```', txt, re.S):
        kind = b.strip().split()[0] if b.strip() else ''
        if kind not in ('graph', 'flowchart'): continue
        labels, edges = flow_edges(b)
        for a, c in edges:
            raw += 1; x, y = norm(labels.get(a) or a), norm(labels.get(c) or c)
            if x in mods and y in mods and mods[x] != mods[y]: E[f'{mods[x]}->{mods[y]}'] += 1
    out[key] = {'modules': sorted(set(mods.values())), 'edges': dict(E)}
    print(key, 'module', len(set(mods.values())), '| quan hệ thô', raw, '| quan hệ module→module khác nhau', len(E))
json.dump(out, open(os.path.join(H, 'dem.json'), 'w'), indent=1)
