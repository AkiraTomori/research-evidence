"""Chấm mũi tên trong sơ đồ C3 của Dokovic & Rakocevic bằng output build_gt.py (không dùng LLM).
Luật đọc mũi tên theo README của họ: đầu '<' và '>' -> 2 cạnh; chỉ '<' -> đảo; còn lại giữ chiều viết."""
import json, os, re, glob, collections, csv
W = os.path.dirname(os.path.abspath(__file__))
X = "/private/tmp/claude-501/s/794563691079/scratchpad/dl_c4/x/dataset-thesis/results4"
cfg = json.load(open(f"{W}/config.json"))
ALIAS = r'[\w.$]+'
KW = r'rectangle|class|interface|component|node|database|queue|cloud|artifact|storage|actor|usecase|entity|object|enum|abstract\s+class|abstract|annotation|card|file|hexagon|label|person|boundary|control|collections'
NODE = re.compile(r'^(?:' + KW + r')\s+(?:"(?P<q>[^"]+)"|\[(?P<b>[^\]]+)\]|(?P<bare>' + ALIAS + r'))(?:\s*<<[^>]*>>)?(?:\s+as\s+(?P<alias>' + ALIAS + r'))?(?:\s*<<[^>]*>>)?(?:\s*#\w+)?\s*\{?\s*$')
ARROW = r'(?P<arrow>[<*o#x+^]?\|?[-.]+(?:[A-Za-z]+|\[[^\]]*\])?[-.]*\|?[>*o#x+^]?)'
ep = lambda n: r'(?:"(?P<%sq>[^"]+)"|(?P<%sa>%s))' % (n, n, ALIAS)
EDGE = re.compile(r'^' + ep("f") + r'\s*(?:"[^"]*"\s*)?' + ARROW + r'\s*(?:"[^"]*"\s*)?' + ep("t") + r'(?:\s*:\s*(?P<label>.*))?$')
norm = lambda s: re.sub(r'[^a-z0-9]', '', s.split('\\n')[0].lower())
def parse(path):
    alias2lab, edges = {}, []
    for l in open(path, errors='ignore').read().splitlines():
        s = l.strip()
        if not s or s.startswith("'"): continue
        m = NODE.match(s)
        if m:
            lab = m.group('q') or m.group('b') or m.group('bare'); al = m.group('alias') or m.group('bare') or lab
            lab = re.sub(r'<<[^>]*>>', '', lab.split('\\n')[0]).strip() or al
            alias2lab[al] = lab; continue
        m = EDGE.match(s)
        if m:
            f = m.group('fq') or m.group('fa'); t = m.group('tq') or m.group('ta'); a = m.group('arrow')
            if a.startswith('<') and a.endswith('>'): edges += [(f, t), (t, f)]
            elif a.startswith('<'): edges.append((t, f))
            else: edges.append((f, t))
    return alias2lab, edges
res = []; out_rows = []
for key, C in cfg.items():
    proj, idx = key.split('__')
    comps = json.load(open(f"{W}/{C['pcm']}"))['components']; byn = {c.lower(): c for c in comps}
    G = {tuple(r['edge'].split('->')): r['status'] for r in json.load(open(f"{W}/out/{key}/gt_edges.json"))['edges']}
    verified = {k for k, v in G.items() if v == 'verified'}
    for p in sorted(glob.glob(f"{X}/{proj}/*/c3/*{idx}/*.puml")):
        model, cond = p.split('/')[-4], re.sub(r'\d+$', '', p.split('/')[-2])
        a2l, E = parse(p)
        def cls(x):
            lab = a2l.get(x, x); return byn.get(norm(lab)) or byn.get(norm(x))
        seen = set(); cnt = collections.Counter()
        for f, t in E:
            a, b = cls(f), cls(t)
            if not a or not b: k = 'ngoai_package_hoac_khong_anh_xa'
            elif a == b: k = 'self_loop'
            else:
                if (a, b) in seen: continue
                seen.add((a, b)); k = G.get((a, b), 'no_evidence')
                if k == 'no_evidence' and (b, a) in verified: k = 'no_evidence_nguoc_chieu'
            cnt[k] += 1; out_rows.append([proj, idx, model, cond, os.path.basename(p), f, t, a, b, k])
        found = {e for e in seen if e in verified}
        res.append(dict(proj=proj, idx=idx, model=model, cond=cond, file=p, cnt=cnt, n_ver=len(verified), found=len(found)))
with open(f"{W}/edges_scored.csv", "w", newline="") as fh:
    csv.writer(fh).writerows([["project", "target", "model", "condition", "file", "from", "to", "class_from", "class_to", "status"]] + out_rows)
json.dump([{**r, 'cnt': dict(r['cnt'])} for r in res], open(f"{W}/per_diagram.json", "w"), indent=0)
def agg(keyf, title):
    print(f"\n## {title}")
    print(f"{'nhóm':<38}{'sơ đồ':>6}{'cạnh chấm':>10}{'verified':>9}{'weak':>6}{'no_ev':>7}{'ngược':>7}{'precision':>10}{'recall':>8}{'ngoài':>7}")
    groups = collections.defaultdict(list)
    for r in res: groups[keyf(r)].append(r)
    for g, R in sorted(groups.items()):
        c = sum((r['cnt'] for r in R), collections.Counter())
        chk = c['verified'] + c['weak_exception_only'] + c['verified_test_only'] + c['no_evidence'] + c['no_evidence_nguoc_chieu']
        nv = sum(r['n_ver'] for r in R); fd = sum(r['found'] for r in R)
        print(f"{str(g):<38}{len(R):>6}{chk:>10}{c['verified']:>9}{c['weak_exception_only']:>6}{c['no_evidence']:>7}{c['no_evidence_nguoc_chieu']:>7}{(c['verified']/chk if chk else float('nan')):>10.3f}{(fd/nv if nv else float('nan')):>8.3f}{c['ngoai_package_hoac_khong_anh_xa']:>7}")
agg(lambda r: 'tất cả', 'Tổng')
agg(lambda r: r['cond'], 'Theo điều kiện input')
agg(lambda r: (r['proj'][:18], r['cond']), 'Theo dự án × điều kiện')
agg(lambda r: (r['model'], r['cond']), 'Theo model × điều kiện')
