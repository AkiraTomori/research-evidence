"""Làm phẳng một repo thành 1 chuỗi text có đánh số dòng (cùng bộ lọc với count_tokens_apps.py).
Dùng: python3 -I flatten.py <repo_dir> > out.txt"""
import sys, os, re
base = sys.argv[1]
EXT = ('.java', '.kt', '.yml', '.yaml', '.xml', '.properties', '.gradle', '.py', '.js', '.ts', '.html', '.conf', '.json', '.sh')
NAMES = ('Dockerfile', 'docker-compose.yml')
SKIP = re.compile(r'(/|^)(test|tests|target|build|dist|node_modules|\.git|\.idea|\.mvn)(/|$)', re.I)
for dp, dn, fn in sorted(os.walk(base)):
    dn.sort(); rel = os.path.relpath(dp, base)
    if SKIP.search(rel): continue
    for f in sorted(fn):
        if not (f.endswith(EXT) or f in NAMES) or f.endswith(('.min.js', 'package-lock.json')): continue
        p = os.path.join(dp, f)
        try: lines = open(p, encoding='utf-8', errors='ignore').read().splitlines()
        except Exception: continue
        if sum(map(len, lines)) > 300_000: continue
        print(f'===== FILE: {os.path.relpath(p, base)} =====')
        for i, l in enumerate(lines, 1): print(f'{i}: {l}')
