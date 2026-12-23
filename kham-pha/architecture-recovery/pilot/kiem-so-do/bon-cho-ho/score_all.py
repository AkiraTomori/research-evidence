"""Chấm 4 thí nghiệm chỗ hở của V0. Deterministic, đọc output thô, không gọi LLM.
TN1 ổn định: V0 chạy 3 lần (r1, r2, r3) trên apollo, mall, 4 sơ đồ class; đếm quan hệ đổi kết luận.
TN2 bản build mặc định: kết luận cho apollo AdminService->ConfigService ở 2 commit, prompt gốc và prompt dặn build.
TN3 sơ đồ lớn: V0 và build_gt trên sơ đồ gộp 263 quan hệ, nhãn Spoon.
TN4 quy ước: (a) chấm lại TN1 cấp class theo 3 bộ nhãn K0 Spoon, K1 trực tiếp (mọi hit build_gt kể cả exception),
  K2 = K1 cộng gián tiếp qua 1 class trung gian (đường A->X->B trong đồ thị K1); (b) V0 với quy ước "chỉ trực tiếp" ghi trong prompt, chấm theo K1.
Dùng: python3 -I score_all.py"""
import os, json, collections
H = os.path.dirname(os.path.abspath(__file__)); K = os.path.join(H, '..'); C = os.path.join(K, 'class')
J = lambda *p: json.load(open(os.path.join(*p)))
def v0(path):
    p = os.path.join(path, 'raw.json')
    if not os.path.exists(p) or not os.path.getsize(p): return None, 0
    raw = json.load(open(p)); t = raw.get('result', '')
    try: o = json.loads(t[t.find('{'):t.rfind('}') + 1])
    except Exception: return None, raw.get('total_cost_usd', 0)
    return {x['edge'].replace(' ', ''): x['verdict'] for x in o.get('edges', [])}, raw.get('total_cost_usd', 0)
WANT = {'T': 'supported', 'F': 'not_supported', 'C': 'conditional', 'N': 'no_code'}
cls2 = lambda v: 'supported' if v in ('supported', 'conditional') else 'not_supported'
cost = collections.Counter()
print('=== TN1: ổn định qua 3 lần chạy ===')
Ls, Lc = J(K, 'labels.json'), J(C, 'labels_class.json')
sets = [(r, os.path.join(K, 'runs', f'V0-{r}-r{{}}'), Ls[r], False) for r in ('apollo', 'mall')]
sets += [(k, os.path.join(C, 'runs', f'V0-{k}') + '{}', Lc[k], True) for k in Lc]
flip_tot = n_tot = 0
for name, pat, lab, is_cls in sets:
    runs = []
    for i in (1, 2, 3):
        p = pat.format('' if (is_cls and i == 1) else (f'-r{i}' if is_cls else i))
        V, c = v0(p); cost['TN1' if i > 1 else 'cu'] += c; runs.append(V)
    if any(V is None for V in runs): print(name, 'thiếu output', [V is None for V in runs]); continue
    acc = []
    for V in runs:
        acc.append(sum((cls2(V.get(e, '')) == ('supported' if l == 'T' else 'not_supported')) if is_cls else (V.get(e) == WANT[l]) for e, l in lab.items()))
    flips = [e for e in lab if len({(cls2(V.get(e, '')) if is_cls else V.get(e, 'thiếu')) for V in runs}) > 1]
    flip_tot += len(flips); n_tot += len(lab)
    print(f"{name[:58]:<60} đúng {acc} /{len(lab)} | đổi kết luận {len(flips)}" + (f": {flips[:4]}" if flips else ''))
print(f'Tổng: {flip_tot}/{n_tot} quan hệ đổi kết luận giữa 3 lần ({100*flip_tot/max(n_tot,1):.1f}%)')
print('\n=== TN2: bản build mặc định (apollo AdminService->ConfigService) ===')
L2 = J(H, 'labels_tn2.json'); e2 = 'AdminService->ConfigService'
for tag, path, labk in [('sau PR, prompt gốc r1', os.path.join(K, 'runs', 'V0-apollo-r1'), 'apollo_post_3e4d152'),
                        ('sau PR, prompt gốc r2', os.path.join(K, 'runs', 'V0-apollo-r2'), 'apollo_post_3e4d152'),
                        ('sau PR, prompt gốc r3', os.path.join(K, 'runs', 'V0-apollo-r3'), 'apollo_post_3e4d152'),
                        ('trước PR, prompt gốc', os.path.join(H, 'runs', 'TN2-pre-goc'), 'apollo_pre_4c527a46'),
                        ('trước PR, prompt dặn build', os.path.join(H, 'runs', 'TN2-pre-build'), 'apollo_pre_4c527a46'),
                        ('sau PR, prompt dặn build', os.path.join(H, 'runs', 'TN2-post-build'), 'apollo_post_3e4d152')]:
    V, c = v0(path); cost['TN2'] += c if 'TN2' in path else 0
    if V is None: print(tag, 'chưa có'); continue
    lab = L2[labk]; ok = sum(V.get(e) == WANT[l] for e, l in lab.items())
    print(f"{tag:<28} {e2}: {V.get(e2)} (đáp án {WANT[lab[e2]]}) | cả sơ đồ đúng {ok}/{len(lab)}")
