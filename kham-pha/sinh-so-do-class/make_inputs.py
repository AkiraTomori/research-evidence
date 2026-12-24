"""Dựng đầu vào cho phép thử ngách 1: agent SINH sơ đồ class, chấm bằng nhãn Spoon.
Luật chọn package (chốt trước khi chạy agent):
  - maven: 2 package C3 của luận văn Dokovic (đã dùng ở pilot/ngoai-dokovic-c3).
  - apollo, jabref: package có nhiều quan hệ nội bộ nhất theo Spoon trong các package 15-45 class.
  - mall: bỏ, mọi package 15-45 class chỉ có 0-1 quan hệ nội bộ.
Nhãn (labels.json): A->B nếu B nằm trong depends_on_internal của A theo Spoon, A != B, cả hai trong package.
Class không có file .java riêng trong src/main/java bị bỏ (ghi ra màn hình).
Dùng: python3 -I make_inputs.py <maven_sa_dir> <maven_src> <p2_sa_dir> <p2_repos>"""
import sys, os, json
MSA, MSRC, PSA, PREP = sys.argv[1:5]
HERE = os.path.dirname(os.path.abspath(__file__))
PICK = [  # key, spoon json, repo dir, package
    ('maven0', os.path.join(MSA, 'apache-maven-3.9.15.json'), MSRC, 'org.apache.maven.model.building'),
    ('maven1', os.path.join(MSA, 'apache-maven-3.9.15.json'), MSRC, 'org.apache.maven.project'),
    ('apollo', os.path.join(PSA, 'apollo.json'), os.path.join(PREP, 'apollo'), 'com.ctrip.framework.apollo.biz.service'),
    ('jabref', os.path.join(PSA, 'jabref.json'), os.path.join(PREP, 'jabref'), 'org.jabref.gui.fieldeditors'),
]
inputs, labels = {}, {}
for key, sa, repo, pkg in PICK:
    cls = {c['name']: c for c in json.load(open(sa))['classes'] if c['package'] == pkg}
    where = {}
    for dp, _, fs in os.walk(repo):
        if '/src/main/java/' in dp + '/' and dp.replace(os.sep, '.').endswith(pkg):
            for f in fs:
                if f.endswith('.java') and f[:-5] in cls: where.setdefault(f[:-5], os.path.relpath(os.path.join(dp, f), repo))
    dropped = sorted(set(cls) - set(where))
    names = sorted(where)
    edges = sorted(f'{a}->{b}' for a in names for b in set(cls[a]['depends_on_internal']) if b in where and b != a)
    inputs[key] = {'repo_dir': repo, 'package': pkg, 'classes': {n: where[n] for n in names}}
    labels[key] = edges
    print(key, pkg, len(names), 'classes', len(edges), 'Spoon edges', 'dropped:', dropped)
json.dump(inputs, open(os.path.join(HERE, 'inputs.json'), 'w'), indent=1)
json.dump(labels, open(os.path.join(HERE, 'labels.json'), 'w'), indent=1)
