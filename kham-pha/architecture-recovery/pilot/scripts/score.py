"""Chấm điểm deterministic 1 lần chạy B1/B2 so với ground truth microSecEnD (DFD ∪ traceability).
Dùng: python3 -I score.py <raw.json> <gt_app_dir> <repo_src_dir>
In: node/edge P/R (có hướng và vô hướng), độ hợp lệ evidence, danh sách FP/FN để soi điểm gãy."""
import json, re, sys, os
raw, gtd, src = sys.argv[1:4]; app = os.path.basename(gtd.rstrip('/'))
_n = lambda x: re.sub(r'[\s\-\.]+', '_', str(x).strip().lower())
# alias tùy chọn: --alias file.json ánh xạ tên model -> tên GT (chỉ dùng cho khác biệt đặt tên 1-1, phải ghi log)
ALIAS = json.load(open(sys.argv[sys.argv.index('--alias') + 1])) if '--alias' in sys.argv else {}
norm = lambda x: ALIAS.get(_n(x), _n(x))
def load(p):
    t = open(p).read()
    try: return json.loads(t)
    except json.JSONDecodeError: return json.loads(re.sub(r',(\s*[}\]])', r'\1', t))
res = json.load(open(raw))['result']
m = re.search(r'\{.*\}', res, re.S); out = json.loads(m.group(0))
gt = load(f'{gtd}/{app}.json'); tr = load(f'{gtd}/{app}_traceability.json')
gn = {norm(s['name']) for s in gt['services'] + gt.get('external_entities', [])}
ge = {(norm(x['sender']), norm(x['receiver'])) for x in gt['information_flows']}
ge |= {tuple(norm(x) for x in k.split(' -> ', 1)) for k in tr['edges']}
pn = {norm(c['name']) for c in out['components']}
pe = {(norm(e['source']), norm(e['target'])) for e in out['edges']}
und = lambda s: {frozenset(e) for e in s}
def prf(p, g):
    tp = len(p & g); P = tp / len(p) if p else 0; R = tp / len(g) if g else 0
    return f'P={P:.2f} R={R:.2f} (TP {tp}, FP {len(p - g)}, FN {len(g - p)})'
print(f'== {app}  [{os.path.dirname(raw)}]')
print('nodes        ', prf(pn, gn))
print('edges dir    ', prf(pe, ge))
print('edges undir  ', prf(und(pe), und(ge)))
# evidence: file tồn tại + dòng nằm trong file
ok = bad_file = bad_line = 0; cache = {}
def lines(f):
    if f not in cache:
        p = os.path.join(src, f); cache[f] = open(p, errors='ignore').read().splitlines() if os.path.isfile(p) else None
    return cache[f]
no_ev = 0; bad = []
for kind, items in (('comp', out['components']), ('edge', out['edges'])):
    for it in items:
        ev = it.get('evidence') or []
        if not ev: no_ev += 1
        for e in ev:
            L = lines(str(e.get('file', '')).lstrip('./'))
            if L is None: bad_file += 1; bad.append((kind, it.get('name') or f"{it['source']}->{it['target']}", e))
            elif not (1 <= int(e.get('line', 0)) <= len(L)): bad_line += 1; bad.append((kind, it.get('name') or f"{it['source']}->{it['target']}", e))
            else: ok += 1
print(f'evidence     ok {ok} | file khong ton tai {bad_file} | dong ngoai file {bad_line} | muc khong co evidence {no_ev}')
for b in bad[:8]: print('   bad-ev', b)
print('nodes FP', sorted(pn - gn)); print('nodes FN', sorted(gn - pn))
fp = pe - ge; rev = {e for e in fp if (e[1], e[0]) in ge}
print('edges FP (nguoc huong so voi GT)', sorted(rev)); print('edges FP (khac)', sorted(fp - rev))
fn = ge - pe; print('edges FN', sorted(e for e in fn if (e[1], e[0]) not in pe))
