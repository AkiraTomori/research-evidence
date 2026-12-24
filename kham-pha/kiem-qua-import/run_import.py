"""Kiểm chỉ qua import (kiểu Arrowproof, archproof) trên dữ liệu đã có nhãn. Deterministic, không dùng LLM.
(1) 8 sơ đồ class lớn (dev: di-sau-f1-f2; test: tap-test/f12), nhãn Spoon.
    Luật như pilot/kiem-so-do/v1_import.py nhưng ở mức file: A->B 'có' nếu file của A có dòng
    `import <FQN của B>` (kể cả import static / import lớp lồng trong B) hoặc `import <package của B>.*`.
    Class cùng package không cần import, nên luật này không thấy được (đúng như cách các tool đó làm).
    Để so sánh, báo thêm biến thể 'import + cùng package' (A, B cùng package và tên B xuất hiện trong file A, đã bỏ comment).
(2) 5 app microservice (bang-chung-ngoai-repo): chạy v1_import.py NGUYÊN TRẠNG; workspace có app/ trỏ tới thư mục app.
    'có' = verified. Nhãn: cfg (bằng chứng chỉ ở repo config), app, fake (cạnh giả). Bỏ cạnh giả có node 'user' như score_guard.
So với: build_gt (det trong inputs.json), V0 một mình (runs/, trung bình và lần tệ nhất), P2 (số đã báo ở README).
Dùng: python3 -I run_import.py <scratch_dir>"""
import sys, os, re, json, glob, subprocess, collections, statistics
SCR = sys.argv[1]; R = '/Users/thaiminhhuy/docs/Research'; KP = f'{R}/kham-pha'; H = os.path.dirname(os.path.abspath(__file__))
has = lambda v: v in ('supported', 'conditional')
nocom = lambda s: re.sub(r'/\*.*?\*/|//[^\n]*', '', s, flags=re.S)
IMP = re.compile(r'^\s*import\s+(?:static\s+)?([\w.]+?)(\.\*)?\s*;', re.M)
out = {'class': {}, 'service': {}}

def v0(runs, lab):
    acc = []
    for p in sorted(glob.glob(runs)):
        t = json.load(open(p)).get('result', '')
        try: V = {x['edge'].replace(' ', ''): x for x in json.loads(t[t.find('{'):t.rfind('}') + 1]).get('edges', [])}
        except Exception: V = {}
        acc.append(sum(has(V.get(e, {}).get('verdict', '')) == (l == 'T') for e, l in lab.items()))
    return acc

print('=== (1) 8 sơ đồ class ===')
print(f"{'sơ đồ':12} {'import':>8} {'sót T':>6} {'sót T cùng pkg':>15} {'nhận F':>6} | {'+cùng pkg':>9} | {'build_gt':>8} | V0 TB (min-max)")
for tag, path in (('dev', f'{KP}/di-sau-f1-f2'), ('test', f'{KP}/tap-test/f12')):
    I = json.load(open(f'{path}/inputs.json'))
    for k, d in I.items():
        lab, det, pkg, comps = d['labels'], d['det'], d['pkg'], d['components']
        src = {c: open(os.path.join(d['repo'], v['file']), errors='ignore').read() for c, v in comps.items()}
        imp = {c: [(m.group(1), bool(m.group(2))) for m in IMP.finditer(s)] for c, s in src.items()}
        r = collections.Counter(); per = {}
        for e, l in lab.items():
            a, b = e.split('->'); fq = f'{pkg[b]}.{b}'
            hit = any(t == fq or t.startswith(fq + '.') or (star and t == pkg[b]) for t, star in imp[a])
            same = pkg[a] == pkg[b]
            hit2 = hit or (same and re.search(r'\b' + b + r'\b', nocom(src[a])) is not None)
            per[e] = hit
            r['ok'] += hit == (l == 'T'); r['ok2'] += hit2 == (l == 'T'); r['okd'] += (det[e] == 'supported') == (l == 'T')
            if l == 'T' and not hit: r['missT'] += 1; r['missT_same'] += same
            if l == 'F' and hit: r['faF'] += 1
            r['T_same'] += l == 'T' and same
        acc = v0(f'{path}/runs/{k}-r*/raw.json', lab); n = len(lab)
        out['class'][f'{tag}:{k}'] = dict(n=n, **r, v0=acc)
        print(f"{tag+':'+k:12} {r['ok']:>4}/{n} {r['missT']:>6} {str(r['missT_same'])+'/'+str(r['T_same']):>15} {r['faF']:>6} | {r['ok2']:>9} | {r['okd']:>8} | "
              f"{statistics.mean(acc):.0f} ({min(acc)}-{max(acc)})")
for tag in ('dev', 'test'):
    X = [v for k, v in out['class'].items() if k.startswith(tag)]; N = sum(x['n'] for x in X)
    v0m = sum(statistics.mean(x['v0']) for x in X); v0w = sum(min(x['v0']) for x in X)
    print(f"TỔNG {tag}: import {100*sum(x['ok'] for x in X)/N:.1f}% | +cùng pkg {100*sum(x['ok2'] for x in X)/N:.1f}% | build_gt {100*sum(x['okd'] for x in X)/N:.1f}% | "
          f"V0 TB {100*v0m/N:.1f}%, cộng lần tệ nhất mỗi sơ đồ {100*v0w/N:.1f}% | sót T: {sum(x['missT'] for x in X)}, trong đó cùng package {sum(x['missT_same'] for x in X)}")

print('\n=== (2) 5 app microservice ===')
B = f'{KP}/bang-chung-ngoai-repo'; D = json.load(open(f'{B}/diagrams.json')); L = json.load(open(f'{B}/labels.json'))
V1 = f'{R}/luu-tru/architecture-recovery/pilot/kiem-so-do/v1_import.py'
os.makedirs(f'{H}/out', exist_ok=True); tot = collections.defaultdict(collections.Counter)
for a, d in D.items():
    ws = os.path.join(SCR, 'imp_ws_' + a[:20]); os.makedirs(ws, exist_ok=True)
    if not os.path.exists(f'{ws}/app'): os.symlink(d['app_dir'], f'{ws}/app')
    dg = f'{H}/out/{a}_diagram.json'; json.dump({a: {'components': d['components'], 'edges': d['edges']}}, open(dg, 'w'))
    subprocess.run(['python3', '-I', V1, dg, a, ws, f'{H}/out/{a}.json'], check=True, capture_output=True)
    V = {x['edge']: x['verdict'] for x in json.load(open(f'{H}/out/{a}.json'))['edges']}
    C = collections.defaultdict(collections.Counter)
    for e, t in L[a].items():
        if t == 'fake' and 'user' in e.split('->'): continue
        C[t][V.get(e, 'missing')] += 1; tot[t][V.get(e, 'missing')] += 1
    print(a[:40], {t: dict(c) for t, c in C.items()})
print('TỔNG', {t: dict(c) for t, c in tot.items()})
json.dump(out, open(f'{H}/out/class_summary.json', 'w'), indent=1)
