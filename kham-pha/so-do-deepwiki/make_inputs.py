"""Tách mũi tên class -> class từ sơ đồ Mermaid của DeepWiki (lấy qua MCP chính thức mcp.deepwiki.com).
Chỉ lấy khối flowchart/graph và classDiagram. Node được tính là class khi nhãn (hoặc id, nếu node không có nhãn)
đúng bằng tên một class Java có đúng 1 file trong bản code (không tính thư mục test). Không đoán node khái niệm.
Dùng: python3 -I make_inputs.py <thư mục chứa mcp_*.md> <repos.json>
repos.json: {"key": {"md": "mcp_x.md", "repo_dir": "...", "spoon": "....json"}}"""
import json, os, re, sys, collections
DL, CFG = sys.argv[1:3]; H = os.path.dirname(os.path.abspath(__file__))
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
CLS = [(re.compile(r'^\s*(\w+)\s*<\|--\s*(\w+)'), lambda a, b: (b, a)), (re.compile(r'^\s*(\w+)\s*<\|\.\.\s*(\w+)'), lambda a, b: (b, a)),
       (re.compile(r'^\s*(\w+)\s*(?:"[^"]*"\s*)?(?:--\|>|\.\.\|>|-->|\.\.>|\*--|o--)\s*(?:"[^"]*"\s*)?(\w+)'), lambda a, b: (a, b))]
def class_edges(b):
    out = []
    for line in b.splitlines()[1:]:
        for rx, f in CLS:
            m = rx.match(line)
            if m: out.append(f(*m.groups())); break
    return out
cfg = json.load(open(CFG)); inputs = {}; stats = {}
for key, v in cfg.items():
    txt = open(os.path.join(DL, v['md'])).read()
    files = collections.defaultdict(list)
    for dp, _, fs in os.walk(v['repo_dir']):
        if '/src/test/' in dp + '/' or '/.git' in dp: continue
        for f in fs:
            if f.endswith('.java'): files[f[:-5]].append(os.path.relpath(os.path.join(dp, f), v['repo_dir']))
    blocks = re.findall(r'```mermaid\n(.*?)```', txt, re.S)
    E = collections.Counter(); s = collections.Counter()
    for b in blocks:
        kind = b.strip().split()[0] if b.strip() else ''
        if kind in ('graph', 'flowchart'): labels, raw = flow_edges(b); res = lambda n: labels.get(n) or n
        elif kind.startswith('classDiagram'): raw = class_edges(b); res = lambda n: n
        else: continue
        s['blocks'] += 1
        for a, c in raw:
            s['edges_raw'] += 1; A, C = res(a), res(c)
            if not (re.fullmatch(r'[A-Z]\w+', A) and re.fullmatch(r'[A-Z]\w+', C)): s['node_not_identifier'] += 1; continue
            if A == C: continue
            if A not in files or C not in files: s['not_class_in_checkout'] += 1; continue
            if len(files[A]) > 1 or len(files[C]) > 1: s['ambiguous_name'] += 1; continue
            E[f'{A}->{C}'] += 1
    classes = {n for e in E for n in e.split('->')}
    inputs[key] = {'repo_dir': v['repo_dir'], 'spoon': v['spoon'], 'classes': {n: files[n][0] for n in sorted(classes)},
                   'edges': dict(sorted(E.items()))}
    stats[key] = dict(s, class_edges_unique=len(E))
    print(key, dict(s), 'mũi tên class->class khác nhau:', len(E))
json.dump(inputs, open(os.path.join(H, 'inputs.json'), 'w'), indent=1)
