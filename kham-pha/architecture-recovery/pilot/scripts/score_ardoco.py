"""Chấm B1/B2 trên ArDoCo so với PCM. Ánh xạ tên TẤT ĐỊNH: mỗi component của LLM được gán cho component PCM
mà file evidence của nó rơi vào nhiều nhất (theo gold standard SAM->code của ArDoCo, khớp tiền tố đường dẫn dài nhất).
Dùng: python3 -I score_ardoco.py <raw.json> <gt.json từ pcm_gt.py> <goldstandard_sam-code.csv> <code_dir>"""
import json, re, sys, os, csv, collections
raw, gtp, gsp, src = sys.argv[1:5]
d = json.load(open(raw)); res = d.get('result', '')
m = re.search(r'\{.*\}', res, re.S)
if d.get('is_error') or not m: print('LOI / KHONG CO JSON:', res[:300]); sys.exit()
out = json.loads(m.group(0)); gt = json.load(open(gtp))
pref = [(r['ce_ids'].rstrip('/'), r['ae_name'].split(': ', 1)[1]) for r in csv.DictReader(open(gsp)) if r['ae_name'].startswith('Component: ')]
def owner(f):
    f = f.lstrip('./'); best = None
    for p, c in pref:
        if (f == p or f.startswith(p + '/') or f.startswith(p)) and (best is None or len(p) > len(best[0])): best = (p, c)
    return best[1] if best else None
mp = {}
for c in out['components']:
    v = collections.Counter(o for o in (owner(e.get('file', '')) for e in c.get('evidence') or []) if o)
    mp[c['name']] = v.most_common(1)[0][0] if v else None
gn = set(gt['components']); pn = {v for v in mp.values() if v}
es = {tuple(e) for e in gt['edges_system']}; ei = {tuple(e) for e in gt['edges_interface']}
pe = {(mp.get(e['source']), mp.get(e['target'])) for e in out['edges']}
unm = [e for e in out['edges'] if not (mp.get(e['source']) and mp.get(e['target']))]
pe = {e for e in pe if e[0] and e[1] and e[0] != e[1]}
def prf(p, g):
    tp = len(p & g); return f'P={tp/len(p) if p else 0:.2f} R={tp/len(g) if g else 0:.2f} (TP {tp}, FP {len(p-g)}, FN {len(g-p)})'
U = lambda s: {frozenset(x) for x in s}
print(f"LLM: {len(out['components'])} comp, {len(out['edges'])} edge, {len(out.get('spec_conflicts', []))} spec_conflicts | turns {d.get('num_turns')}")
print('anh xa  ', {k: v for k, v in mp.items()})
print('nodes   ', prf(pn, gn), '| PCM khong ai phu:', sorted(gn - pn))
print('edges(system) dir  ', prf(pe, es)); print('edges(system) undir', prf(U(pe), U(es)))
print('edges(interface) dir', prf(pe, ei))
print('edge khong anh xa duoc (dau mut khong thuoc component PCM):', len(unm), [f"{e['source']}->{e['target']}" for e in unm][:8])
print('FP so voi system:', sorted(pe - es)); print('FN so voi system:', sorted(es - pe))
ok = bad = 0
for it in out['components'] + out['edges'] + out.get('spec_conflicts', []):
    for e in it.get('evidence') or []:
        p = os.path.join(src, str(e.get('file', '')).lstrip('./'))
        if os.path.isfile(p) and 1 <= int(e.get('line') or 0) <= len(open(p, errors='ignore').read().splitlines()): ok += 1
        else: bad += 1
print(f'evidence ok {ok} | sai {bad}')
for s in out.get('spec_conflicts', []): print('  CONFLICT', s.get('kind'), '|', s.get('claim', '')[:150])
