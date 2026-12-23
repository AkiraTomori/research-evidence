"""Ước lượng số token khi làm phẳng mỗi app (kiểu Repomix của CIAO, nhưng có thêm Java + config).
Bỏ file test, build, binary. Encoding o200k_base (giống cấu hình CIAO). Dùng:
python count_tokens_apps.py <run_v2023/analysed_repositories> <apps-sha.txt>"""
import sys, os, re, tiktoken
root, shafile = sys.argv[1:3]
enc = tiktoken.get_encoding('o200k_base')
EXT = ('.java', '.kt', '.yml', '.yaml', '.xml', '.properties', '.gradle', '.py', '.js', '.ts', '.html', '.conf', '.json', '.sh')
NAMES = ('Dockerfile', 'docker-compose.yml')
SKIP = re.compile(r'(/|^)(test|tests|target|build|dist|node_modules|\.git|\.idea|\.mvn)(/|$)', re.I)
tot = []
for ln in open(shafile):
    slug = ln.split()[0]; repo = slug.split('/')[1]; base = os.path.join(root, repo)
    n_tok = n_files = 0
    for dp, dn, fn in os.walk(base):
        rel = os.path.relpath(dp, base)
        if SKIP.search(rel): continue
        for f in fn:
            if not (f.endswith(EXT) or f in NAMES) or f.endswith(('.min.js', 'package-lock.json')): continue
            try: txt = open(os.path.join(dp, f), encoding='utf-8', errors='ignore').read()
            except Exception: continue
            if len(txt) > 300_000: continue
            n_tok += len(enc.encode(txt, disallowed_special=())) + 20; n_files += 1
    tot.append((slug, n_files, n_tok)); print(f'{slug}\t{n_files} file\t{n_tok:,} token')
s = sorted(t for _, _, t in tot)
print(f'TONG {sum(s):,} | trung vi {s[len(s)//2]:,} | min {s[0]:,} | max {s[-1]:,}')
