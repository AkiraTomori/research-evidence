"""Chấm ngách 2: phân bố kết luận của V0 theo nhóm cạnh (cfg/app/fake) và điều kiện (nocfg/cfg).
Với cạnh cfg mà V0 nói supported ở điều kiện nocfg: in bằng chứng để kiểm tay (tìm được bằng chứng khác hay đoán).
Dùng: python3 -I score.py runs/"""
import sys, os, json, re, glob, collections
H = os.path.dirname(os.path.abspath(__file__)); L = json.load(open(os.path.join(H, 'labels.json')))
T = collections.defaultdict(collections.Counter); cost = collections.Counter()
for run in sorted(glob.glob(os.path.join(sys.argv[1], '*'))):
    cond, app = os.path.basename(run).split('-', 1)
    d = json.load(open(os.path.join(run, 'raw.json'))); cost[cond] += d.get('total_cost_usd', 0)
    try: out = json.loads(re.search(r'\{.*\}', d['result'], re.S).group(0))
    except Exception as e: print(run, 'PARSE FAIL', e); continue
    got = {x['edge'].replace(' ', ''): x for x in out['edges']}
    for e, g in L[app].items():
        x = got.get(e); v = x['verdict'] if x else 'missing'
        T[(cond, g)][v] += 1
        if g == 'cfg': print(f'  {cond:5} {app[:14]:14} {e:45} {v:13} {x and x.get("evidence")} | {x and x.get("reason","")[:140]}')
print()
for k in sorted(T): print(k, dict(T[k]), 'tổng', sum(T[k].values()))
print('chi phí', {k: round(v, 2) for k, v in cost.items()})
