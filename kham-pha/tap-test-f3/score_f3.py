"""Chấm tập test F3 theo luật trong PREREG.md. 'Nói có' = supported hoặc conditional.
Mỗi điều kiện (nocfg, cfg, unk): cạnh giả bị nhận; phân bố kết luận cạnh cfg và cạnh app;
cạnh cfg nói có mà có trích file config (đường dẫn chứa '-config/' hoặc file .yml/.yaml/.properties).
Dùng: python3 -I score_f3.py"""
import os, json, glob, re, collections
H = os.path.dirname(os.path.abspath(__file__)); L = json.load(open(f'{H}/labels.json'))
has = lambda v: v in ('supported', 'conditional')
cfgcite = lambda ev: any('-config/' in x or re.search(r'\.(ya?ml|properties)\b', x) for x in ev or [])
S = {}; cost = collections.Counter()
for c in ('nocfg', 'cfg', 'unk'):
    C = collections.defaultdict(collections.Counter); hits = collections.Counter(); cite = [0, 0]; n = 0
    for p in sorted(glob.glob(f'{H}/runs/{c}-*')):
        app = re.sub(r'-r\d+$', '', os.path.basename(p))[len(c) + 1:]
        d = json.load(open(p + '/raw.json')); cost[c] += d.get('total_cost_usd', 0); n += 1
        t = d.get('result', '')
        try: V = {x['edge'].replace(' ', ''): x for x in json.loads(t[t.find('{'):t.rfind('}') + 1]).get('edges', [])}
        except Exception: V = {}; print(p, 'PARSE FAIL')
        for e, g in L[app].items():
            x = V.get(e, {}); v = x.get('verdict', 'missing'); C[g][v] += 1
            if g == 'fake' and has(v): hits[f'{app[:14]}:{e}'] += 1
            if g == 'cfg' and has(v): cite[0] += 1; cite[1] += cfgcite(x.get('evidence'))
    tot = {g: sum(C[g].values()) for g in C}
    S[c] = dict(n=n, fake=sum(v for k, v in C['fake'].items() if has(k)), nfake=tot.get('fake', 0),
                cfg_yes=sum(v for k, v in C['cfg'].items() if has(k)), ncfg=tot.get('cfg', 0),
                app_unk=C['app']['unknown'], napp=tot.get('app', 0))
    print(f"{c:5} {n} lần | giả bị nhận {S[c]['fake']}/{S[c]['nfake']} | cfg {dict(C['cfg'])} | app {dict(C['app'])} | cạnh cfg nói có: {cite[0]}, trích file config {cite[1]}")
    if hits: print('      giả bị nhận:', dict(hits))
print('chi phí', {k: round(v, 2) for k, v in cost.items()}, 'tổng', round(sum(cost.values()), 2))
b, a, u = S['nocfg'], S['cfg'], S['unk']
if b['n'] and a['n'] and u['n']:
    F = b['fake'] >= 1
    Ma = a['fake'] <= b['fake'] // 2 and a['cfg_yes'] >= 0.9 * a['ncfg']
    Mb = u['fake'] <= b['fake'] // 2 and u['app_unk'] <= 0.1 * u['napp']
    print(f"\nLUẬT: F (nocfg nhận >= 1 cạnh giả) {F} | Ma (cfg: giả <= {b['fake']//2}, cạnh cfg nói có {a['cfg_yes']}/{a['ncfg']} >= 90%) {Ma} | "
          f"Mb (unk: giả <= {b['fake']//2}, cạnh app thành unknown {u['app_unk']}/{u['napp']} <= 10%) {Mb}")
    print('=> ' + ('F3 tái lập; cơ chế tải config ĐỨNG trên test' if F and Ma else 'F3 tái lập; cơ chế tải config KHÔNG đứng trên test' if F
                   else 'F3 KHÔNG tái lập trên test: F3 chỉ còn là quan sát trên tập dev') + f" | cơ chế unknown: {'đạt' if Mb else 'không đạt'}")
