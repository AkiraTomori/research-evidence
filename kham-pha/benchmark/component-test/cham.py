"""Chấm mức component theo PREREG.md. Dùng: python3 -I cham.py"""
import json, os, csv, collections
H = os.path.dirname(os.path.abspath(__file__)); M = json.load(open(os.path.join(H, 'may.json'))); KEYS = list(M)
LAB = {}
for k in KEYS:
    p = os.path.join(H, 'nhan', f'nhan_{k}.csv')
    if os.path.exists(p): LAB.update({(k, r['canh']): r['nhan'] for r in csv.DictReader(open(p))})
TRUTH = {}   # theo QUY-UOC: máy thấy đúng -> đúng; A không có code -> sai; còn lại theo nhãn mù (R, C đúng; N, P, W sai; ? bỏ)
for k in KEYS:
    for r in M[k]['edges']:
        e = (k, r['canh'])
        if r['may_dung']: TRUTH[e] = True
        elif not r.get('A_co_code'): TRUTH[e] = False
        elif LAB.get(e) in ('R', 'C'): TRUTH[e] = True
        elif LAB.get(e) in ('N', 'P', 'W'): TRUTH[e] = False
HARD = {e for e in TRUTH if not next(r for r in M[e[0]]['edges'] if r['canh'] == e[1])['may_dung'] and next(r for r in M[e[0]]['edges'] if r['canh'] == e[1]).get('A_co_code')}
def load(cfg):
    keep, cost, miss = collections.defaultdict(list), 0.0, 0
    for k in KEYS:
        for r in range(1, 6):
            p = os.path.join(H, f'runs_{cfg}', f'{k}-r{r}', 'result.json')
            if not os.path.exists(p): miss += 1; continue
            d = json.load(open(p)); cost += sum(c for _, c, _ in d['log'])
            for x in d['edges']: keep[(k, x['edge'])].append(x['keep'])
    return keep, cost, miss
def score(name, keep, subset=None):
    S = [e for e in TRUTH if subset is None or e in subset]
    T = [e for e in S if TRUTH[e]]; F = [e for e in S if not TRUTH[e]]
    tp = sum(sum(keep[e]) for e in T); nt = sum(len(keep[e]) for e in T); fp = sum(sum(keep[e]) for e in F); nf = sum(len(keep[e]) for e in F)
    fl = sum(len(set(keep[e])) > 1 for e in S)
    print(f"  {name}: giữ đúng {tp}/{nt} ({100*tp/max(nt,1):.1f}%) | giữ sai {fp}/{nf} ({100*fp/max(nf,1):.1f}%) | độ đúng {100*(tp+nf-fp)/max(nt+nf,1):.1f}% | đổi kết luận {fl}/{len(S)}")
    return dict(tp=tp, nt=nt, fp=fp, nf=nf, fl=fl, n=len(S))
print(f'Đáp án: {len(TRUTH)} quan hệ ({sum(TRUTH.values())} đúng, {sum(not t for t in TRUTH.values())} sai); bỏ vì nhãn "?" hoặc thiếu nhãn: {sum(len(M[k]["edges"]) for k in KEYS) - len(TRUTH)}')
code_only = {e: [next(r for r in M[e[0]]['edges'] if r['canh'] == e[1])['code']] for e in TRUTH}
machine = {e: [next(r for r in M[e[0]]['edges'] if r['canh'] == e[1])['may_dung']] for e in TRUTH}
R = {}
print('## Toàn bộ quan hệ'); R['code'] = score('Chỉ theo code (Spoon)', code_only); R['may'] = score('Gom bằng máy (code + pom + qua_con)', machine)
kc, cc, mc = load('cu'); km, cm, mm = load('moi')
R['cu'] = score(f'Agent một mình, V0 (lượt thiếu {mc}, ${cc:.2f})', kc); R['moi'] = score(f'Máy + agent phân loại + luật (lượt thiếu {mm}, ${cm:.2f})', km)
print('## Riêng phần máy không thấy mà A có code (gán mù)'); score('Agent một mình, V0', kc, HARD); score('Máy + agent phân loại + luật', km, HARD)
acc = lambda s: (s['tp'] + s['nf'] - s['fp']) / max(s['nt'] + s['nf'], 1)
m, c, b = R['moi'], R['cu'], R['code']
r1 = m['fp'] <= 0.05 * m['nf']; r2 = m['tp'] >= 0.85 * m['nt']; r3 = m['fl'] <= 0.10 * m['n']; r4 = acc(m) - acc(c) >= 0.05 and acc(m) - acc(b) >= 0.05
print(f"## Luật: (1) giữ sai ≤ 5%: {r1} | (2) giữ đúng ≥ 85%: {r2} | (3) đổi kết luận ≤ 10%: {r3} | (4) độ đúng hơn cả agent một mình và chỉ-theo-code ≥ 5 điểm: {r4}")
print('KẾT LUẬN:', 'ĐẠT' if r1 and r2 and r3 and r4 else 'TRUNG LẬP' if r1 and r2 and r3 else 'KHÔNG ĐẠT')
