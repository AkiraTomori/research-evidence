"""F2 (sót quan hệ cùng package): phân tích lại 40 lần chạy V0 đã có (dev: di-sau-f1-f2/runs, test: tap-test/f12/runs). Không gọi LLM.
Chỉ xét quan hệ T mà build_gt xác nhận (có tham chiếu trực tiếp). Tách lần chạy BÌNH THƯỜNG (sót rõ < 3) khỏi lần HỎNG (F1),
để biết F2 có phải chỉ là biểu hiện của F1 không. In: tỉ lệ sót cùng/khác package ở lần bình thường, từng quan hệ bị sót kèm lý do,
kiểm định Fisher một phía.
Dùng: python3 -I phan_tich_f2.py"""
import json, glob, os, collections
from math import comb
KP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
has = lambda v: v in ('supported', 'conditional'); tot = collections.Counter()
for tag, path in (('dev', 'di-sau-f1-f2'), ('test', 'tap-test/f12')):
    I = json.load(open(f'{KP}/{path}/inputs.json')); miss = collections.defaultdict(list); nr = collections.Counter()
    for p in sorted(glob.glob(f'{KP}/{path}/runs/*/raw.json')):
        name = p.split('/')[-2]; k = name.rsplit('-r', 1)[0]; d = I[k]; t = json.load(open(p))['result']
        try: V = {x['edge'].replace(' ', ''): x for x in json.loads(t[t.find('{'):t.rfind('}') + 1]).get('edges', [])}
        except Exception: V = {}
        lab, det, pkg = d['labels'], d['det'], d['pkg']
        clear = [e for e, l in lab.items() if l == 'T' and det[e] == 'supported' and not has(V.get(e, {}).get('verdict', ''))]
        if len(clear) >= 3: continue  # lần hỏng (F1)
        nr[k] += 1
        for e, l in lab.items():
            if l != 'T' or det[e] != 'supported': continue
            s = 'cung' if pkg[e.split('->')[0]] == pkg[e.split('->')[1]] else 'khac'
            tot[s + '_n'] += 1
            if e in clear:
                tot[s + '_sot'] += 1
                if s == 'cung': miss[(k, e)].append((name[-2:], V.get(e, {}).get('reason', '')[:120]))
    print(f'== {tag}: lần bình thường {dict(nr)}')
    for (k, e), L in sorted(miss.items(), key=lambda x: -len(x[1])): print(f'  {k}:{e} sót {len(L)}/{nr[k]} | {L[0][1]}')
a, n1, b, n2 = tot['cung_sot'], tot['cung_n'], tot['khac_sot'], tot['khac_n']; N, K = n1 + n2, a + b
p = sum(comb(n1, k) * comb(n2, K - k) for k in range(a, K + 1)) / comb(N, K)
print(f'\nLần bình thường, dev + test: cùng package sót {a}/{n1} ({100*a/n1:.2f}%), khác package {b}/{n2} ({100*b/n2:.2f}%), Fisher một phía p = {p:.2g}')
