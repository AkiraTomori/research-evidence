"""Chấm sơ đồ agent sinh so với nhãn Spoon (labels.json).
- full: precision, recall, F1.
- arch: precision là số chính (sơ đồ kiến trúc được phép lược quan hệ); recall chỉ để tham khảo.
Quan hệ không có trong Spoon được phân loại: ngược chiều (B->A có), gián tiếp (có đường A->...->B), không có đường.
Tên class lạ (ngoài danh sách) đếm riêng, không tính vào precision.
Dùng: python3 -I score_gen.py runs/"""
import sys, os, json, re, glob
HERE = os.path.dirname(os.path.abspath(__file__))
L = json.load(open(os.path.join(HERE, 'labels.json')))
I = json.load(open(os.path.join(HERE, 'inputs.json')))

def parse(raw):
    d = json.load(open(raw)); txt = d.get('result', '')
    m = re.search(r'\{.*\}', txt, re.S)
    return json.loads(m.group(0))['edges'], d.get('total_cost_usd', 0)

def reach(adj, a, b):
    seen, st = {a}, [a]
    while st:
        x = st.pop()
        for y in adj.get(x, ()):
            if y == b: return True
            if y not in seen: seen.add(y); st.append(y)
    return False

tot = {}
for run in sorted(glob.glob(os.path.join(sys.argv[1], '*'))):
    name = os.path.basename(run); mode, key = name.split('-')[0], name.split('-')[1]
    try: edges, cost = parse(os.path.join(run, 'raw.json'))
    except Exception as e: print(name, 'PARSE FAIL', e); continue
    gt = set(L[key]); cls = set(I[key]['classes'])
    adj = {}
    for e in gt: a, b = e.split('->'); adj.setdefault(a, set()).add(b)
    pred, unknown = set(), 0
    for e in edges:
        a, b = [x.strip() for x in e['edge'].replace(' ', '').split('->')]
        if a not in cls or b not in cls: unknown += 1; continue
        if a != b: pred.add(f'{a}->{b}')
    tp = pred & gt; fp = sorted(pred - gt)
    rev = [e for e in fp if '->'.join(e.split('->')[::-1]) in gt]
    ind = [e for e in fp if e not in rev and reach(adj, *e.split('->'))]
    none = [e for e in fp if e not in rev and e not in ind]
    P = len(tp) / len(pred) if pred else 0; R = len(tp) / len(gt)
    F = 2 * P * R / (P + R) if P + R else 0
    print(f'{name}: pred {len(pred)} gt {len(gt)} tp {len(tp)} P {P:.3f} R {R:.3f} F1 {F:.3f} | FP ngược {len(rev)} gián tiếp {len(ind)} không đường {len(none)} | tên lạ {unknown} | ${cost:.2f}')
    if none: print('   không đường:', none)
    t = tot.setdefault(mode, [0, 0, 0, 0.0]); t[0] += len(pred); t[1] += len(gt); t[2] += len(tp); t[3] += cost
for m, (p, g, tp, c) in tot.items():
    P, R = tp / p if p else 0, tp / g
    print(f'TỔNG {m}: P {P:.3f} R {R:.3f} F1 {2*P*R/(P+R) if P+R else 0:.3f} ${c:.2f}')
