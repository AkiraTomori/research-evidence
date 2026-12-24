"""Đo cơ chế chặn F1, F2 trên 20 output V0 có sẵn (runs/). Thiết kế SAU khi thấy 20 output này: đây là tập dev.
P0: agent một mình (output gốc).
P1: quét trước + agent: build_gt 'supported' -> có; còn lại lấy kết luận agent (thiếu kết luận = không).
P2: P1 + chạy lại có chọn lọc. Cờ (chỉ trên quan hệ build_gt KHÔNG xác nhận):
    - agent không trả lời quan hệ đó; hoặc
    - agent nói not_supported với lý do khớp WEAK (thừa nhận chưa kiểm hoặc chỉ dựa vào import).
    Quan hệ có cờ được gửi lại cho V0 (prompt gốc) trong một sơ đồ con; kết luận lần chạy lại thay kết luận cũ.
Dùng:
  python3 -I guard.py flag     -> ghi rerun_inputs.json (sơ đồ con cho từng lần chạy có cờ)
  python3 -I guard.py score    -> chấm P0, P1, P2 (P2 cần runs_rerun/<run>/raw.json)"""
import sys, os, json, re, glob, collections
H = os.path.dirname(os.path.abspath(__file__)); I = json.load(open(os.path.join(H, 'inputs.json')))
WEAK = re.compile(r"not verified|not confirm|did not (open|read|verify|check)|not (opened|read|checked|inspected)|"
                  r"no import|not imported|imports? do(es)? not show|without import|no evidence found|not found", re.I)
has = lambda v: v in ('supported', 'conditional')

def load(p):
    t = json.load(open(p))['result']; o = json.loads(t[t.find('{'):t.rfind('}') + 1])
    return {x['edge'].replace(' ', ''): x for x in o.get('edges', [])}, json.load(open(p)).get('total_cost_usd', 0)

def flags(key, V):
    det = I[key]['det']
    return sorted(e for e in I[key]['edges'] if det[e] != 'supported' and
                  (e not in V or (V[e].get('verdict') == 'not_supported' and WEAK.search(V[e].get('reason', '')))))

runs = sorted(glob.glob(os.path.join(H, 'runs', '*')))
if sys.argv[1] == 'flag':
    out = {}
    for r in runs:
        name = os.path.basename(r); key = name.rsplit('-r', 1)[0]; V, _ = load(os.path.join(r, 'raw.json'))
        f = flags(key, V)
        if f:
            comps = {c: I[key]['components'][c] for e in f for c in e.split('->')}
            out[name] = {'key': key, 'components': comps, 'edges': f}
        print(name, 'cờ', len(f))
    json.dump(out, open(os.path.join(H, 'rerun_inputs.json'), 'w'), indent=1)
else:
    tot = collections.defaultdict(lambda: [0, 0, 0, 0, 0.0])  # đúng, tổng, sót T, nhận sai F, chi phí
    for r in runs:
        name = os.path.basename(r); key = name.rsplit('-r', 1)[0]; lab, det = I[key]['labels'], I[key]['det']
        V, c0 = load(os.path.join(r, 'raw.json'))
        p0 = {e: has(V.get(e, {}).get('verdict', '')) for e in lab}
        p1 = {e: det[e] == 'supported' or p0[e] for e in lab}
        p2, c2 = dict(p1), c0
        rr = os.path.join(H, 'runs_rerun', name, 'raw.json')
        if os.path.exists(rr):
            W, c = load(rr); c2 += c
            for e in flags(key, V): p2[e] = has(W.get(e, {}).get('verdict', ''))
        line = [name]
        for nm, p, c in (('P0', p0, c0), ('P1', p1, c0), ('P2', p2, c2)):
            ok = sum(p[e] == (l == 'T') for e, l in lab.items()); miss = sum(not p[e] for e, l in lab.items() if l == 'T')
            fa = sum(p[e] for e, l in lab.items() if l == 'F')
            t = tot[nm]; t[0] += ok; t[1] += len(lab); t[2] += miss; t[3] += fa; t[4] += c
            line.append(f'{nm} {ok}/{len(lab)} sót {miss} sai {fa}')
        print(' | '.join(line))
    for nm, (ok, n, miss, fa, c) in tot.items():
        print(f'TỔNG {nm}: đúng {ok}/{n} ({100*ok/n:.2f}%), sót T {miss}, nhận sai F {fa}, chi phí ${c:.2f}')
