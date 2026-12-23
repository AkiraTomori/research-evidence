"""Đầu vào cho 4 thí nghiệm "chỗ hở" của V0.
TN2 (bản build mặc định): sơ đồ apollo giữ nguyên (../diagrams.json), nhãn ở 2 commit:
  sau PR #5580 (3e4d152): như ../labels.json (AdminService->ConfigService = C);
  trước PR #5580 (4c527a46): scripts/build.sh build config/admin với -Dapollo_profile=github (Eureka bật mặc định),
  nên AdminService->ConfigService = T; các quan hệ khác giữ nguyên (code không đổi trong PR).
TN3 (sơ đồ lớn): gộp MỌI quan hệ trong package của mọi sơ đồ maven (3 model × 3 input × 10 lần × 2 package) thành 1 sơ đồ.
  Nhãn Spoon (depends_on_internal), baseline build_gt lấy từ edges_scored, như ../class/make_inputs.py.
Dùng: python3 -I make_inputs.py <spoon_sa_output_dir> <c4src_dir>"""
import sys, os, csv, gzip, json
SA, SRC = sys.argv[1:3]
H = os.path.dirname(os.path.abspath(__file__)); UP = os.path.join(H, '..')
L = json.load(open(os.path.join(UP, 'labels.json')))
pre = dict(L['apollo']); pre['AdminService->ConfigService'] = 'T'
json.dump({'apollo_post_3e4d152': L['apollo'], 'apollo_pre_4c527a46': pre,
           '_doc': 'TN2: nhãn apollo trước/sau PR #5580 (đổi mặc định sang database-discovery). Chỉ AdminService->ConfigService khác nhau.'},
          open(os.path.join(H, 'labels_tn2.json'), 'w'), indent=1, ensure_ascii=False)
proj = 'apache-maven-3.9.15'
CFG = json.load(open(os.path.join(UP, '..', 'ngoai-dokovic-c3', 'config.json')))
rows = [r for r in csv.DictReader(gzip.open(os.path.join(UP, '..', 'ngoai-dokovic-c3', 'edges_scored.csv.gz'), 'rt')) if r['project'] == proj]
spoon = {c['name']: set(c['depends_on_internal']) for c in json.load(open(os.path.join(SA, proj + '.json')))['classes']}
repo = os.path.join(SRC, proj); where = {}
pkgs = {CFG[f'{proj}__{t}']['target'] for t in '01'}
for dp, _, fs in os.walk(repo):
    if '/src/main/java/' in dp + '/' and any(dp.replace(os.sep, '.').endswith(p) for p in pkgs):
        for f in fs:
            if f.endswith('.java'): where.setdefault(f[:-5], os.path.join(os.path.relpath(dp, repo), f))
E = {}
for r in rows:
    a, b = r['class_from'], r['class_to']
    if a and b and a != b and r['status'] != 'ngoai_package_hoac_khong_anh_xa' and a in where and b in where:
        E.setdefault(f'{a}->{b}', r['status'])
edges = sorted(E); comps = sorted({x for e in edges for x in e.split('->')})
key = 'maven_union'
json.dump({key: {'project': proj, 'packages': sorted(pkgs), 'components': {c: {'file': where[c]} for c in comps}, 'edges': edges}},
          open(os.path.join(H, 'diagrams_tn3.json'), 'w'), indent=1, ensure_ascii=False)
lab = {e: ('T' if e.split('->')[1] in spoon.get(e.split('->')[0], set()) else 'F') for e in edges}
json.dump({key: lab}, open(os.path.join(H, 'labels_tn3.json'), 'w'), indent=1)
json.dump({key: {e: ('supported' if E[e] == 'verified' else 'not_supported') for e in edges}}, open(os.path.join(H, 'det_tn3.json'), 'w'), indent=1)
print(key, len(edges), 'quan hệ,', len(comps), 'class, T', sum(v == 'T' for v in lab.values()), 'F', sum(v == 'F' for v in lab.values()))
