"""Chấm theo PREREG.md. Dùng: python3 -I score.py"""
import json, os, sys, glob, collections, math
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'mvp-nho'))
import archcheck as M
I = json.load(open(os.path.join(H, 'inputs.json'))); MAIN = ['apollo', 'sba', 'mall']
def wilson(k, n, z=1.96):
    if not n: return (0, 0)
    p = k / n; d = 1 + z * z / n; c = (p + z * z / (2 * n)) / d; h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return round(100 * (c - h), 1), round(100 * (c + h), 1)
cat = {}; tot = collections.Counter()
for key in MAIN:
    v = I[key]; repo, C = v['repo_dir'], v['classes']
    deps = collections.defaultdict(set)
    for c in json.load(open(v['spoon']))['classes']: deps[c['name']] |= set(c['depends_on_internal'])
    for e in v['edges']:
        a, b = e.split('->'); ref = bool(M.prescan(repo, C, a, b)); ind = bool(M.indirect(repo, C, a, b)[0])
        g = 'S' if b in deps[a] else 'R' if a in deps[b] else 'N'
        cat[(key, e)] = {'g': g, 'ref': ref, 'ind': ind, 'U': g == 'N' and not ref and not ind}
        tot[(key, g)] += 1; tot[(key, 'U')] += cat[(key, e)]['U']; tot[(key, 'Nref')] += g == 'N' and ref
print('## Phân loại mũi tên (không dùng agent)')
for key in MAIN: print(key, len(I[key]['edges']), {k[1]: n for k, n in tot.items() if k[0] == key})
n_all = sum(len(I[k]['edges']) for k in MAIN); n_U = sum(c['U'] for c in cat.values())
F = n_U / n_all; print(f'F: U {n_U}/{n_all} = {100*F:.1f}% (Wilson {wilson(n_U, n_all)}) -> {"đạt" if F >= 0.03 else "KHÔNG đạt"} (≥ 3%)')
runs = {}; fails = 0
for key in MAIN:
    for r in range(1, 6):
        p = os.path.join(H, 'runs', f'{key}-r{r}', 'result.json')
        if not os.path.exists(p): fails += 1; continue
        runs[(key, r)] = {x['edge']: x for x in json.load(open(p))['edges']}
cost = sum(c for (key, r) in runs for _, c, _ in json.load(open(os.path.join(H, 'runs', f'{key}-r{r}', 'result.json')))['log'])
o = collections.Counter()
for (key, r), E in runs.items():
    for e, x in E.items():
        c = cat[(key, e)]; grp = 'U' if c['U'] else c['g'] + ('ref' if c['ref'] else '')
        o[(grp, x['outcome'])] += 1
        if c['g'] == 'S': o[('S*', x['outcome'])] += 1
print('\n## Kết quả công cụ (gộp lượt)')
for grp in sorted({g for g, _ in o}): print(grp, {k[1]: n for k, n in o.items() if k[0] == grp})
sN = sum(n for (g, _), n in o.items() if g == 'S*'); sD = o[('S*', 'bỏ')]
uN = sum(n for (g, _), n in o.items() if g == 'U'); uG = uN - o[('U', 'giữ trực tiếp')]
m1 = sD / sN if sN else 0; m2 = uG / uN if uN else 0
print(f'M1 bỏ nhầm: {sD}/{sN} = {100*m1:.2f}% -> {"đạt" if m1 <= 0.02 else "KHÔNG đạt"} (≤ 2%)')
print(f'M2 gỡ được: {uG}/{uN} = {100*m2:.1f}% (Wilson {wilson(uG, uN)}) -> {"đạt" if m2 >= 0.8 else "KHÔNG đạt"} (≥ 80%)')
print(f'Lượt lỗi: {fails}/15 -> {"đạt" if fails <= 2 else "KHÔNG đạt"}; chi phí ${cost:.2f}')
ok = F >= 0.03 and m1 <= 0.02 and m2 >= 0.8 and fails <= 2
print('KẾT LUẬN:', 'ĐẠT' if ok else 'KHÔNG ĐẠT')
json.dump({f'{k}|{e}': c for (k, e), c in cat.items()}, open(os.path.join(H, 'categories.json'), 'w'), indent=1, ensure_ascii=False)
