"""Cơ chế chặn F5 (G2): đưa từng sơ đồ agent đã sinh (chế độ arch, 20 lần) cho V0 kiểm. Ghi f5_diagrams.json (key = tên lần chạy)."""
import json, glob, os, re
R = '/Users/thaiminhhuy/docs/Research/kham-pha'; I = json.load(open(f'{R}/sinh-so-do-class/inputs.json')); out = {}
for p in sorted(glob.glob(f'{R}/sinh-so-do-class/runs/arch-*') + glob.glob(f'{R}/di-sau-f3-f5/runs/f5/*')):
    name = os.path.basename(p) if 'arch-' in p else 'arch-' + os.path.basename(p)
    key = re.sub(r'-r\d+$', '', name).replace('arch-', ''); cls = I[key]['classes']
    t = json.load(open(p + '/raw.json'))['result']; o = json.loads(t[t.find('{'):t.rfind('}') + 1])
    E = sorted({x['edge'].replace(' ', '') for x in o['edges'] if all(c in cls for c in x['edge'].replace(' ', '').split('->')) and len(set(x['edge'].replace(' ', '').split('->'))) == 2})
    out[name] = {'key': key, 'components': {c: {'file': cls[c]} for e in E for c in e.split('->')}, 'edges': E}
json.dump(out, open('f5_diagrams.json', 'w'), indent=1); print(len(out), 'sơ đồ', sum(len(v['edges']) for v in out.values()), 'quan hệ')
