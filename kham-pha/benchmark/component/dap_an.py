"""Đáp án mức module, không dùng LLM: A -> B (module) có nếu có class trong A phụ thuộc class trong B theo Spoon.
Class -> module: file .java -> thư mục pom.xml gần nhất. Tên class trùng: ưu tiên cùng package, rồi tên duy nhất; còn trùng thì bỏ.
Báo thêm: A khai báo dependency tới B trong pom.xml. Dùng: python3 -I dap_an.py"""
import os, re, json, collections
H = os.path.dirname(os.path.abspath(__file__)); A = os.path.join(H, '..', '..', '..', 'artifacts')
SP = {'apollo': ('deepwiki_repos/apollo', 'deepwiki_spoon/sa-output/apollo.json'), 'sba': ('deepwiki_repos/spring-boot-admin', 'deepwiki_spoon/sa-output/spring-boot-admin.json'),
      'mall': ('deepwiki_repos/mall', 'deepwiki_spoon/sa-output/mall.json'), 'eladmin': ('bench_candidates/elunez_eladmin', 'bench_candidates/sa-output/eladmin.json'),
      'powerjob': ('bench_candidates/PowerJob_PowerJob', 'bench_candidates/sa-output/powerjob.json')}
D = json.load(open(os.path.join(H, 'dem.json'))); res = {}
for key, (rd, sp) in SP.items():
    repo = os.path.join(A, rd); q2mod = {}; poms = {}
    for dp, _, fs in os.walk(repo):
        if '/node_modules' in dp or '/.git' in dp: continue
        if 'pom.xml' in fs: poms[dp] = open(os.path.join(dp, 'pom.xml'), errors='ignore').read()
    def mod_of(p):
        d = os.path.dirname(p)
        while d.startswith(repo) and d not in poms: d = os.path.dirname(d)
        return os.path.basename(d)
    for dp, _, fs in os.walk(repo):
        if '/src/test/' in dp + '/' or '/.git' in dp: continue
        for f in fs:
            if f.endswith('.java'):
                p = os.path.join(dp, f); m = re.search(r'^\s*package\s+([\w.]+)', open(p, errors='ignore').read(), re.M)
                if m: q2mod[m.group(1) + '.' + f[:-5]] = mod_of(p)
    cls = json.load(open(os.path.join(A, sp)))['classes']; byname = collections.defaultdict(list)
    for c in cls: byname[c['name']].append(c)
    E = collections.Counter()
    for c in cls:
        ma = q2mod.get(c['qualified_name'])
        if not ma: continue
        for n in c['depends_on_internal']:
            cand = byname.get(n, []); same = [x for x in cand if x['package'] == c['package']]
            t = same[0] if same else cand[0] if len(cand) == 1 else None
            mb = t and q2mod.get(t['qualified_name'])
            if mb and mb != ma: E[(ma, mb)] += 1
    pomdep = {(os.path.basename(d), m) for d, t in poms.items() for m in re.findall(r'<artifactId>([\w.-]+)</artifactId>', t.split('<dependencies>', 1)[-1])}
    rows = []
    for e in D[key]['edges']:
        a, b = e.split('->')
        g = 'S' if E[(a, b)] else 'R' if E[(b, a)] else 'N'
        rows.append({'canh': e, 'nhom': g, 'so_quan_he_class': E[(a, b)], 'pom': (a, b) in pomdep, 'pom_nguoc': (b, a) in pomdep})
    res[key] = rows; c = collections.Counter(r['nhom'] for r in rows)
    print(key, len(rows), dict(c), '| N mà pom có:', sum(r['nhom'] == 'N' and r['pom'] for r in rows), '| N mà pom ngược:', sum(r['nhom'] == 'N' and r['pom_nguoc'] for r in rows))
json.dump(res, open(os.path.join(H, 'dap_an.json'), 'w'), indent=1)
tot = collections.Counter(r['nhom'] for v in res.values() for r in v); print('tổng', sum(tot.values()), dict(tot))
