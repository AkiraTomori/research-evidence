"""Biến thể "agent phân loại, luật quyết định" của ../so-do-deepwiki/run_eval.py.
Giống hệt run_eval.py (quét trước, quét kế thừa, agent kiểm + chạy lại một lần, sonnet), chỉ khác bước agent:
agent trả về loại kết nối (prompt_typed.txt), kết luận giữ/bỏ do luật RULE dưới đây quyết định.
Dùng: python3 -I run_typed.py <key> <lượt> <scratch>"""
import json, os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', '..', 'mvp-nho'))
import archcheck as M
KEEP = {'direct', 'via_abstraction', 'via_registration', 'via_implementation'}   # luật quyết định, chốt trước khi chạy
INDIRECT_T = {'via_abstraction', 'via_registration', 'via_implementation'}
def rule(x):
    t = x.get('type'); cond = x.get('condition')
    if t == 'no_code': return 'no_code'
    if t in KEEP: return 'conditional' if cond else 'supported'
    return 'not_supported'
key, rnd, scratch = sys.argv[1], int(sys.argv[2]), sys.argv[3]
v = json.load(open(os.path.join(H, '..', 'inputs.json')))[key]; repo, C = v['repo_dir'], v['classes']
out = os.path.join(H, 'runs_moi', f'{key}-r{rnd}'); os.makedirs(out, exist_ok=True)
P = open(os.path.join(H, '..', '..', 'loai-bang-chung', 'prompt_typed.txt')).read()
G = {e: {'edge': e} for e in v['edges']}; log = []
for e, r in G.items():
    a, b = e.split('->'); ev = M.prescan(repo, C, a, b)
    if ev: r.update(verdict='supported', evidence=ev, by='quét trước', type='direct'); continue
    ch, via = M.indirect(repo, C, a, b)
    if ch: r.update(verdict='supported', evidence=ch, by='quét kế thừa', type='inherit')
todo = [e for e, r in G.items() if 'verdict' not in r]
for k in (1, 2):
    if not todo: break
    diag = {'components': {c: {'file': C[c]} for e in todo for c in e.split('->')}, 'edges': todo}
    obj, cost, sec, raw = M.claude(P + '\n' + json.dumps(diag, indent=1), repo, 'sonnet', scratch)
    V = {x['edge'].replace(' ', ''): x for x in obj.get('edges', [])}
    json.dump(raw, open(os.path.join(out, f'raw_verify{k}.json'), 'w')); log.append((f'kiểm lần {k}', cost, sec))
    again = []
    for e in todo:
        x = V.get(e)
        if x: G[e].update(type=x.get('type'), condition=x.get('condition'), verdict=rule(x), evidence=x.get('evidence', []), reason=x.get('reason', ''), by=f'agent lần {k}')
        if k == 1 and (not x or (x.get('type') == 'none' and M.WEAK.search(x.get('reason', '')))): again.append(e)
    todo = again
for r in G.values():
    r.setdefault('verdict', 'không trả lời')
    keep = r['verdict'] in ('supported', 'conditional')
    r['outcome'] = ('giữ gián tiếp' if r.get('type') in INDIRECT_T | {'inherit'} else 'giữ trực tiếp') if keep else 'bỏ'
json.dump({'key': key, 'round': rnd, 'edges': list(G.values()), 'log': log}, open(os.path.join(out, 'result.json'), 'w'), indent=1, ensure_ascii=False)
print(key, rnd, {o: sum(r['outcome'] == o for r in G.values()) for o in ('giữ trực tiếp', 'giữ gián tiếp', 'bỏ')}, f'${sum(c for _, c, _ in log):.2f}')
