"""Dựng đầu vào cho thí nghiệm V0 cấp class trên sơ đồ C3 của Dokovic & Rakocevic (A28).
- Sơ đồ: 4 file code_only chọn trước (bảng PICK), quan hệ lấy từ ../../ngoai-dokovic-c3/edges_scored.csv.gz
  (đã ghép nhãn node với class): chỉ quan hệ cả hai đầu là class trong package, bỏ self-loop, bỏ trùng.
- Nhãn (labels_class.json): Spoon của nhóm Dokovic (sa-output/<project>.json, trường depends_on_internal):
  T nếu class đích nằm trong depends_on_internal của class nguồn, ngược lại F. Không dùng build_gt.py để gán nhãn.
- Baseline deterministic (det_class.json): trạng thái build_gt.py trong edges_scored (verified -> supported, còn lại -> not_supported).
Dùng: python3 -I make_inputs.py <spoon_sa_output_dir> <c4src_dir>"""
import sys, os, csv, gzip, json
SA, SRC = sys.argv[1:3]
HERE = os.path.dirname(os.path.abspath(__file__))
PICK = [  # (project, target, model, file): chọn trước khi chạy, ưu tiên sơ đồ lớn có lẫn đúng/sai, bỏ gpt-4.1-nano
    ('apache-maven-3.9.15', '1', 'gemini-2.5-flash', 'code_only_c3_run1.puml'),
    ('apache-maven-3.9.15', '1', 'gpt-4.1-mini', 'code_only_c3_run4.puml'),
    ('apache-maven-3.9.15', '0', 'gpt-4.1-mini', 'code_only_c3_run3.puml'),
    ('spring-boot-admin-master', '1', 'gemini-2.5-flash', 'code_only_c3_run1.puml'),
]
CFG = json.load(open(os.path.join(HERE, '..', '..', 'ngoai-dokovic-c3', 'config.json')))
rows = list(csv.DictReader(gzip.open(os.path.join(HERE, '..', '..', 'ngoai-dokovic-c3', 'edges_scored.csv.gz'), 'rt')))
diagrams, labels, det = {}, {}, {}
for proj, tgt, model, fn in PICK:
    key = f'{proj}__{tgt}__{model}__{fn[:-5]}'
    pkg = CFG[f'{proj}__{tgt}']['target']
    spoon = {c['name']: set(c['depends_on_internal']) for c in json.load(open(os.path.join(SA, proj + '.json')))['classes'] if c['package'] == pkg}
    repo = os.path.join(SRC, proj)
    where = {}  # tên class -> file (package có thể nằm ở nhiều module)
    for dp, _, fs in os.walk(repo):
        if dp.replace(os.sep, '.').endswith(pkg) and '/src/main/java/' in dp + '/':
            for f in fs:
                if f.endswith('.java'): where.setdefault(f[:-5], os.path.join(os.path.relpath(dp, repo), f))
    E = {}
    for r in rows:
        if (r['project'], r['target'], r['model'], r['condition'], r['file']) != (proj, tgt, model, 'code_only', fn): continue
        a, b = r['class_from'], r['class_to']
        if not a or not b or a == b or a not in spoon or b not in spoon: continue
        E.setdefault(f'{a}->{b}', r['status'])
    edges = sorted(E)
    comps = sorted({x for e in edges for x in e.split('->')})
    diagrams[key] = {'project': proj, 'package': pkg, 'repo_dir': proj,
                     'components': {c: {'file': where.get(c, f'(không tìm thấy file {c}.java)')} for c in comps}, 'edges': edges}
    labels[key] = {e: ('T' if e.split('->')[1] in spoon[e.split('->')[0]] else 'F') for e in edges}
    det[key] = {e: ('supported' if E[e] == 'verified' else 'not_supported') for e in edges}
    print(key, len(edges), 'T', sum(v == 'T' for v in labels[key].values()), 'F', sum(v == 'F' for v in labels[key].values()))
for n, o in (('diagrams_class.json', diagrams), ('labels_class.json', labels), ('det_class.json', det)):
    json.dump(o, open(os.path.join(HERE, n), 'w'), indent=1, ensure_ascii=False)
