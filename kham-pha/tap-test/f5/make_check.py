"""G2 cho tập test: như chan-f3-f5/make_f5_check.py (cùng luật lọc), đọc runs/arch-<key>-r<n> trong thư mục này.
Ghi check_diagrams.json (key = tên lần chạy) để V0 kiểm."""
import json, glob, os, re
H = os.path.dirname(os.path.abspath(__file__)); I = json.load(open(f'{H}/inputs.json')); out = {}
for p in sorted(glob.glob(f'{H}/runs/arch-*')):
    name = os.path.basename(p); key = re.sub(r'-r\d+$', '', name).replace('arch-', ''); cls = I[key]['classes']
    t = json.load(open(p + '/raw.json'))['result']; o = json.loads(t[t.find('{'):t.rfind('}') + 1])
    E = sorted({x['edge'].replace(' ', '') for x in o['edges'] if all(c in cls for c in x['edge'].replace(' ', '').split('->')) and len(set(x['edge'].replace(' ', '').split('->'))) == 2})
    out[name] = {'key': key, 'components': {c: {'file': cls[c]} for e in E for c in e.split('->')}, 'edges': E}
json.dump(out, open(f'{H}/check_diagrams.json', 'w'), indent=1); print(len(out), 'sơ đồ', sum(len(v['edges']) for v in out.values()), 'quan hệ')
