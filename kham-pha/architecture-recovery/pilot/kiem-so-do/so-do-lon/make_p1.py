"""Phần 1: sơ đồ con của sơ đồ gộp maven (../bon-cho-ho/diagrams_tn3.json, 263 quan hệ).
Hoán vị ngẫu nhiên với seed 20261224, lấy tiền tố 50/100/150/200 (sơ đồ nhỏ nằm trong sơ đồ lớn). Nhãn Spoon và build_gt lấy từ TN3.
Dùng: python3 -I make_p1.py"""
import json, os, random
H = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(H, '..', 'bon-cho-ho')
D = json.load(open(os.path.join(B, 'diagrams_tn3.json')))['maven_union']
L = json.load(open(os.path.join(B, 'labels_tn3.json')))['maven_union']; T = json.load(open(os.path.join(B, 'det_tn3.json')))['maven_union']
E = sorted(D['edges']); random.Random(20261224).shuffle(E)
dg, lb, dt = {}, {}, {}
for n in (50, 100, 150, 200):
    es = sorted(E[:n]); cs = sorted({x for e in es for x in e.split('->')})
    k = f'maven_sub{n}'
    dg[k] = {'project': D['project'], 'components': {c: D['components'][c] for c in cs}, 'edges': es}
    lb[k] = {e: L[e] for e in es}; dt[k] = {e: T[e] for e in es}
    print(k, n, 'class', len(cs), 'T', sum(L[e] == 'T' for e in es))
for nm, o in (('diagrams_p1.json', dg), ('labels_p1.json', lb), ('det_p1.json', dt)): json.dump(o, open(os.path.join(H, nm), 'w'), indent=1)
