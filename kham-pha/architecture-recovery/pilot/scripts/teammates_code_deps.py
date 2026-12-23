"""Phụ thuộc component TEAMMATES trích tất định từ câu import Java (file thuộc component theo gold standard SAM->code).
GAE Datastore = import com.google.cloud.datastore / com.googlecode.objectify. Dùng: python3 -I teammates_code_deps.py <repo> <gs.csv>"""
import sys, os, re, csv, collections, json
repo, gs = sys.argv[1:3]
pref = [(r[2].rstrip('/'), r[1].split(': ', 1)[1]) for r in list(csv.reader(open(gs)))[1:] if r[1].startswith('Component: ')]
pkg = {'ui': 'UI', 'logic': 'Logic', 'storage': 'Storage', 'common': 'Common', 'test': 'Test Driver', 'e2e': 'E2E', 'client': 'Client'}
own = lambda f: max(((p, c) for p, c in pref if f.startswith(p)), key=lambda x: len(x[0]), default=(None, None))[1]
dep = collections.Counter(); ex = {}
for dp, _, fs in os.walk(repo):
    for fn in fs:
        if not fn.endswith('.java'): continue
        rel = os.path.relpath(os.path.join(dp, fn), repo); a = own(rel)
        if not a: continue
        for i, l in enumerate(open(os.path.join(dp, fn), errors='ignore'), 1):
            m = re.match(r'\s*import\s+(static\s+)?([\w.]+)', l)
            if not m: continue
            q = m.group(2); b = None
            if q.startswith('teammates.'): b = pkg.get(q.split('.')[1])
            elif q.startswith(('com.google.cloud.datastore', 'com.googlecode.objectify')): b = 'GAE Datastore'
            if b and b != a:
                dep[(a, b)] += 1; ex.setdefault((a, b), f'{rel}:{i}')
print(json.dumps({'edges': sorted([list(k) + [v, ex[k]] for k, v in dep.items()])}, indent=1))
