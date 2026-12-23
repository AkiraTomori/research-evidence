"""Phần 2: sơ đồ lớn "cài lỗi" trên 3 repo mới, nhãn Spoon do nhóm tự chạy.
Spoon: extractor của nhóm Dokovic (dataset-thesis/spoon-extractor/App.java), Spoon 10.2.0 jar-with-dependencies từ Maven Central
(sha1 9d81a4bc6999591717adcb65ba0b439eadfb34ce khớp file .sha1 của Maven Central). Chạy lại trên maven-3.9.15 cho 733/736 class giống hệt
output công bố của họ (2272 so với 2269 quan hệ). JabRef: bỏ module-info.java và 1 package-info.java (không chứa class) vì Spoon mặc định báo lỗi.
Mỗi sơ đồ (seed 20261224): 150 quan hệ có thật (A->B với B trong depends_on_internal của A), 60 cặp không có quan hệ chiều nào,
40 quan hệ đảo chiều (A->B có thật, B->A không có; đưa B->A vào sơ đồ). Chỉ dùng class có tên đơn duy nhất trong repo.
Ghi thêm cấu hình build_gt (mỗi file class là một component) để chạy baseline deterministic.
Dùng: python3 -I make_p2.py <spoon_out_dir> <repos_dir>"""
import sys, os, json, random, collections, csv
SO, RP = sys.argv[1:3]; H = os.path.dirname(os.path.abspath(__file__))
REG = {'apollo': ('apollo', 'com.ctrip.framework.apollo.portal'), 'mall': ('mall', 'com.macro.mall'), 'jabref': ('jabref', 'org.jabref.logic.importer')}
dg, lb, cfg = {}, {}, {}
for key, (repo, pref) in REG.items():
    cls = json.load(open(os.path.join(SO, 'sa-output', repo + '.json')))['classes']
    cnt = collections.Counter(c['name'] for c in cls)
    S = {c['name']: c for c in cls if c['package'].startswith(pref) and cnt[c['name']] == 1}
    dep = {n: {t for t in c['depends_on_internal'] if t in S and t != n} for n, c in S.items()}
    where = {}
    for dp, _, fs in os.walk(os.path.join(RP, repo)):
        if '/src/test/' in dp + '/' or '/target/' in dp: continue
        for f in fs:
            n = f[:-5]
            if f.endswith('.java') and n in S and dp.replace(os.sep, '.').endswith(S[n]['package']): where[n] = os.path.relpath(os.path.join(dp, f), os.path.join(RP, repo))
    true = sorted((a, b) for a in dep for b in dep[a] if a in where and b in where)
    rnd = random.Random(20261224); rnd.shuffle(true); T = sorted(true[:150])
    nodes = sorted({x for e in T for x in e})
    rev = [(b, a) for a, b in true if a not in dep.get(b, set())]; rnd.shuffle(rev); R = sorted(rev[:40])
    F = set()
    while len(F) < 60:
        a, b = rnd.choice(nodes), rnd.choice(nodes)
        if a != b and b not in dep[a] and a not in dep[b]: F.add((a, b))
    edges = sorted({f'{a}->{b}' for a, b in T + R + sorted(F)})
    lab = {e: ('T' if e.split('->')[1] in dep[e.split('->')[0]] else 'F') for e in edges}
    kind = {f'{a}->{b}': 'that' for a, b in T} | {f'{a}->{b}': 'dao_chieu' for a, b in R} | {f'{a}->{b}': 'khong_lien_quan' for a, b in F}
    comps = sorted({x for e in edges for x in e.split('->')})
    dg[key] = {'project': repo, 'region': pref, 'components': {c: {'file': where[c]} for c in comps}, 'edges': edges}
    lb[key] = {'labels': lab, 'kind': kind}
    gs = os.path.join(H, f'p2_{key}_gs.csv')
    with open(gs, 'w', newline='') as fh: csv.writer(fh).writerows([['id', 'name', 'path']] + [['x', 'Component: ' + c, where[c]] for c in comps])
    json.dump({'components': comps, 'edges_system': [], 'edges_interface': []}, open(os.path.join(H, f'p2_{key}_pcm.json'), 'w'))
    cfg[key] = {'repo': os.path.join(RP, repo), 'goldstandard': os.path.basename(gs), 'pcm': f'p2_{key}_pcm.json'}
    print(key, len(edges), 'quan hệ,', len(comps), 'class | T', sum(v == 'T' for v in lab.values()), '| F', sum(v == 'F' for v in lab.values()), collections.Counter(kind.values()))
json.dump(dg, open(os.path.join(H, 'diagrams_p2.json'), 'w'), indent=1)
json.dump(lb, open(os.path.join(H, 'labels_p2.json'), 'w'), indent=1)
json.dump(cfg, open(os.path.join(H, 'p2_buildgt_config.json'), 'w'), indent=1)
