"""Chấm theo PREREG.md. Dùng: python3 -I score.py"""
import json, os, glob, collections
H = os.path.dirname(os.path.abspath(__file__)); G = os.path.join(H, '..', '..', 'luu-tru', 'architecture-recovery', 'pilot', 'gt', 'out')
T = json.load(open(os.path.join(H, 'claims_tay.json'))); cost = 0
R1 = R2k = R2n = 0; rec = []; prec = []
for proj in ['mediastore', 'teastore']:
    gt = {e['edge']: e['status'] for e in json.load(open(os.path.join(G, proj, 'gt_edges.json')))['edges']}
    claims = [c['edge'] for c in T[proj]['claims']]; ngam = {c['edge'] for c in T[proj]['ngam']}
    print(f'## {proj}'); ver = sorted(e for e, s in gt.items() if s == 'verified')
    for e in claims: print(f'  câu khẳng định {e}: đáp án {gt.get(e, "không có trong đáp án")}')
    R1 += sum(gt.get(e) == 'no_evidence' for e in claims)
    print(f'  code có mà SAD không nhắc (verified, ngoài câu khẳng định tay): {len([e for e in ver if e not in claims])}/{len(ver)}', [e for e in ver if e not in claims])
    for f in sorted(glob.glob(os.path.join(H, 'runs', f'verify-{proj}-r*', 'result.json'))):
        V = {x['edge'].replace(' ', ''): x['verdict'] for x in json.load(open(f)).get('edges', [])}
        cost += json.load(open(f.replace('result', 'raw'))).get('total_cost_usd', 0)
        row = []
        for e in claims:
            s = gt.get(e)
            if s not in ('verified', 'no_evidence'): continue
            ok = (V.get(e) in ('supported', 'conditional')) == (s == 'verified'); R2n += 1; R2k += ok; row.append(f'{e}:{V.get(e)}{"" if ok else " ✗"}')
        print('  ', os.path.basename(os.path.dirname(f)), '; '.join(row))
    for f in sorted(glob.glob(os.path.join(H, 'runs', f'extract-{proj}-r*', 'result.json'))):
        E = {x['edge'].replace(' ', '') for x in json.load(open(f)).get('claims', [])}
        cost += json.load(open(f.replace('result', 'raw'))).get('total_cost_usd', 0)
        rec.append(len(E & set(claims)) / len(claims)); prec.append(len(E & (set(claims) | ngam)) / len(E) if E else 0)
        print(f'   {os.path.basename(os.path.dirname(f))}: rút {len(E)}, trùng câu tay {len(E & set(claims))}/{len(claims)}, trùng tay+ngầm {len(E & (set(claims) | ngam))}; ngoài: {sorted(E - set(claims) - ngam)}')
r3 = sum(rec) / len(rec) if rec else 0
print(f'\nR1 câu mâu thuẫn code: {R1} -> {"đạt" if R1 >= 1 else "KHÔNG đạt"} (≥ 1)')
print(f'R2 agent khớp đáp án: {R2k}/{R2n} = {100*R2k/max(R2n,1):.1f}% -> {"đạt" if R2n and R2k/R2n >= 0.8 else "KHÔNG đạt"} (≥ 80%)')
print(f'R3 recall rút câu: {100*r3:.1f}% -> {"đạt" if r3 >= 0.8 else "KHÔNG đạt"} (≥ 80%); precision (so với tay + ngầm) {100*sum(prec)/max(len(prec),1):.1f}%')
print(f'KẾT LUẬN: {"ĐI TIẾP ĐƯỢC" if R1 >= 1 and R2n and R2k/R2n >= 0.8 and r3 >= 0.8 else "CHƯA ĐẠT"}; chi phí ${cost:.2f}')
