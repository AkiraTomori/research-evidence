"""Chấm cơ chế chặn F3, F4, F5 (tập dev: cơ chế thiết kế sau khi thấy failure case).
F3: baseline = V0 không repo config (25 lần); (a) tải repo config = điều kiện cfg (25 lần, đã đo); (b) prompt có 'unknown' (runs/f3u, 25 lần).
    Đếm: cạnh giả bị nhận (supported/conditional), phân bố kết luận cạnh cfg và cạnh app. Bỏ cạnh giả có node 'user'.
F4: baseline = prompt gốc (5 lần mỗi repo); cơ chế = prompt gốc + gợi ý điều kiện (runs/f4h). Đúng nhãn chặt: T->supported,
    C->conditional, F->not_supported, N->no_code. Báo riêng 4 quan hệ C và phần còn lại (kiểm tra có ghi 'conditional' bừa không).
F5: 20 sơ đồ agent sinh (1205 quan hệ). 'Không tham chiếu' = tên class đích không có trong code nguồn đã bỏ comment.
    G1 giữ quan hệ nằm trong đồ thị phụ thuộc Spoon; G2 giữ quan hệ V0 nói supported/conditional (runs/f5v).
    Báo: quan hệ không tham chiếu còn sót lại, quan hệ có tham chiếu bị gỡ nhầm.
Dùng: python3 -I score_guard.py"""
import os, json, re, glob, collections
R = '/Users/thaiminhhuy/docs/Research'; KP = f'{R}/kham-pha'; H = f'{KP}/chan-f3-f5'; K = f'{R}/luu-tru/architecture-recovery/pilot/kiem-so-do'
def res(p):
    d = json.load(open(p)); t = d.get('result', ''); return json.loads(t[t.find('{'):t.rfind('}') + 1]), d.get('total_cost_usd', 0)
acc = lambda v: v in ('supported', 'conditional'); cost = collections.Counter()

print('=== F3 ===')
L3 = json.load(open(f'{KP}/bang-chung-ngoai-repo/labels.json'))
groups = {'nocfg (baseline)': [p for p in glob.glob(f'{KP}/bang-chung-ngoai-repo/runs/nocfg-*') + glob.glob(f'{KP}/di-sau-f3-f5/runs/f3/nocfg-*')],
          '(a) có repo config': [p for p in glob.glob(f'{KP}/bang-chung-ngoai-repo/runs/cfg-*') + glob.glob(f'{KP}/di-sau-f3-f5/runs/f3/cfg-*')],
          '(b) prompt có unknown': glob.glob(f'{H}/runs/f3u/*')}
for g, ps in groups.items():
    C = collections.defaultdict(collections.Counter); hits = collections.Counter()
    for p in ps:
        app = re.sub(r'-r\d+$', '', os.path.basename(p)); app = re.sub(r'^(nocfg|cfg)-', '', app)
        o, c = res(p + '/raw.json'); cost['F3'] += c if 'chan-f3-f5' in p else 0
        V = {x['edge'].replace(' ', ''): x['verdict'] for x in o['edges']}
        for e, t in L3[app].items():
            if t == 'fake' and 'user' in e.split('->'): continue
            v = V.get(e, 'missing'); C[t][v] += 1
            if t == 'fake' and acc(v): hits[f'{app[:12]}:{e}'] += 1
    print(f'{g}: {len(ps)} lần | giả bị nhận {sum(n for v, n in C["fake"].items() if acc(v))}/{sum(C["fake"].values())} | cfg {dict(C["cfg"])} | app {dict(C["app"])}')
    if hits: print('   giả bị nhận:', dict(hits))

print('\n=== F4 ===')
L4 = json.load(open(f'{K}/labels.json')); want = {'T': 'supported', 'C': 'conditional', 'F': 'not_supported', 'N': 'no_code'}
groups = {'prompt gốc (baseline)': glob.glob(f'{K}/runs/V0-*-r*') + glob.glob(f'{KP}/di-sau-f3-f5/runs/f4/*-goc-*'), '+ gợi ý điều kiện': glob.glob(f'{H}/runs/f4h/*')}
for g, ps in groups.items():
    cC = collections.Counter(); rest = [0, 0]; wrongC = collections.Counter(); per = collections.defaultdict(collections.Counter)
    for p in ps:
        key = 'mall' if 'mall' in os.path.basename(p) else 'apollo'
        o, c = res(p + '/raw.json'); cost['F4'] += c if 'chan-f3-f5' in p else 0
        V = {x['edge'].replace(' ', ''): x['verdict'] for x in o['edges']}
        for e, l in L4[key].items():
            v = V.get(e, 'missing')
            if l == 'C': cC[v == 'conditional'] += 1; per[e][v] += 1
            else:
                rest[0] += v == want[l]; rest[1] += 1
                if v == 'conditional': wrongC[e] += 1
    print(f'{g}: {len(ps)} lần | 4 quan hệ C ghi conditional {cC[True]}/{cC[True]+cC[False]} | quan hệ khác đúng nhãn chặt {rest[0]}/{rest[1]} | ghi conditional sai chỗ: {dict(wrongC)}')
    for e, cnt in per.items(): print(f'   {e}: {dict(cnt)}')

print('\n=== F5 ===')
I5 = json.load(open(f'{KP}/sinh-so-do-class/inputs.json')); L5 = json.load(open(f'{KP}/sinh-so-do-class/labels.json'))
D5 = json.load(open(f'{H}/f5_diagrams.json')); src = {}
def ref(key, a, b):
    if (key, a) not in src:
        s = open(os.path.join(I5[key]['repo_dir'], I5[key]['classes'][a])).read(); src[(key, a)] = re.sub(r'/\*.*?\*/|//[^\n]*', '', s, flags=re.S)
    return bool(re.search(r'\b' + b + r'\b', src[(key, a)]))
T = collections.Counter()
for name, d in D5.items():
    key = d['key']; sp = set(L5[key]); p = f'{H}/runs/f5v/{name}/raw.json'
    W = {}
    if os.path.exists(p):
        o, c = res(p); cost['F5'] += c; W = {x['edge'].replace(' ', ''): x['verdict'] for x in o['edges']}
    for e in d['edges']:
        a, b = e.split('->'); r = ref(key, a, b); T['ref' if r else 'noref'] += 1
        if e in sp: T[('G1 giữ', r)] += 1
        if acc(W.get(e, '')): T[('G2 giữ', r)] += 1
for g in ('G1 giữ', 'G2 giữ'):
    print(f'{g.split()[0]}: quan hệ không tham chiếu còn lại {T[(g, False)]}/{T["noref"]} | quan hệ có tham chiếu bị gỡ {T["ref"] - T[(g, True)]}/{T["ref"]}')
print('\nchi phí cơ chế', {k: round(v, 2) for k, v in cost.items()})
