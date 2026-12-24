"""Chấm F3, F4, F5 qua nhiều lần chạy. Mỗi cấu hình gộp lần chạy cũ (cùng đầu vào, cùng prompt đã đóng băng) với lần mới.
F3 (bang-chung-ngoai-repo, prompt V0 gốc): theo điều kiện nocfg/cfg, mỗi lần chạy đếm
    - cạnh 'cfg' (bằng chứng đã biết chỉ ở repo config): supported bao nhiêu, trong đó có trích file repo config không;
    - cạnh giả: bị nhận (supported/conditional) bao nhiêu, liệt kê.
    Cạnh giả có node 'user' bị loại khỏi đếm (lỗi ánh xạ node đã biết).
F4 (sơ đồ chủ repo apollo HEAD, mall; prompt gốc và prompt dặn build mặc định): kết luận cho 4 quan hệ nhãn C qua từng lần.
F5 (sinh-so-do-class, chế độ arch): mỗi lần, số quan hệ không có tham chiếu trực tiếp (tên class đích không có trong code
    nguồn đã bỏ comment); quan hệ nào lặp lại qua nhiều lần.
Dùng: python3 -I score.py <Research root>"""
import sys, os, json, re, glob, collections
R = sys.argv[1]; KP = os.path.join(R, 'kham-pha'); K = os.path.join(R, 'luu-tru/architecture-recovery/pilot/kiem-so-do')
def res(p):
    d = json.load(open(p)); t = d.get('result', '')
    return json.loads(t[t.find('{'):t.rfind('}') + 1]), d.get('total_cost_usd', 0)
cost = collections.Counter()

print('=== F3 ===')
L3 = json.load(open(os.path.join(KP, 'bang-chung-ngoai-repo/labels.json')))
runs = glob.glob(os.path.join(KP, 'bang-chung-ngoai-repo/runs/*')) + glob.glob(os.path.join(KP, 'di-sau-f3-f5/runs/f3/*'))
agg = collections.defaultdict(collections.Counter); fake_hits = collections.defaultdict(collections.Counter); nruns = collections.Counter()
for r in sorted(runs):
    name = os.path.basename(r); cond, app = name.split('-', 1); app = re.sub(r'-r\d+$', '', app)
    o, c = res(os.path.join(r, 'raw.json')); cost['F3' if 'di-sau' in r else 'cu'] += c
    V = {x['edge'].replace(' ', ''): x for x in o['edges']}; nruns[cond] += 1
    for e, g in L3[app].items():
        if g == 'fake' and 'user' in e.split('->'): continue
        x = V.get(e, {}); v = x.get('verdict', 'missing'); a = agg[cond]
        a[g + '_n'] += 1
        if g == 'cfg' and v == 'supported':
            a['cfg_sup'] += 1
            ev = ' '.join(x.get('evidence', []))
            if not ev.startswith('app/') and any(not s.startswith('app/') for s in x.get('evidence', [])): a['cfg_sup_cfgfile'] += 1
        if g == 'fake' and v in ('supported', 'conditional'): a['fake_acc'] += 1; fake_hits[cond][f'{app[:12]}:{e}'] += 1
        if g == 'app' and v in ('supported', 'conditional'): a['app_sup'] += 1
for cond, a in agg.items():
    print(f'{cond}: {nruns[cond]} lần | cfg supported {a["cfg_sup"]}/{a["cfg_n"]} (trích file repo config: {a["cfg_sup_cfgfile"]}) | '
          f'giả bị nhận {a["fake_acc"]}/{a["fake_n"]} | app có {a["app_sup"]}/{a["app_n"]}')
    if fake_hits[cond]: print('   giả bị nhận:', dict(fake_hits[cond]))

print('\n=== F4 ===')
L4 = json.load(open(os.path.join(K, 'labels.json')))
C = {k: [e for e, l in L4[k].items() if l == 'C'] for k in ('apollo', 'mall')}
runs = [(p, 'goc') for p in glob.glob(os.path.join(K, 'runs/V0-*-r*'))] + \
       [(p, 'build') for p in glob.glob(os.path.join(K, 'bon-cho-ho/runs/TN2-post-build')) + glob.glob(os.path.join(K, 'bon-cho-ho/runs/TN2-mall-build'))] + \
       [(p, os.path.basename(p).split('-')[1]) for p in glob.glob(os.path.join(KP, 'di-sau-f3-f5/runs/f4/*'))]
tab = collections.defaultdict(lambda: collections.defaultdict(collections.Counter))
for p, pr in sorted(runs):
    key = 'mall' if 'mall' in os.path.basename(p) else 'apollo'
    o, c = res(os.path.join(p, 'raw.json')); cost['F4' if 'di-sau' in p else 'cu'] += c
    V = {x['edge'].replace(' ', ''): x['verdict'] for x in o['edges']}
    for e in C[key]: tab[pr][e][V.get(e, 'missing')] += 1
for pr in tab:
    for e, cnt in tab[pr].items(): print(f'{pr:5} {e:28} {dict(cnt)}')

print('\n=== F5 ===')
I5 = json.load(open(os.path.join(KP, 'sinh-so-do-class/inputs.json')))
runs = glob.glob(os.path.join(KP, 'sinh-so-do-class/runs/arch-*')) + glob.glob(os.path.join(KP, 'di-sau-f3-f5/runs/f5/*'))
rec = collections.defaultdict(collections.Counter); per = collections.defaultdict(list)
src_cache = {}
for p in sorted(runs):
    key = re.sub(r'-r\d+$', '', os.path.basename(p)).replace('arch-', '')
    o, c = res(os.path.join(p, 'raw.json')); cost['F5' if 'di-sau' in p else 'cu'] += c
    cls = I5[key]['classes']; n = inv = 0
    for x in o['edges']:
        a, b = [s.strip() for s in x['edge'].replace(' ', '').split('->')]
        if a not in cls or b not in cls or a == b: continue
        n += 1
        if (key, a) not in src_cache:
            s = open(os.path.join(I5[key]['repo_dir'], cls[a])).read(); src_cache[(key, a)] = re.sub(r'/\*.*?\*/|//[^\n]*', '', s, flags=re.S)
        if not re.search(r'\b' + b + r'\b', src_cache[(key, a)]): inv += 1; rec[key][f'{a}->{b}'] += 1
    per[key].append((inv, n))
T = [0, 0]
for key, v in per.items():
    T[0] += sum(i for i, _ in v); T[1] += sum(n for _, n in v)
    print(f'{key}: {len(v)} lần, không có tham chiếu trực tiếp theo lần: {[f"{i}/{n}" for i, n in v]} | lặp ≥3 lần: {[e for e, k in rec[key].items() if k >= 3]}')
print(f'F5 tổng: {T[0]}/{T[1]} ({100*T[0]/T[1]:.1f}%)')
print('\nchi phí mới', {k: round(v, 2) for k, v in cost.items() if k != 'cu'}, '| cũ', round(cost['cu'], 2))
