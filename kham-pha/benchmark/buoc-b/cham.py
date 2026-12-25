"""Chấm bước B theo PREREG.md. Dùng: python3 -I cham.py"""
import json, os, collections
H = os.path.dirname(os.path.abspath(__file__)); I = json.load(open(os.path.join(H, 'inputs.json')))
def load(cfg, split):
    keep, st, miss, cost = collections.defaultdict(list), collections.defaultdict(list), 0, 0.0
    for a, v in I.items():
        if v['split'] != split: continue
        for r in range(1, 6):
            p = os.path.join(H, f'runs_{cfg}', f'{a}-r{r}', 'result.json')
            if not os.path.exists(p): miss += 1; continue
            d = json.load(open(p)); cost += sum(c for _, c, _ in d['log'])
            for x in d['edges']: keep[(a, x['edge'])].append(x['keep']); st[(a, x['edge'])].append(x['status'])
    T = [(a, e) for a, v in I.items() if v['split'] == split for e, t in v['truth'].items() if t]
    F = [(a, e) for a, v in I.items() if v['split'] == split for e, t in v['truth'].items() if not t]
    s = dict(tp=sum(sum(keep[k]) for k in T), nt=sum(len(keep[k]) for k in T), fp=sum(sum(keep[k]) for k in F), nf=sum(len(keep[k]) for k in F),
             fl=sum(len(set(keep[k])) > 1 for k in T), nT=len(T), miss=miss, cost=cost,
             imp_t=sum(x == 'implicit' for k in T for x in st[k]), imp_f=sum(x == 'implicit' for k in F for x in st[k]),
             st_t=collections.Counter(x for k in T for x in st[k]), st_f=collections.Counter(x for k in F for x in st[k]))
    return s
for split in ['dev', 'test']:
    R = {}
    for cfg in ['cu', 'moi']:
        s = load(cfg, split); R[cfg] = s
        print(f"## {split} / {cfg}: lượt thiếu {s['miss']} | ${s['cost']:.2f}")
        print(f"  giữ đúng {s['tp']}/{s['nt']} ({100*s['tp']/max(s['nt'],1):.1f}%) | giữ sai {s['fp']}/{s['nf']} | quan hệ thật đổi kết luận {s['fl']}/{s['nT']}")
        print(f"  trạng thái trên quan hệ thật: {dict(s['st_t'])}")
        print(f"  trạng thái trên quan hệ giả: {dict(s['st_f'])}")
    c, m = R['cu'], R['moi']; rc, rm = c['tp'] / c['nt'], m['tp'] / m['nt']
    r1 = m['fp'] <= 0.05 * m['nf']; r2 = rm >= 0.85; r3 = m['fl'] <= 0.15 * m['nT']
    r4 = ((c['fp'] - m['fp'] >= 3) or (c['fl'] - m['fl'] >= 5) or (rm - rc >= 0.05)) and (rc - rm <= 0.05)
    print(f"## {split} luật: (1) giữ sai ≤ 5%: {r1} | (2) giữ đúng ≥ 85%: {r2} | (3) đổi kết luận ≤ 15%: {r3} | (4) hơn cũ: {r4}")
    print(f"KẾT LUẬN {split}:", 'ĐẠT' if r1 and r2 and r3 and r4 else 'TRUNG LẬP' if r1 and r2 and r3 else 'KHÔNG ĐẠT', '\n')
