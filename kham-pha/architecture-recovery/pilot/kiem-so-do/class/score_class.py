"""Chấm V0 và build_gt.py (baseline deterministic) với nhãn Spoon, cấp class. Deterministic.
V0: supported -> supported; conditional -> supported (có quan hệ); not_supported, no_code, thiếu -> not_supported.
Đúng khi T -> supported, F -> not_supported. Báo thêm: số quan hệ V0 bỏ không trả lời.
Dùng: python3 -I score_class.py <class dir>"""
import sys, os, json, collections
K = sys.argv[1]; L = json.load(open(os.path.join(K, 'labels_class.json'))); D = json.load(open(os.path.join(K, 'det_class.json')))
tot = collections.defaultdict(collections.Counter); usd = sec = 0; disagree = []
for key, lab in L.items():
    p = os.path.join(K, 'runs', f'V0-{key}', 'raw.json')
    V, miss = {}, None
    if os.path.exists(p) and os.path.getsize(p):
        raw = json.load(open(p)); usd += raw.get('total_cost_usd', 0); sec += raw.get('duration_ms', 0) / 1000
        t = raw.get('result', '')
        try: J = json.loads(t[t.find('{'):t.rfind('}') + 1]); V = {x['edge'].replace(' ', ''): x['verdict'] for x in J.get('edges', [])}
        except Exception: V = None
    if V is None: print(key, 'V0 output không đọc được'); continue
    n_ans = sum(e in V for e in lab)
    for e, l in lab.items():
        v0 = {'supported': 'supported', 'conditional': 'supported'}.get(V.get(e), 'not_supported')
        for ck, v in (('V0', v0), ('build_gt', D[key][e])):
            ok = (l == 'T') == (v == 'supported')
            tot[ck][(key, l, ok)] += 1
        if (v0 == 'supported') != (D[key][e] == 'supported'): disagree.append((key[:28], e, l, V.get(e, '(không trả lời)'), D[key][e]))
    print(f'{key}: {len(lab)} quan hệ, V0 trả lời {n_ans}')
print()
for ck in ('V0', 'build_gt'):
    t = tot[ck]
    def s(cond): return sum(v for k, v in t.items() if cond(k))
    print(f"{ck}: đúng {s(lambda k: k[2])}/{s(lambda k: True)} | T {s(lambda k: k[1]=='T' and k[2])}/{s(lambda k: k[1]=='T')} | F {s(lambda k: k[1]=='F' and k[2])}/{s(lambda k: k[1]=='F')}")
    for key in L: print(f"    {key[:60]:<62} {s(lambda k: k[0]==key and k[2])}/{s(lambda k: k[0]==key)}")
print(f'V0 chi phí ${usd:.2f}, tổng thời gian {sec:.0f}s')
print('\nQuan hệ V0 và build_gt kết luận khác nhau (key, quan hệ, nhãn Spoon, V0, build_gt):')
for d in disagree: print('  ', *d)
