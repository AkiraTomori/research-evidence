"""Tập test cho MVP: 4 package chưa từng dùng để SINH sơ đồ (F5 dev/test, sinh-so-do-class, MVP dev).
Luật chọn (cơ học): mỗi repo lấy package 15-40 class (không chứa 'test') có nhiều quan hệ nội bộ Spoon nhất.
Lưu ý: class của apollo/maven/sba có thể đã xuất hiện trong sơ đồ test F1/F2 (V0 kiểm quan hệ, không phải sinh).
Nhãn = depends_on_internal của Spoon giữa các class trong package (quan hệ trực tiếp), giống tap-test/make_inputs.py.
Dùng: python3 -I make_inputs.py <spoon_sa_dir> <repos_dir>"""
import json, os, sys, collections, re
SA, RP = sys.argv[1:3]; H = os.path.dirname(os.path.abspath(__file__)); K = os.path.join(H, '..', '..')
SPOON = {'apollo': 'apollo.json', 'jabref': 'jabref.json', 'maven': 'apache-maven-3.9.15.json', 'sba': 'sba.json'}
gen = set()
for p in ['sinh-so-do-class/inputs.json', 'tap-test/f5/inputs.json']:
    for v in json.load(open(os.path.join(K, p))).values(): gen.add(v['package'])
for m in re.findall(r'/java/([\w/]+)/\w+\.java', open(os.path.join(K, 'chan-f3-f5/f5_diagrams.json')).read()): gen.add(m.replace('/', '.'))
inputs, labels = {}, {}
for repo, f in SPOON.items():
    cls = json.load(open(os.path.join(SA, f)))['classes']; by = collections.defaultdict(list)
    for c in cls: by[c['package']].append(c)
    cand = []
    for pk, L in by.items():
        if pk in gen or not 15 <= len(L) <= 40 or 'test' in pk: continue
        names = {c['name'] for c in L}
        cand.append((sum(len(set(c['depends_on_internal']) & names - {c['name']}) for c in L), pk))
    e, pkg = max(cand)
    C = {c['name']: c for c in by[pkg]}
    where = {}
    for dp, _, fs in os.walk(os.path.join(RP, repo)):
        if '/src/test/' in dp + '/': continue
        for fn in fs:
            if fn.endswith('.java') and fn[:-5] in C and dp.replace(os.sep, '.').endswith(pkg):
                where[fn[:-5]] = os.path.relpath(os.path.join(dp, fn), os.path.join(RP, repo))
    key = repo + '-test'
    labels[key] = sorted(f'{a}->{b}' for a in where for b in set(C[a]['depends_on_internal']) if b in where and b != a)
    inputs[key] = {'repo_dir': os.path.join(RP, repo), 'package': pkg, 'classes': where}
    print(key, pkg, len(where), 'class', len(labels[key]), 'quan hệ Spoon | không thấy file:', sorted(set(C) - set(where)))
json.dump(inputs, open(os.path.join(H, 'inputs.json'), 'w'), indent=1)
json.dump(labels, open(os.path.join(H, 'labels.json'), 'w'), indent=1)
