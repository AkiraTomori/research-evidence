"""So khớp tập cạnh giữa DFD JSON và file traceability của microSecEnD, từng app.
Dùng: python3 -I compare_dfd_trace.py <thư mục dataset>"""
import json, re, sys, os
root = sys.argv[1]
norm = lambda x: str(x).strip().lower().replace('-', '_')  # tên trong DFD và trace khác nhau '-' / '_' / hoa-thường
def load(p):
    raw = open(p).read()
    try: return json.loads(raw)
    except json.JSONDecodeError: return json.loads(re.sub(r',(\s*[}\]])', r'\1', raw))
S = T = M1 = M2 = 0
print('app | dfd_edges | trace_edges | trace_khong_co_trong_dfd | dfd_khong_co_trace | vi_du')
for app in sorted(json.load(open(os.path.join(root, 'dataset.json')))):
    d = load(os.path.join(root, app, app + '.json')); t = load(os.path.join(root, app, app + '_traceability.json'))
    e = set()
    for f in d['information_flows']:
        s, r = f['sender'], f['receiver']
        e.add((norm(s), norm(r)))
    tk = {tuple(norm(x) for x in k.split(' -> ', 1)) for k in t['edges']}
    a, b = tk - e, e - tk
    S += len(e); T += len(tk); M1 += len(a); M2 += len(b)
    print(app, '|', len(e), '|', len(tk), '|', len(a), '|', len(b), '|', sorted(a)[:2], sorted(b)[:2])
print('TONG dfd_edges=%d trace_edges=%d trace_khong_trong_dfd=%d dfd_khong_trace=%d' % (S, T, M1, M2))
