"""V1: bộ kiểm chỉ bằng import, mô phỏng cách Arrowproof làm (github.com/ahmtsahin/arrowproof:
"The check reads imports only"). Arrowproof không chạy được trên Java nên viết lại ở đây.
- Thành phần có thư mục: A->B verified nếu một file .java (main, không test) trong thư mục A import
  một type khai báo trong thư mục B (hoặc import gói.* của B).
- Thành phần là kho (DB, cache, broker...): như Arrowproof gắn box với tên gói, A->B verified nếu file
  trong thư mục A import một gói thư viện của kho đó (bảng PKG bên dưới, cố định trước khi chạy).
- Thành phần không có thư mục và không có gói: không kiểm được (no_code).
Kết quả: verified / not_in_code / no_code, kèm file:dòng. Không dùng LLM, deterministic.
Dùng: python3 -I v1_import.py <diagrams.json> <repo_name> <repo_dir> <out.json>"""
import sys, os, re, json
dg, name, repo, outp = sys.argv[1:5]
D = json.load(open(dg))[name]
PKG = {  # gói thư viện ứng với loại kho; cố định trước khi chạy
    'mysql': ['com.mysql', 'org.mariadb'],
    'redis': ['org.springframework.data.redis', 'redis.clients', 'io.lettuce', 'org.redisson'],
    'mongodb': ['org.springframework.data.mongodb', 'com.mongodb'],
    'elasticsearch': ['org.springframework.data.elasticsearch', 'org.elasticsearch', 'co.elastic'],
    'rabbitmq': ['org.springframework.amqp', 'com.rabbitmq'],
    'object storage (OSS/MinIO)': ['io.minio', 'com.aliyun.oss'],
    'logstash (ELK)': ['net.logstash'],
}
is_test = lambda r: '/src/test/' in r or '/test/' in r
def java_files(d):
    out = {}
    for dp, _, fs in os.walk(os.path.join(repo, d)):
        for f in fs:
            if f.endswith('.java'):
                r = os.path.relpath(os.path.join(dp, f), repo)
                if not is_test(r): out[r] = open(os.path.join(dp, f), errors='ignore').read().splitlines()
    return out
comps = D['components']; files = {c: java_files(v['dir']) for c, v in comps.items() if 'dir' in v}
declared = {}  # comp -> (set FQN, set pkg)
for c, fs in files.items():
    fq, pk = set(), set()
    for r, L in fs.items():
        p = next((m.group(1) for l in L if (m := re.match(r'\s*package\s+([\w.]+)\s*;', l))), '')
        for l in L:
            m = re.match(r'\s*(?:public\s+|protected\s+|private\s+)?(?:abstract\s+|final\s+|static\s+)*(?:class|interface|enum|record|@interface)\s+(\w+)', l)
            if m: fq.add(f'{p}.{m.group(1)}'); pk.add(p)
    declared[c] = (fq, pk)
res = []
for e in D['edges']:
    a, b = e.split('->'); ev = []
    if a not in files:
        res.append({'edge': e, 'verdict': 'no_code', 'evidence': [], 'why': f'{a} không có thư mục trong repo'}); continue
    tb = comps[b]
    if b in files:
        fq, pk = declared[b]
        for r, L in sorted(files[a].items()):
            for i, l in enumerate(L, 1):
                m = re.match(r'\s*import\s+(?:static\s+)?([\w.]+?)(\.\*)?\s*;', l)
                if not m: continue
                t = m.group(1)
                if (m.group(2) and t in pk) or t in fq or any(t.startswith(q + '.') for q in fq):
                    ev.append(f'{r}:{i}')
    elif tb.get('kind') in PKG:
        for r, L in sorted(files[a].items()):
            for i, l in enumerate(L, 1):
                m = re.match(r'\s*import\s+(?:static\s+)?([\w.]+)', l)
                if m and any(m.group(1) == p or m.group(1).startswith(p + '.') for p in PKG[tb['kind']]):
                    ev.append(f'{r}:{i}')
    else:
        res.append({'edge': e, 'verdict': 'no_code', 'evidence': [], 'why': f'{b} không có thư mục hay gói thư viện'}); continue
    res.append({'edge': e, 'verdict': 'verified' if ev else 'not_in_code', 'evidence': ev[:5], 'n_hits': len(ev)})
json.dump({'checker': 'V1_import_only', 'repo': name, 'edges': res}, open(outp, 'w'), indent=1, ensure_ascii=False)
for r in res: print(f"{r['verdict']:<12} {r['edge']:<28} {r['evidence'][:1]}")
