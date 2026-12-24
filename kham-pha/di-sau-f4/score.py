"""Chấm F4 bước 3 theo luật trong PREREG.md.
Nhóm cạnh: C_off (điều kiện không mặc định: prompt V0 bảo ghi 'conditional'), C_on (điều kiện mặc định bật: theo prompt V0
'supported' là đúng; theo định nghĩa sản phẩm vẫn là có điều kiện), T (không điều kiện), F (giả).
Dùng: python3 -I score.py"""
import os, json, glob, collections
H = os.path.dirname(os.path.abspath(__file__)); I = json.load(open(f'{H}/inputs.json'))
C = collections.defaultdict(collections.Counter); per = collections.defaultdict(collections.Counter); cost = 0; n = 0
for p in sorted(glob.glob(f'{H}/runs/*/raw.json')):
    k = p.split('/')[-2].rsplit('-r', 1)[0]; d = json.load(open(p)); cost += d.get('total_cost_usd', 0); n += 1; t = d.get('result', '')
    try: V = {x['edge'].replace(' ', ''): x for x in json.loads(t[t.find('{'):t.rfind('}') + 1]).get('edges', [])}
    except Exception: V = {}; print(p, 'PARSE FAIL')
    on = set(I[k]['default_on'])
    for e, l in I[k]['labels'].items():
        g = 'C_on' if e in on else ('C_off' if l == 'C' else l); v = V.get(e, {}).get('verdict', 'missing')
        C[(k, g)][v] += 1; C[('TỔNG', g)][v] += 1
        if l == 'C': per[(k, e.split('->')[0], 'on' if e in on else 'off')][v] += 1
for key in sorted(C): print(f'{key[0]:6} {key[1]:5} {dict(C[key])}')
print('\nTheo class bị khóa:')
for (k, a, o), c in sorted(per.items()): print(f'  {k:6} {a:42} {o:3} {dict(c)}')
cnd = lambda g: C[('TỔNG', g)]['conditional']; tot = lambda g: sum(C[('TỔNG', g)].values())
r = cnd('C_off') / max(tot('C_off'), 1); fT = cnd('T') / max(tot('T'), 1)
print(f'\n{n} lần, ${cost:.2f} | C_off ghi conditional {cnd("C_off")}/{tot("C_off")} = {100*r:.1f}% | T ghi conditional {100*fT:.1f}% | C_on ghi conditional {cnd("C_on")}/{tot("C_on")}')
if n:
    print('LUẬT => ' + ('F4 CÓ HỆ THỐNG (< 50%)' if r < 0.5 else 'AGENT LÀM TỐT (>= 80%)' if r >= 0.8 else 'MỘT PHẦN (50-80%)')
          + (' | agent lạm dụng conditional trên T (> 10%)' if fT > 0.1 else ''))
