"""So sánh output Code2DFD với DFD ground truth của microSecEnD (node và edge, bỏ qua annotation).
Tên được chuẩn hóa: chữ thường, '-' -> '_'. Dùng:
python3 -I compare_code2dfd_gt.py <dataset_dir> <code2DFD_output_dir> <apps-sha.txt>"""
import json, re, sys, os, glob
ds, outd, shafile = sys.argv[1:4]
UNION = len(sys.argv) > 4 and sys.argv[4] == "--gt-union-trace"  # GT = cạnh DFD JSON ∪ cạnh trong traceability
norm = lambda x: str(x).strip().lower().replace('-', '_')
def load(p):
    raw = open(p).read()
    try: return json.loads(raw)
    except json.JSONDecodeError: return json.loads(re.sub(r',(\s*[}\]])', r'\1', raw))
idx = json.load(open(os.path.join(ds, 'dataset.json')))
slug2app = {idx[a]['slug'].lower(): a for a in idx}
def prf(tp, fp, fn):
    p = tp / (tp + fp) if tp + fp else 0; r = tp / (tp + fn) if tp + fn else 0
    return p, r, (2 * p * r / (p + r) if p + r else 0)
T = {'n': [0, 0, 0], 'e': [0, 0, 0]}
print('app | nodes P/R/F1 | edges P/R/F1 | edge TP/FP/FN | self_edges_pred | vi_du_FP | vi_du_FN')
for ln in open(shafile):
    slug, _, snap, _ = ln.split(); sha = snap.split('=')[1][:7]; name = slug.replace('/', '_')
    app = slug2app.get(slug.lower())
    gt = load(os.path.join(ds, app, app + '.json'))
    gn = {norm(s['name']) for s in gt['services']} | {norm(s['name']) for s in gt.get('external_entities', [])}
    ge = {(norm(f['sender']), norm(f['receiver'])) for f in gt['information_flows']}
    if UNION:
        tr = load(os.path.join(ds, app, app + '_traceability.json'))
        ge |= {tuple(norm(x) for x in k.split(' -> ', 1)) for k in tr['edges']}
    f = glob.glob(os.path.join(outd, name, sha, '*_json_architecture.json'))
    if not f: print(app, '| KHONG CO OUTPUT'); continue
    pr = json.load(open(f[0]))
    pn = {norm(s['name']) for s in pr.get('microservices', [])} | {norm(s['name']) for s in pr.get('external_components', [])}
    pe = {(norm(x['sender']), norm(x['receiver'])) for x in pr.get('information_flows', [])}
    ntp, nfp, nfn = len(pn & gn), len(pn - gn), len(gn - pn)
    etp, efp, efn = len(pe & ge), len(pe - ge), len(ge - pe)
    for k, v in (('n', (ntp, nfp, nfn)), ('e', (etp, efp, efn))):
        T[k] = [a + b for a, b in zip(T[k], v)]
    selfe = sum(1 for a, b in pe if a == b)
    print(app, '| %.2f/%.2f/%.2f | %.2f/%.2f/%.2f | %d/%d/%d | %d | %s | %s' % (*prf(ntp, nfp, nfn), *prf(etp, efp, efn), etp, efp, efn, selfe, sorted(pe - ge)[:2], sorted(ge - pe)[:2]))
print('TONG (micro) nodes P/R/F1 = %.3f/%.3f/%.3f  TP/FP/FN=%s' % (*prf(*T['n']), T['n']))
print('TONG (micro) edges P/R/F1 = %.3f/%.3f/%.3f  TP/FP/FN=%s' % (*prf(*T['e']), T['e']))
