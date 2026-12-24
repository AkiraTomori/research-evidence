"""Phân tích sau khi thấy kết quả (chỉ để đọc, không đổi luật): mũi tên U của DeepWiki thuộc loại nào, theo đồ thị Spoon.
Thứ tự xét: qua interface/DI -> dùng tên interface cho thành phần -> hai bước -> không đường nào.
Dùng: python3 -I phan_tich_U.py"""
import json, os, collections
H = os.path.dirname(os.path.abspath(__file__)); I = json.load(open(os.path.join(H, 'inputs.json'))); cat = json.load(open(os.path.join(H, 'categories.json')))
res = {}; cnt = collections.Counter()
for key in ['apollo', 'sba', 'mall']:
    cls = json.load(open(I[key]['spoon']))['classes']
    deps = collections.defaultdict(set); sup = collections.defaultdict(set); kind = {}
    for c in cls:
        deps[c['name']] |= set(c['depends_on_internal']); sup[c['name']] |= set(c.get('implements') or []) | ({c['extends']} if c.get('extends') else set())
        kind[c['name']] = c['is_interface'] or c['is_abstract']
    def ancestors(x, d=3):
        out, fr = set(), {x}
        for _ in range(d): fr = {s for f in fr for s in sup[f]} - out; out |= fr
        return out
    subs = collections.defaultdict(set)
    for c in list(sup):
        for a in ancestors(c): subs[a].add(c)
    for k, c in cat.items():
        if not k.startswith(key + '|') or not c['U']: continue
        a, b = k.split('|')[1].split('->')
        if deps[a] & (ancestors(b) | {b}): t = 'qua interface/lớp cha của B (DI, đa hình)'
        elif kind.get(a) and any(b in deps[x] or deps[x] & ancestors(b) for x in subs[a]): t = 'A là interface/abstract, bản cài đặt của A dùng B'
        elif any(b in deps[x] for x in deps[a]): t = 'hai bước (A -> X -> B)'
        elif deps[b] & (ancestors(a) | {a}) or any(a in deps[x] for x in deps[b]): t = 'ngược chiều, qua interface hoặc hai bước'
        else: t = 'không đường nào trong Spoon'
        res[k] = t; cnt[t] += 1
for t, n in cnt.most_common(): print(f'{n:3d}  {t}')
print('\nKhông đường nào:'); [print('  ', k) for k, t in sorted(res.items()) if t == 'không đường nào trong Spoon']
json.dump(res, open(os.path.join(H, 'phan_tich_U.json'), 'w'), indent=1, ensure_ascii=False)
