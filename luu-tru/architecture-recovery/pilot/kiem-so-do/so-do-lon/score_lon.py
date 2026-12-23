"""Chấm 3 phần thí nghiệm sơ đồ lớn. Nhãn Spoon. Deterministic, chỉ đọc output thô.
Kết luận V0: supported/conditional -> có quan hệ; còn lại hoặc không trả lời -> không có.
'chưa mở' = số lần output V0 tự ghi "did not open" / "did not confirm" / "not opened" / "did not read".
Dùng: python3 -I score_lon.py"""
import os, json, re, collections
H = os.path.dirname(os.path.abspath(__file__)); BH = os.path.join(H, '..', 'bon-cho-ho'); R = os.path.join(H, 'runs')
J = lambda p: json.load(open(p))
def v0(d):
    p = os.path.join(d, 'raw.json')
    if not os.path.exists(p) or not os.path.getsize(p): return None, 0, 0, 0
    raw = J(p); t = raw.get('result', '')
    nop = len(re.findall(r"did not (open|confirm|read|verify)|not opened|didn't open", t, re.I))
    try: o = json.loads(t[t.find('{'):t.rfind('}') + 1])
    except Exception: return None, raw.get('total_cost_usd', 0), nop, raw.get('duration_ms', 0) / 1000
    return {x['edge'].replace(' ', ''): x['verdict'] for x in o.get('edges', [])}, raw.get('total_cost_usd', 0), nop, raw.get('duration_ms', 0) / 1000
has = lambda v: v in ('supported', 'conditional')
def sc(pred, lab):
    n = len(lab); ok = sum(pred(e) == (l == 'T') for e, l in lab.items())
    t = sum(pred(e) for e, l in lab.items() if l == 'T'); nt = sum(l == 'T' for l in lab.values())
    f = sum(not pred(e) for e, l in lab.items() if l == 'F')
    return f'{ok}/{n} ({100*ok/n:.1f}%) | T {t}/{nt} | F {f}/{n-nt}'
cost = collections.Counter()
L3 = J(os.path.join(BH, 'labels_tn3.json'))['maven_union']; T3 = J(os.path.join(BH, 'det_tn3.json'))['maven_union']
L1, T1 = J(os.path.join(H, 'labels_p1.json')), J(os.path.join(H, 'det_p1.json'))
print('=== Phần 1: cỡ sơ đồ (maven, sơ đồ nhỏ nằm trong sơ đồ lớn) ===')
rows = [(f'sub{n}', os.path.join(R, f'P1-sub{n}-r1'), L1[f'maven_sub{n}'], T1[f'maven_sub{n}']) for n in (50, 100, 150, 200)]
rows += [('full263 r1 (TN3)', os.path.join(BH, 'runs', 'TN3-maven_union'), L3, T3)]
rows += [(f'full263 {r}', os.path.join(R, f'P1-full263-{r}'), L3, T3) for r in ('r2', 'r3')]
for nm, d, lab, det in rows:
    V, c, nop, s = v0(d); cost['P1' if 'TN3' not in d else 'cu'] += c
    if V is None: print(nm, 'chưa có'); continue
    print(f'{nm:<17} V0 {sc(lambda e: has(V.get(e, "")), lab)} | chưa mở {nop} | ${c:.2f} {s:.0f}s || build_gt {sc(lambda e: det[e] == "supported", lab)}')
print('\n=== Phần 2: sơ đồ cài lỗi 250 quan hệ, 3 repo mới ===')
D2, L2, T2 = J(os.path.join(H, 'diagrams_p2.json')), J(os.path.join(H, 'labels_p2.json')), J(os.path.join(H, 'det_p2.json'))
for k in D2:
    lab, kind = L2[k]['labels'], L2[k]['kind']
    V, c, nop, s = v0(os.path.join(R, f'P2-{k}-r1')); cost['P2'] += c
    if V is None: print(k, 'chưa có'); continue
    by = collections.Counter()
    for e in lab:
        if has(V.get(e, '')) != (lab[e] == 'T'): by['V0 sai ' + kind[e]] += 1
        if (T2[k][e] == 'supported') != (lab[e] == 'T'): by['build_gt sai ' + kind[e]] += 1
    print(f'{k:<7} V0 {sc(lambda e: has(V.get(e, "")), lab)} | trả lời {sum(e in V for e in lab)}/250 | chưa mở {nop} | ${c:.2f} {s:.0f}s')
    print(f'{"":<7} build_gt {sc(lambda e: T2[k][e] == "supported", lab)} | lỗi theo loại: {dict(sorted(by.items()))}')
print('\n=== Phần 3: hai cách sửa trên 4 sơ đồ lớn ===')
ALL = {'maven_union': (L3, T3, os.path.join(BH, 'runs', 'TN3-maven_union'))}
for k in D2: ALL[k] = (L2[k]['labels'], T2[k], os.path.join(R, f'P2-{k}-r1'))
PB = J(os.path.join(H, 'diagrams_p3B.json'))
tot = collections.defaultdict(collections.Counter)
for k, (lab, det, d0) in ALL.items():
    V0, c0, n0, _ = v0(d0)
    VA, cA, nA, sA = v0(os.path.join(R, f'P3-{k}__A')); cost['P3A'] += cA
    VB, cB, nB, sB = {}, 0, 0, 0; okB = True
    for ck in [x for x in PB if x.startswith(k + '__B')]:
        v, c, n, s = v0(os.path.join(R, f'P3-{ck}')); cB += c; nB += n; sB = max(sB, s)
        if v is None: okB = False
        else: VB.update(v)
    cost['P3B'] += cB
    preds = {'build_gt': lambda e: det[e] == 'supported'}
    if V0: preds['V0 một agent'] = lambda e: has(V0.get(e, ''))
    if VA: preds['A quét trước + agent'] = lambda e: det[e] == 'supported' or has(VA.get(e, ''))
    if okB and VB: preds['B chia nhỏ'] = lambda e: has(VB.get(e, ''))
    print(k)
    for nm, p in preds.items():
        extra = {'V0 một agent': f' | ${c0:.2f}, chưa mở {n0}', 'A quét trước + agent': f' | ${cA:.2f}, chưa mở {nA}', 'B chia nhỏ': f' | ${cB:.2f} (song song, lâu nhất {sB:.0f}s), chưa mở {nB}'}.get(nm, ' | $0')
        print(f'   {nm:<22} {sc(p, lab)}{extra}')
        tot[nm]['ok'] += sum(p(e) == (l == 'T') for e, l in lab.items()); tot[nm]['n'] += len(lab)
print('Tổng 4 sơ đồ:', ' | '.join(f"{nm} {v['ok']}/{v['n']} ({100*v['ok']/v['n']:.1f}%)" for nm, v in tot.items()))
print('\nChi phí mới (USD theo giá API):', {k: round(v, 2) for k, v in cost.items() if k != 'cu'}, 'tổng', round(sum(v for k, v in cost.items() if k != 'cu'), 2))
