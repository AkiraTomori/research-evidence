"""Tập test: dựng dữ liệu MỚI, cùng cách làm với tập dev, để kiểm các cơ chế chặn đã đóng băng.
F1/F2 (f12/): 4 sơ đồ lớn cài lỗi, cách dựng giống so-do-lon/make_p2.py (150 thật, 60 không liên quan, 40 đảo chiều;
  chỉ class tên đơn duy nhất; seed 20261225). Vùng code chưa dùng ở tập dev F1/F2:
  - apollo_t: com.ctrip.framework.apollo trừ portal (đã dùng) và biz.service (dev F5)
  - jabref_t: org.jabref.gui trừ gui.fieldeditors (dev F5)
  - maven_t: org.apache.maven trừ model.building, project (dev maven_union và dev F5), lifecycle.internal (test F5)
  - sba_t: spring-boot-admin de.codecentric.boot.admin.server trừ server.notify (test F5). Repo chưa dùng lần nào.
F5 (f5/): 4 package 15-45 class, chọn theo số quan hệ nội bộ Spoon, chưa dùng ở dev F5:
  jabref logic.integrity, maven lifecycle.internal, apollo portal.service, sba server.notify.
  (apollo portal.service có class từng xuất hiện trong sơ đồ dev F1/F2, nhưng chưa từng được sinh hay dùng để thiết kế G2.)
Nhãn: Spoon (extractor nhóm Dokovic). sba do nhóm tự chạy Spoon; so với output công bố của Dokovic: 176/190 class giống hệt.
Dùng: python3 -I make_inputs.py <spoon_sa_dir> <repos_dir>"""
import sys, os, json, random, collections, csv
SA, RP = sys.argv[1:3]; H = os.path.dirname(os.path.abspath(__file__))
SPOON = {'apollo': 'apollo.json', 'jabref': 'jabref.json', 'maven': 'apache-maven-3.9.15.json', 'sba': 'sba.json'}
inpk = lambda p, pre: p == pre or p.startswith(pre + '.')
REG = {'apollo_t': ('apollo', 'com.ctrip.framework.apollo', ['com.ctrip.framework.apollo.portal', 'com.ctrip.framework.apollo.biz.service']),
       'jabref_t': ('jabref', 'org.jabref.gui', ['org.jabref.gui.fieldeditors']),
       'maven_t': ('maven', 'org.apache.maven', ['org.apache.maven.model.building', 'org.apache.maven.project', 'org.apache.maven.lifecycle.internal']),
       'sba_t': ('sba', 'de.codecentric.boot.admin.server', ['de.codecentric.boot.admin.server.notify'])}
F5 = {'jabref5': ('jabref', 'org.jabref.logic.integrity'), 'maven5': ('maven', 'org.apache.maven.lifecycle.internal'),
      'apollo5': ('apollo', 'com.ctrip.framework.apollo.portal.service'), 'sba5': ('sba', 'de.codecentric.boot.admin.server.notify')}

def files(repo, S):
    where = {}
    for dp, _, fs in os.walk(os.path.join(RP, repo)):
        if '/src/test/' in dp + '/' or '/target/' in dp or '/node_modules/' in dp: continue
        for f in fs:
            n = f[:-5]
            if f.endswith('.java') and n in S and dp.replace(os.sep, '.').endswith(S[n]['package']):
                where.setdefault(n, os.path.relpath(os.path.join(dp, f), os.path.join(RP, repo)))
    return where

# ---- F1/F2
f12, cfg = {}, {}
for key, (repo, pref, excl) in REG.items():
    cls = json.load(open(os.path.join(SA, SPOON[repo])))['classes']; cnt = collections.Counter(c['name'] for c in cls)
    S = {c['name']: c for c in cls if inpk(c['package'], pref) and not any(inpk(c['package'], x) for x in excl) and cnt[c['name']] == 1}
    dep = {n: {t for t in c['depends_on_internal'] if t in S and t != n} for n, c in S.items()}
    where = files(repo, S)
    true = sorted((a, b) for a in dep for b in dep[a] if a in where and b in where)
    rnd = random.Random(20261225); rnd.shuffle(true); T = sorted(true[:150])
    nodes = sorted({x for e in T for x in e})
    rev = [(b, a) for a, b in true if a not in dep.get(b, set())]; rnd.shuffle(rev); R = sorted(rev[:40])
    F = set()
    while len(F) < 60:
        a, b = rnd.choice(nodes), rnd.choice(nodes)
        if a != b and b not in dep[a] and a not in dep[b]: F.add((a, b))
    edges = sorted({f'{a}->{b}' for a, b in T + R + sorted(F)})
    lab = {e: ('T' if e.split('->')[1] in dep[e.split('->')[0]] else 'F') for e in edges}
    comps = sorted({x for e in edges for x in e.split('->')})
    pkg = {c: S[c]['package'] for c in comps}
    f12[key] = {'repo': os.path.join(RP, repo), 'region': pref, 'exclude': excl, 'components': {c: {'file': where[c]} for c in comps},
                'edges': edges, 'labels': lab, 'pkg': pkg}
    gs = os.path.join(H, 'f12', f'gs_{key}.csv')
    with open(gs, 'w', newline='') as fh: csv.writer(fh).writerows([['id', 'name', 'path']] + [['x', 'Component: ' + c, where[c]] for c in comps])
    json.dump({'components': comps, 'edges_system': [], 'edges_interface': []}, open(os.path.join(H, 'f12', f'pcm_{key}.json'), 'w'))
    cfg[key] = {'repo': os.path.join(RP, repo), 'goldstandard': os.path.basename(gs), 'pcm': f'pcm_{key}.json'}
    Tn = [e for e in edges if lab[e] == 'T']
    print(key, len(true), 'quan hệ thật trong vùng |', len(edges), 'quan hệ,', len(comps), 'class | T', len(Tn), 'F', len(edges) - len(Tn),
          '| T cùng package', sum(pkg[e.split('->')[0]] == pkg[e.split('->')[1]] for e in Tn))
json.dump(f12, open(os.path.join(H, 'f12', 'inputs_nodet.json'), 'w'), indent=1)
json.dump({k: {'components': v['components'], 'edges': v['edges']} for k, v in f12.items()}, open(os.path.join(H, 'f12', 'diagrams.json'), 'w'), indent=1)
json.dump(cfg, open(os.path.join(H, 'f12', 'buildgt_config.json'), 'w'), indent=1)

# ---- F5
inputs, labels = {}, {}
for key, (repo, pkg) in F5.items():
    cls = {c['name']: c for c in json.load(open(os.path.join(SA, SPOON[repo])))['classes'] if c['package'] == pkg}
    where = files(repo, cls); names = sorted(where)
    labels[key] = sorted(f'{a}->{b}' for a in names for b in set(cls[a]['depends_on_internal']) if b in where and b != a)
    inputs[key] = {'repo_dir': os.path.join(RP, repo), 'package': pkg, 'classes': {n: where[n] for n in names}}
    print(key, pkg, len(names), 'class', len(labels[key]), 'quan hệ Spoon | bỏ', sorted(set(cls) - set(where)))
json.dump(inputs, open(os.path.join(H, 'f5', 'inputs.json'), 'w'), indent=1)
json.dump(labels, open(os.path.join(H, 'f5', 'labels.json'), 'w'), indent=1)
