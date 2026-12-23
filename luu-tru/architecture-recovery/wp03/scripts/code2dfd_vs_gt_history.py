"""Chấm cùng một output Code2DFD (bản hiện tại và bản 2023) với GT microSecEnD ở nhiều commit lịch sử. 2026-12-23.
Mục đích: kiểm giả thuyết "GT bị sửa sau paper làm recall thấp hơn paper (0.84)".
Dùng: python3 -I code2dfd_vs_gt_history.py <dataset_hien_tai> <history_dir> <wp02/bang-chung> <commit>...  (commit 'HEAD' = dataset hiện tại)"""
import ast, glob, json, os, re, sys

ds, hist, bc = sys.argv[1:4]; commits = sys.argv[4:]
norm = lambda x: str(x).strip().lower().replace('-', '_')
def load(p):
    raw = open(p).read()
    try: return json.loads(raw)
    except json.JSONDecodeError: return json.loads(re.sub(r',(\s*[}\]])', r'\1', raw))
idx = load(os.path.join(ds, 'dataset.json')); slug2app = {idx[a]['slug'].lower(): a for a in idx}
def pred_current(name, sha):
    f = glob.glob(os.path.join(bc, 'code2dfd-output', sha, '*_json_architecture.json'))
    return {(norm(x['sender']), norm(x['receiver'])) for x in json.load(open(f[0])).get('information_flows', [])} if f else None
def pred_v2023(name, sha):
    p = os.path.join(bc, 'code2dfd-v2023-output', name + '.txt'); E, sec = set(), None
    if not os.path.exists(p): return None
    for l in open(p):
        if l.strip().endswith(':') and not l.startswith('{'): sec = l.strip()
        elif l.startswith('{') and sec == 'Information Flows:':
            d = ast.literal_eval(l.strip()); E.add((norm(d['sender']), norm(d['receiver'])))
    return E
apps = []
for ln in open(os.path.join(bc, 'microsecend-apps-sha.txt')):
    slug, _, snap, _ = ln.split(); apps.append((slug2app[slug.lower()], slug.replace('/', '_'), snap.split('=')[1][:7]))
skip_all = set(os.environ.get('SKIP', '').split(',')) - {''}  # bỏ cùng các app ở mọi commit để so công bằng
print('commit_GT | tool | GT=DFD: micro P R (TP/FP/FN), macro P R | GT=DFD∪trace: như trên | số cạnh DFD')
for c in commits:
    root = ds if c == 'HEAD' else os.path.join(hist, c)
    for tool, fn in (('current', pred_current), ('v2023', pred_v2023)):
        T = {'d': [0, 0, 0], 'u': [0, 0, 0]}; nd = 0; skipped = set(); M = {'d': [], 'u': []}
        for app, name, sha in apps:
            gp = os.path.join(root, app, app + '.json')
            if not os.path.exists(gp): continue
            pe = fn(name, sha)
            try: gt = load(gp)
            except json.JSONDecodeError: print(f'  bỏ qua (JSON lỗi ở commit {c}): {app}', file=sys.stderr); skipped.add(app); continue
            if app in skip_all: continue
            gd = {(norm(f['sender']), norm(f['receiver'])) for f in gt['information_flows']}; nd += len(gd)
            tp_ = os.path.join(root, app, app + '_traceability.json')
            gu = gd | ({tuple(norm(x) for x in k.split(' -> ', 1)) for k in load(tp_)['edges']} if os.path.exists(tp_) else set())
            for k, g in (('d', gd), ('u', gu)):
                T[k] = [T[k][0] + len(pe & g), T[k][1] + len(pe - g), T[k][2] + len(g - pe)]
                M[k].append((len(pe & g) / len(pe) if pe else 0, len(pe & g) / len(g) if g else 0))
        f = lambda t: f'{t[0]/(t[0]+t[1]):.3f} {t[0]/(t[0]+t[2]):.3f} ({t[0]}/{t[1]}/{t[2]})'
        mac = lambda L: f'macro {sum(x[0] for x in L)/len(L):.3f} {sum(x[1] for x in L)/len(L):.3f}'
        print(f"{c} | {tool} | {f(T['d'])} {mac(M['d'])} | {f(T['u'])} {mac(M['u'])} | {nd} | n_app {len(M['d'])} | bỏ qua: {sorted(skipped)}")
