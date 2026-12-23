"""So sánh output Code2DFD bản 2023 (commit fdd526b, file output/results/<repo>.txt chứa dict Python)
với ground truth microSecEnD. Dùng:
python3 -I compare_code2dfd_v2023_gt.py <dataset_dir> <results_dir> <apps-sha.txt> [--gt-union-trace]"""
import json, re, sys, os, ast
ds, resd, shafile = sys.argv[1:4]; UNION = '--gt-union-trace' in sys.argv
norm = lambda x: str(x).strip().lower().replace('-', '_')
def load(p):
    raw = open(p).read()
    try: return json.loads(raw)
    except json.JSONDecodeError: return json.loads(re.sub(r',(\s*[}\]])', r'\1', raw))
def parse(p):
    nodes, edges = set(), set()
    for ln in open(p):
        ln = ln.strip()
        if not ln.startswith('{'): continue
        try: d = ast.literal_eval(ln)
        except Exception: continue
        if 'sender' in d: edges.add((norm(d['sender']), norm(d['receiver'])))
        elif 'servicename' in d or 'name' in d: nodes.add(norm(d.get('servicename', d.get('name'))))  # bản 2023 dùng khóa 'servicename'
    return nodes, edges
prf = lambda tp, fp, fn: (tp / (tp + fp) if tp + fp else 0, tp / (tp + fn) if tp + fn else 0)
idx = json.load(open(os.path.join(ds, 'dataset.json'))); slug2app = {idx[a]['slug'].lower(): a for a in idx}
T = {'n': [0, 0, 0], 'e': [0, 0, 0]}
for ln in open(shafile):
    slug = ln.split()[0]; app = slug2app[slug.lower()]; repo = slug.split('/')[1]
    f = os.path.join(resd, slug.replace('/', '_') + '.txt')
    if not os.path.exists(f): print(app, 'KHONG CO OUTPUT'); continue
    gt = load(os.path.join(ds, app, app + '.json'))
    gn = {norm(s['name']) for s in gt['services']} | {norm(s['name']) for s in gt.get('external_entities', [])}
    ge = {(norm(x['sender']), norm(x['receiver'])) for x in gt['information_flows']}
    if UNION:
        tr = load(os.path.join(ds, app, app + '_traceability.json')); ge |= {tuple(norm(x) for x in k.split(' -> ', 1)) for k in tr['edges']}
    pn, pe = parse(f)
    v = {'n': (len(pn & gn), len(pn - gn), len(gn - pn)), 'e': (len(pe & ge), len(pe - ge), len(ge - pe))}
    for k in T: T[k] = [a + b for a, b in zip(T[k], v[k])]
    print(app, '| edges TP/FP/FN = %d/%d/%d' % v['e'], '| nodes TP/FP/FN = %d/%d/%d' % v['n'])
print('TONG nodes P/R = %.3f/%.3f %s' % (*prf(*T['n']), T['n']))
print('TONG edges P/R = %.3f/%.3f %s' % (*prf(*T['e']), T['e']))
