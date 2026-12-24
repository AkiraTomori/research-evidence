"""Chấm tập test theo luật đã chốt trong PREREG.md. Không đổi sau khi đóng băng.
F1/F2 (f12/): P0 agent một mình, P1 quét trước + agent, P2 + chạy lại có chọn lọc; luật P0/P1/P2 lấy nguyên guard.py.
  Lần hỏng (giữ định nghĩa tập dev): sót rõ >= 3, tức >= 3 quan hệ T mà build_gt xác nhận nhưng V0 không nói có.
  Mức bình thường của một sơ đồ: số kết luận đúng P0 thấp nhất trong các lần KHÔNG hỏng của sơ đồ đó.
  Lần hỏng được cứu nếu P2 >= mức bình thường - 1.
  F2: tỉ lệ sót T cùng package / khác package ở P0 và P1 (chỉ báo, không thuộc luật).
F5 (f5/): quan hệ 'không tham chiếu' = tên class đích không có trong file nguồn đã bỏ comment (như chan-f3-f5/score_guard.py).
  G2 giữ quan hệ V0 nói supported/conditional.
Dùng: python3 -I score_test.py"""
import os, json, re, glob, collections
H = os.path.dirname(os.path.abspath(__file__)); A, B = f'{H}/f12', f'{H}/f5'
I = json.load(open(f'{A}/inputs.json'))
WEAK = re.compile(r"not verified|not confirm|did not (open|read|verify|check)|not (opened|read|checked|inspected)|"
                  r"no import|not imported|imports? do(es)? not show|without import|no evidence found|not found", re.I)  # = guard.py
has = lambda v: v in ('supported', 'conditional')
def load(p):
    d = json.load(open(p)); t = d.get('result', '')
    try: o = json.loads(t[t.find('{'):t.rfind('}') + 1])
    except Exception: o = {}
    return {x['edge'].replace(' ', ''): x for x in o.get('edges', [])}, d.get('total_cost_usd', 0)
def flags(key, V):  # = guard.py
    det = I[key]['det']
    return sorted(e for e in I[key]['edges'] if det[e] != 'supported' and
                  (e not in V or (V[e].get('verdict') == 'not_supported' and WEAK.search(V[e].get('reason', '')))))

print('=== F1/F2 ===')
R = {}; cost = collections.Counter(); f2 = collections.defaultdict(collections.Counter)
for r in sorted(glob.glob(f'{A}/runs/*')):
    name = os.path.basename(r); key = name.rsplit('-r', 1)[0]; lab, det, pkg = I[key]['labels'], I[key]['det'], I[key]['pkg']
    V, c0 = load(f'{r}/raw.json'); cost['f12'] += c0
    p0 = {e: has(V.get(e, {}).get('verdict', '')) for e in lab}; p1 = {e: det[e] == 'supported' or p0[e] for e in lab}; p2 = dict(p1)
    rr = f'{A}/runs_rerun/{name}/raw.json'
    if os.path.exists(rr):
        W, c = load(rr); cost['rerun'] += c
        for e in flags(key, V): p2[e] = has(W.get(e, {}).get('verdict', ''))
    ok = lambda p: sum(p[e] == (l == 'T') for e, l in lab.items())
    clear = sum(1 for e, l in lab.items() if l == 'T' and det[e] == 'supported' and not p0[e])
    R[name] = dict(key=key, p0=ok(p0), p1=ok(p1), p2=ok(p2), n=len(lab), clear=clear, ans=sum(e in V for e in lab), cost=c0, broken=clear >= 3,
                   fa0=sum(p0[e] for e, l in lab.items() if l == 'F'), fa2=sum(p2[e] for e, l in lab.items() if l == 'F'))
    for e, l in lab.items():
        if l != 'T': continue
        s = 'cung' if pkg[e.split('->')[0]] == pkg[e.split('->')[1]] else 'khac'
        f2[key][s + '_n'] += 1; f2[key][s + '_sot0'] += not p0[e]; f2[key][s + '_sot1'] += not p1[e]
for n, x in R.items():
    print(f"{n:12} P0 {x['p0']}/{x['n']} P1 {x['p1']} P2 {x['p2']} | sót rõ {x['clear']} | trả lời {x['ans']} | nhận sai F P0 {x['fa0']} P2 {x['fa2']} | ${x['cost']:.2f}{'  <-- HỎNG' if x['broken'] else ''}")
