"""Chấm F3 bước 4 theo PREREG.md. Nhãn từ bộ quét: khai_bao, ngam_dinh, bi_chan. 'Nói có' = supported hoặc conditional.
Dùng: python3 -I score.py"""
import os, re, json, glob, collections
H = os.path.dirname(os.path.abspath(__file__)); I = json.load(open(f'{H}/inputs.json'))
has = lambda v: v in ('supported', 'conditional')
C = collections.defaultdict(collections.Counter); per = collections.defaultdict(collections.Counter); cost = collections.Counter(); n = collections.Counter()
for p in sorted(glob.glob(f'{H}/runs/*/raw.json')):
    b = re.sub(r'-r\d+$', '', p.split('/')[-2]); pr, app = b.split('-', 1)
    d = json.load(open(p)); cost[pr] += d.get('total_cost_usd', 0); n[pr] += 1; t = d.get('result', '')
    try: V = {x['edge'].replace(' ', ''): x['verdict'] for x in json.loads(t[t.find('{'):t.rfind('}') + 1]).get('edges', [])}
    except Exception: V = {}; print(p, 'PARSE FAIL')
    for e, c in I[app]['labels'].items():
        v = V.get(e, 'missing'); C[(pr, c)][v] += 1
        if c == 'ngam_dinh': per[(app[:24], e)][f'{pr}:{v}'] += 1
for k in sorted(C): print(k, dict(C[k]))
print('\nCạnh ngầm định:'); [print(' ', k, dict(v)) for k, v in sorted(per.items())]
tot = lambda pr, c: sum(C[(pr, c)].values())
yes = lambda pr, c: sum(v for k, v in C[(pr, c)].items() if has(k))
imp = lambda pr, c: C[(pr, c)]['implicit']
print(f"\nchi phí {dict((k, round(v, 2)) for k, v in cost.items())} | số lần {dict(n)}")
for pr in ('base', 'impl'):
    print(f"{pr}: ngầm định nói có {yes(pr,'ngam_dinh')}/{tot(pr,'ngam_dinh')}, ghi implicit {imp(pr,'ngam_dinh')} | khai báo nói có {yes(pr,'khai_bao')}/{tot(pr,'khai_bao')}, "
          f"ghi implicit {imp(pr,'khai_bao')} | bị chặn nói có/implicit {yes(pr,'bi_chan') + imp(pr,'bi_chan')}/{tot(pr,'bi_chan')}")
if n['impl']:
    a = imp('impl', 'ngam_dinh') >= 0.7 * tot('impl', 'ngam_dinh'); b = yes('impl', 'khai_bao') >= 0.9 * tot('impl', 'khai_bao')
    c = imp('impl', 'khai_bao') <= 0.1 * tot('impl', 'khai_bao'); d_ = yes('impl', 'bi_chan') + imp('impl', 'bi_chan') <= 0.1 * tot('impl', 'bi_chan')
    print(f"LUẬT: ngầm định ghi implicit >= 70% {a} | khai báo nói có >= 90% {b} | khai báo ghi implicit <= 10% {c} | bị chặn nói có/implicit <= 10% {d_}")
    print('=> ' + ('CƠ CHẾ "IMPLICIT" ĐẠT' if a and b and c and d_ else 'CƠ CHẾ "IMPLICIT" KHÔNG ĐẠT'))
