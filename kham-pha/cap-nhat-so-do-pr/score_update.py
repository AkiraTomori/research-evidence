"""Chấm ngách 3. Thay đổi đúng = (cạnh thêm ∩ Spoon thêm) + (cạnh bỏ ∩ Spoon bỏ). Thay đổi thừa = agent đổi mà Spoon không đổi.
Cạnh của class bị xóa tính tự động là bỏ (agent khai báo danh sách class sau commit).
Commit 'control': mọi thay đổi đều là thừa.
Dùng: python3 -I score_update.py runs/"""
import sys, os, json, re, glob
H = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(os.path.join(H, 'commits.json')))
R = {r['commit']: (k, r) for k in D for r in D[k]}
tot = {'change': [0, 0, 0, 0.0], 'control': [0, 0, 0, 0.0]}
for run in sorted(glob.glob(os.path.join(sys.argv[1], '*'))):
    c = os.path.basename(run); kind, r = R[c]
    d = json.load(open(os.path.join(run, 'raw.json'))); cost = d.get('total_cost_usd', 0)
    try: o = json.loads(re.search(r'\{.*\}', d['result'], re.S).group(0))
    except Exception as e: print(c, 'PARSE FAIL', e); continue
    cls = set(o.get('classes') or r['classes_after'])
    norm = lambda xs: {x['edge'].replace(' ', '') for x in xs}
    new = (set(r['edges_before']) - norm(o.get('removed', []))) | norm(o.get('added', []))
    new = {e for e in new if all(x in cls for x in e.split('->'))}
    ag_add, ag_rm = new - set(r['edges_before']), set(r['edges_before']) - new
    sp_add, sp_rm = set(r['added']), set(r['removed'])
    ok = len(ag_add & sp_add) + len(ag_rm & sp_rm); need = len(sp_add) + len(sp_rm)
    extra = sorted((ag_add - sp_add) | (ag_rm - sp_rm)); miss = sorted((sp_add - ag_add) | (sp_rm - ag_rm))
    t = tot[kind]; t[0] += ok; t[1] += need; t[2] += len(extra); t[3] += cost
    print(f'{kind:7} {c} đúng {ok}/{need} thừa {len(extra)} ${cost:.2f} | sót {miss} | thừa {extra} | {r["subject"][:50]}')
for k, (ok, need, ex, cost) in tot.items(): print(f'TỔNG {k}: đúng {ok}/{need}, thừa {ex}, ${cost:.2f}')