V, c = v0(os.path.join(H, 'runs', 'TN2-mall-build')); cost['TN2'] += c
if V: print(f"mall, prompt dặn build: đúng {sum(V.get(e) == WANT[l] for e, l in Ls['mall'].items())}/{len(Ls['mall'])}",
           '| sai:', [(e, V.get(e)) for e, l in Ls['mall'].items() if V.get(e) != WANT[l]])
print('\n=== TN3: sơ đồ gộp 263 quan hệ ===')
L3, D3 = J(H, 'labels_tn3.json')['maven_union'], J(H, 'det_tn3.json')['maven_union']
V, c = v0(os.path.join(H, 'runs', 'TN3-maven_union')); cost['TN3'] += c
if V is None: print('chưa có hoặc output không đọc được')
else:
    ans = sum(e in V for e in L3)
    for nm, f in (('V0', lambda e: cls2(V.get(e, ''))), ('build_gt', lambda e: D3[e])):
        ok = sum(f(e) == ('supported' if l == 'T' else 'not_supported') for e, l in L3.items())
        t = sum(f(e) == 'supported' for e, l in L3.items() if l == 'T'); fo = sum(f(e) == 'not_supported' for e, l in L3.items() if l == 'F')
        print(f'{nm:<9} đúng {ok}/{len(L3)} ({100*ok/len(L3):.1f}%) | T {t}/{sum(l=="T" for l in L3.values())} | F {fo}/{sum(l=="F" for l in L3.values())}')
    print(f'V0 trả lời {ans}/{len(L3)} quan hệ (thiếu tính là not_supported)')
print('\n=== TN4a: cùng kết quả, 3 quy ước nhãn (cấp class) ===')
GT = {}
for k in Lc:
    proj, tgt = k.split('__')[0], k.split('__')[1]
    g = J(K, '..', 'ngoai-dokovic-c3', 'gt_out', f'{proj}__{tgt}.json')
    GT[k] = {tuple(x['edge'].split('->')) for x in g['edges'] if x['status'] in ('verified', 'weak_exception_only')}
def labs(k):
    k1 = {e: ('T' if tuple(e.split('->')) in GT[k] else 'F') for e in Lc[k]}
    succ = collections.defaultdict(set)
    for a, b in GT[k]: succ[a].add(b)
    k2 = {e: ('T' if k1[e] == 'T' or any(e.split('->')[1] in succ[x] for x in succ[e.split('->')[0]]) else 'F') for e in Lc[k]}
    return {'K0 Spoon': Lc[k], 'K1 trực tiếp': k1, 'K2 trực tiếp+gián tiếp': k2}
Dc = J(C, 'det_class.json')
for kn in ('K0 Spoon', 'K1 trực tiếp', 'K2 trực tiếp+gián tiếp'):
    res = collections.Counter()
    for k in Lc:
        lab = labs(k)[kn]
        for i, suf in enumerate(('', '-r2', '-r3'), 1):
            V, _ = v0(os.path.join(C, 'runs', f'V0-{k}{suf}'))
            if V: res[f'V0 r{i}'] += sum(cls2(V.get(e, '')) == ('supported' if l == 'T' else 'not_supported') for e, l in lab.items())
        res['build_gt'] += sum(Dc[k][e] == ('supported' if l == 'T' else 'not_supported') for e, l in lab.items())
        res['n'] += len(lab)
    print(f"{kn:<24}", ' | '.join(f'{x} {res[x]}/{res["n"]}' for x in ('V0 r1', 'V0 r2', 'V0 r3', 'build_gt')))
print('\n=== TN4b: quy ước "chỉ trực tiếp" ghi trong prompt, chấm theo K1 ===')
tot = collections.Counter()
for k in Lc:
    V, c = v0(os.path.join(H, 'runs', f'TN4b-{k}')); cost['TN4b'] += c
    V1, _ = v0(os.path.join(C, 'runs', f'V0-{k}'))
    if V is None: print(k, 'chưa có'); continue
    L = labs(k); k1, k2 = L['K1 trực tiếp'], L['K2 trực tiếp+gián tiếp']
    ind = [e for e in Lc[k] if k1[e] == 'F' and k2[e] == 'T']
    tot['ok'] += sum(cls2(V.get(e, '')) == ('supported' if l == 'T' else 'not_supported') for e, l in k1.items())
    tot['ok_r1'] += sum(cls2(V1.get(e, '')) == ('supported' if l == 'T' else 'not_supported') for e, l in k1.items())
    tot['n'] += len(k1); tot['ind'] += len(ind)
    tot['ind_rej'] += sum(cls2(V.get(e, '')) == 'not_supported' for e in ind); tot['ind_rej_r1'] += sum(cls2(V1.get(e, '')) == 'not_supported' for e in ind)
print(f"Theo K1: prompt quy ước {tot['ok']}/{tot['n']}, prompt gốc r1 {tot['ok_r1']}/{tot['n']}. "
      f"Quan hệ chỉ gián tiếp: {tot['ind']}; bị loại (đúng quy ước) {tot['ind_rej']} với prompt quy ước, {tot['ind_rej_r1']} với prompt gốc")
print('\nChi phí (USD theo giá API):', {k: round(v, 2) for k, v in cost.items()}, 'mới:', round(sum(v for k, v in cost.items() if k != 'cu'), 2))