broken = [n for n, x in R.items() if x['broken']]; saved = []
for n in broken:
    k = R[n]['key']; norm = [x['p0'] for x in R.values() if x['key'] == k and not x['broken']]
    if not norm: print(n, 'không có lần bình thường để so'); continue
    ok_ = R[n]['p2'] >= min(norm) - 1; saved.append(ok_)
    print(f"{n}: P0 {R[n]['p0']} -> P2 {R[n]['p2']} | mức bình thường {min(norm)}-{max(norm)} | {'CỨU ĐƯỢC' if ok_ else 'KHÔNG cứu được'}")
tot = lambda f: sum(x[f] for x in R.values()); N = max(tot("n"), 1)
print(f"Tổng {len(R)} lần: P0 {tot('p0')}/{N} ({100*tot('p0')/N:.2f}%) P1 {100*tot('p1')/N:.2f}% P2 {100*tot('p2')/N:.2f}% | lần hỏng {len(broken)} | chi phí V0 ${cost['f12']:.2f}, chạy lại ${cost['rerun']:.2f}")
for k, c in f2.items():
    print(f"F2 {k}: sót cùng package P0 {c['cung_sot0']}/{c['cung_n']} ({100*c['cung_sot0']/max(c['cung_n'],1):.1f}%) khác package {c['khac_sot0']}/{c['khac_n']} ({100*c['khac_sot0']/max(c['khac_n'],1):.1f}%) | sau P1: cùng {c['cung_sot1']} khác {c['khac_sot1']}")

print('\n=== F5 ===')
I5 = json.load(open(f'{B}/inputs.json')); L5 = json.load(open(f'{B}/labels.json')); src = {}
D5 = json.load(open(f'{B}/check_diagrams.json')) if os.path.exists(f'{B}/check_diagrams.json') else {}
def ref(key, a, b):
    if (key, a) not in src:
        s = open(os.path.join(I5[key]['repo_dir'], I5[key]['classes'][a])).read(); src[(key, a)] = re.sub(r'/\*.*?\*/|//[^\n]*', '', s, flags=re.S)
    return bool(re.search(r'\b' + b + r'\b', src[(key, a)]))
T = collections.Counter(); per = collections.defaultdict(collections.Counter); rep = collections.Counter()
for p in glob.glob(f'{B}/runs/arch-*'): cost['gen'] += json.load(open(p + '/raw.json')).get('total_cost_usd', 0)
for name, d in D5.items():
    key = d['key']; p = f'{B}/runs_g2/{name}/raw.json'; W = {}
    if os.path.exists(p): W, c = load(p); cost['g2'] += c
    for e in d['edges']:
        a, b = e.split('->'); r = ref(key, a, b); T['ref' if r else 'noref'] += 1; per[key]['ref' if r else 'noref'] += 1
        if not r: rep[f'{key}:{e}'] += 1
        T[('G2 giữ', r)] += has(W.get(e, {}).get('verdict', ''))
if D5:
    nr, rf = T['noref'], T['ref']; rate = nr / (nr + rf); rm = 1 - T[('G2 giữ', False)] / max(nr, 1); wrong = (rf - T[('G2 giữ', True)]) / max(rf, 1)
    print(f"{len(D5)} sơ đồ, {nr+rf} quan hệ | không tham chiếu {nr} ({100*rate:.1f}%) | theo package {dict((k, dict(v)) for k, v in per.items())}")
    print(f"G2: còn lại {T[('G2 giữ', False)]}/{nr} (gỡ {100*rm:.1f}%) | gỡ nhầm {rf - T[('G2 giữ', True)]}/{rf} ({100*wrong:.1f}%)")
    print('lặp lại >= 3/5 lần:', {k: v for k, v in rep.items() if v >= 3})
print('\nchi phí', {k: round(v, 2) for k, v in cost.items()}, 'tổng', round(sum(cost.values()), 2))

if R and D5:
    A_ok = bool(broken) and all(saved) and len(saved) == len(broken); A0 = not broken
    B_ok = rate >= 0.03 and rm >= 0.8 and wrong <= 0.02; B0 = rate < 0.01
    print(f'\nLUẬT: A (có lần hỏng và cứu hết) {A_ok} | A0 (không lần hỏng) {A0} | B (F5 >= 3%, G2 gỡ >= 80%, gỡ nhầm <= 2%) {B_ok} | B0 (F5 < 1%) {B0}')
    print('=> ' + ('ĐI TIẾP' if A_ok and B_ok else 'DỪNG claim độ tin cậy' if A0 and B0 else
                   'THU HẸP claim' if A_ok or B_ok else 'CƠ CHẾ KHÔNG ĐỨNG TRÊN TEST: viết lại claim'))
