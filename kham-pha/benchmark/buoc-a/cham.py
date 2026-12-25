"""Chấm bước A theo PREREG.md. Dùng: python3 -I cham.py"""
import csv, json, os, collections
H = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(H, '..')
KEYS = ['eladmin', 'powerjob', 'novel']; POS, NEG = set('DIKM'), set('GLNW')
L = {f'{k}|{r["canh"]}': r['nhan'] for k in KEYS for r in csv.DictReader(open(os.path.join(B, 'nhan', f'nhan_{k}.csv')))}
I = json.load(open(os.path.join(B, 'inputs.json'))); S = set()
for k in KEYS:
    deps = collections.defaultdict(set)
    for c in json.load(open(I[k]['spoon']))['classes']: deps[c['name']] |= set(c['depends_on_internal'])
    S |= {f'{k}|{e}' for e in I[k]['edges'] if e.split('->')[1] in deps[e.split('->')[0]]}
def load(d):
    keep, miss = collections.defaultdict(list), 0
    for k in KEYS:
        for r in range(1, 6):
            p = os.path.join(H, d, f'{k}-r{r}', 'result.json')
            if not os.path.exists(p): miss += 1; continue
            for x in json.load(open(p))['edges']: keep[f'{k}|{x["edge"]}'].append(x['outcome'] != 'bỏ')
    return keep, miss
def stats(keep):
    tp = sum(sum(keep[e]) for e in L if L[e] in POS); np_ = sum(len(keep[e]) for e in L if L[e] in POS)
    fp = sum(sum(keep[e]) for e in L if L[e] in NEG); nn = sum(len(keep[e]) for e in L if L[e] in NEG)
    fl = sum(len(set(keep[e])) > 1 for e in L if L[e] in POS | {'I2'}); nfl = sum(L[e] in POS | {'I2'} for e in L)
    sd = sum(len(keep[e]) - sum(keep[e]) for e in S); sn = sum(len(keep[e]) for e in S)
    return dict(tp=tp, np=np_, fp=fp, nn=nn, fl=fl, nfl=nfl, sd=sd, sn=sn)
R = {}
for name, d in [('cũ (agent tự phán)', 'runs_cu'), ('mới (agent phân loại, luật quyết định)', 'runs_moi')]:
    keep, miss = load(d); s = stats(keep); R[name] = s
    print(f"## {name}: lượt thiếu {miss}/15")
    print(f"  giữ đúng {s['tp']}/{s['np']} ({100*s['tp']/max(s['np'],1):.0f}%) | giữ sai {s['fp']}/{s['nn']} | đổi kết luận (D,I,K,M,I2) {s['fl']}/{s['nfl']} | bỏ nhầm quan hệ Spoon có {s['sd']}/{s['sn']}")
    for lab in ['D', 'I', 'K', 'M', 'I2', 'G', 'L', 'N', 'W']:
        es = [e for e in L if L[e] == lab]
        if es: print(f"    {lab}: giữ {sum(sum(keep[e]) for e in es)}/{sum(len(keep[e]) for e in es)}, đổi kết luận {sum(len(set(keep[e]))>1 for e in es)}/{len(es)}")
print('## Script tìm tên (quét trước + kế thừa, không LLM): giữ đúng 0% (theo định nghĩa nhóm U), giữ sai 0')
c, m = R['cũ (agent tự phán)'], R['mới (agent phân loại, luật quyết định)']
r = lambda s: s['tp'] / s['np']
c1 = m['fp'] <= 0.03 * m['nn']; c2 = r(m) >= 0.80; c3 = m['fl'] <= 0.20 * m['nfl']; c4 = m['sd'] <= 0.02 * m['sn']
better = (r(m) - r(c) >= 0.10) or (c['fl'] - m['fl'] >= 5)
print(f"## Luật: (1) giữ sai ≤ 3%: {c1} | (2) giữ đúng ≥ 80%: {c2} | (3) đổi kết luận ≤ 20%: {c3} | (4) bỏ nhầm Spoon ≤ 2%: {c4} | hơn cũ (≥ 10 điểm giữ đúng hoặc ≥ 5 quan hệ bớt đổi): {better}")
print('KẾT LUẬN:', 'ĐẠT' if c1 and c2 and c3 and c4 and better else 'TRUNG LẬP' if c1 and c2 and c3 and c4 else 'KHÔNG ĐẠT')
