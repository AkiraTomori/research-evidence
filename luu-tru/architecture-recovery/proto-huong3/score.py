"""Chấm smoke test cho một lượt loop.py. CẢNH BÁO: GT (gt_edges.json, status verified) do CHÍNH bộ kiểm
build_gt.py dựng; verdict của vòng lặp cũng đến từ bộ kiểm đó => điểm vòng cuối bị phụ thuộc (tự chấm).
Dùng: python3 score.py <project> <run_dir>    |  python3 score.py <project> --replay <raw.json của B2 cũ>"""
import os, sys, json, re, glob, collections
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
proj = sys.argv[1]
G = {e['edge'] for e in json.load(open(os.path.join(HERE, f'../pilot/gt/out/{proj}/gt_edges.json')))['edges'] if e['status'] == 'verified'}
def pr(S, name):
    S = set(S); tp = len(S & G)
    p = tp / len(S) if S else 0.0
    print(f'  {name:<34} n={len(S):<3} P={p:.2f} R={tp/len(G):.2f} (TP {tp}, FP {len(S-G)}, FN {len(G-S)})  FP={sorted(S-G)}  FN={sorted(G-S)}')
def evcount(ver):
    c = collections.Counter(e['check'] for v in ver for e in v['evidence']); c['n'] = sum(len(v['evidence']) for v in ver); return dict(c)
print(f'== {proj}: GT verified {len(G)} cạnh (dựng bởi build_gt.py = cùng bộ kiểm -> TỰ CHẤM, chỉ là smoke test)')
if sys.argv[2] == '--replay':
    from verifier import Verifier
    V = Verifier(proj); d = json.load(open(sys.argv[3])); o = json.loads(re.search(r'\{.*\}', d['result'], re.S).group(0))
    mp = {}
    for c in o['components']:
        v = collections.Counter(x for x in (V.owner(str(e.get('file', '')).lstrip('./')) for e in c.get('evidence') or []) if x)
        mp[c['name']] = v.most_common(1)[0][0] if v else None
    ver = [V.check(mp.get(e['source']), mp.get(e['target']), e.get('evidence')) for e in o['edges'] if mp.get(e['source']) and mp.get(e['target']) and mp[e['source']] != mp[e['target']]]
    pr({v['edge'] for v in ver}, 'B2 cũ, không lọc'); pr({v['edge'] for v in ver if v['verdict'] == 'accept'}, 'B2 cũ, chỉ giữ cạnh bộ kiểm accept')
    print('  evidence:', evcount(ver)); print('  reject:', collections.Counter(r for v in ver if v['verdict'] == 'reject' for r in v['reasons']))
    for v in ver:
        if v['verdict'] == 'reject': print('   ', v['edge'], v['reasons'])
    sys.exit()
rd = sys.argv[2]; R = [json.load(open(f)) for f in sorted(glob.glob(os.path.join(rd, 'r*_verdicts.json')))]
fin = json.load(open(os.path.join(rd, 'final.json')))
r0 = R[0]['verdicts']
pr({v['edge'] for v in r0}, 'vòng 0, không lọc (~B2)')
pr({v['edge'] for v in r0 if v['verdict'] == 'accept'}, 'vòng 0, chỉ cạnh accept')
pr(fin['accepted'], f'cuối (accept sau {len(R)-1} vòng sửa)')
for r in R:
    ver = r['verdicts']
    print(f"  -- vòng {r['round']}: {len(ver)} cạnh gửi bộ kiểm, accept {sum(v['verdict']=='accept' for v in ver)}, reject {sum(v['verdict']=='reject' for v in ver)}, rút {len(r['withdrawn'])}, parse_ok={r['parse_ok']}")
    print('     lý do reject:', dict(collections.Counter(x for v in ver if v['verdict'] == 'reject' for x in v['reasons'])))
    print('     evidence:', evcount(ver))
    for v in ver:
        print(f"     {v['verdict']:<7}{v['edge']:<40}{v['edge_status'] or '-':<26}{','.join(v['reasons'])}")
    if r['withdrawn']: print('     rút:', [w.get('edge') for w in r['withdrawn']])
rej0 = {v['edge'] for v in r0 if v['verdict'] == 'reject'}
fixed = rej0 & set(fin['accepted'])
print(f'  -- cạnh bị reject ở vòng 0: {len(rej0)}; sửa được (accept ở vòng sau): {len(fixed)} {sorted(fixed)}')
print(f'  -- cạnh sửa được nằm trong GT: {len(fixed & G)}; cạnh thêm mới ở vòng sửa (không có ở vòng 0): {sorted(set(fin["accepted"]) - {v["edge"] for v in r0})}')
