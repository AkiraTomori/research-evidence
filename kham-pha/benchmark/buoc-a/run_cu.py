"""Chạy MVP (archcheck.py, chế độ đánh giá) trên mũi tên class -> class của DeepWiki.
Dùng nguyên các hàm của ../mvp-nho/archcheck.py; chỉ khác: danh sách class lấy từ hai đầu mũi tên (khác package được).
Dùng: python3 -I run_eval.py <key> <lượt> <scratch>   (key trong inputs.json)"""
import json, os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', '..', 'mvp-nho'))
import archcheck as M
key, rnd, scratch = sys.argv[1], int(sys.argv[2]), sys.argv[3]
v = json.load(open(os.path.join(H, '..', 'inputs.json')))[key]; repo, C = v['repo_dir'], v['classes']
out = os.path.join(H, 'runs_cu', f'{key}-r{rnd}'); os.makedirs(out, exist_ok=True)
G = {e: {'edge': e} for e in v['edges']}; log = []
for e, r in G.items():  # quét trước, quét kế thừa
    a, b = e.split('->'); ev = M.prescan(repo, C, a, b)
    if ev: r.update(verdict='supported', evidence=ev, by='quét trước', ev_ok=True, kind='trực tiếp'); continue
    ch, via = M.indirect(repo, C, a, b)
    if ch: r.update(verdict='supported', evidence=ch, by='quét kế thừa', ev_ok=True, kind='gián tiếp')
todo = [e for e, r in G.items() if 'verdict' not in r]
for k in (1, 2):  # agent kiểm + chạy lại một lần
    if not todo: break
    V, cost, sec, raw = M.verify(repo, C, todo, 'sonnet', scratch)
    json.dump(raw, open(os.path.join(out, f'raw_verify{k}.json'), 'w')); log.append((f'kiểm lần {k}', cost, sec))
    again = []
    for e in todo:
        x = V.get(e)
        if x: G[e].update(verdict=x.get('verdict'), evidence=x.get('evidence', []), reason=x.get('reason', ''), by=f'agent lần {k}')
        if k == 1 and (not x or (x.get('verdict') == 'not_supported' and M.WEAK.search(x.get('reason', '')))): again.append(e)
    todo = again
for r in G.values():  # lọc
    r.setdefault('verdict', 'không trả lời')
    if r.get('by', '').startswith('agent'):
        r['ev_ok'] = M.evidence_ok(repo, C, r.get('evidence', []), r['edge'].split('->')[1])
        r['kind'] = 'gián tiếp' if M.INDIRECT.search(r.get('reason', '')) or not r['ev_ok'] else 'trực tiếp'
    keep = r['verdict'] in ('supported', 'conditional')
    r['outcome'] = ('giữ trực tiếp' if r.get('kind') != 'gián tiếp' else 'giữ gián tiếp') if keep else 'bỏ'
json.dump({'key': key, 'round': rnd, 'edges': list(G.values()), 'log': log}, open(os.path.join(out, 'result.json'), 'w'), indent=1, ensure_ascii=False)
print(key, rnd, {o: sum(r['outcome'] == o for r in G.values()) for o in ('giữ trực tiếp', 'giữ gián tiếp', 'bỏ')}, f'${sum(c for _, c, _ in log):.2f}')
