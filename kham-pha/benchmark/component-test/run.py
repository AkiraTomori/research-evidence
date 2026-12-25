"""Mức component. Cấu hình:
  cu : agent một mình, prompt V0 (prompt_cu.txt, tự phán), trên mọi quan hệ module của sơ đồ.
  moi: bằng chứng máy (may.json: code, pom, qua_con -> giữ; A không có code -> bỏ) + agent trả loại (prompt_moi.txt) cho phần còn lại, luật quyết định.
Cả hai: một lần gọi + một lần hỏi lại quan hệ chưa trả lời; sonnet; Read/Grep/Glob.
Dùng: python3 -I run.py <cu|moi> <repo> <lượt> <scratch>"""
import json, os, sys, shutil, subprocess, tempfile, time
H = os.path.dirname(os.path.abspath(__file__)); KEEP = {'runtime_call', 'code_or_build'}   # chốt trước
def call(prompt, repo, scratch):
    work = os.path.join(tempfile.mkdtemp(dir=scratch), 'w'); shutil.copytree(repo, work, ignore=shutil.ignore_patterns('.git', 'node_modules', 'target'), symlinks=True)
    cmd = ['claude', '-p', '--model', 'sonnet', '--output-format', 'json', '--no-session-persistence', '--strict-mcp-config', '--setting-sources', '', '--max-budget-usd', '3',
           '--tools', 'Read,Grep,Glob', '--allowedTools', 'Read,Grep,Glob', '--', prompt]
    t0 = time.time(); r = subprocess.run(cmd, cwd=work, capture_output=True, text=True); shutil.rmtree(os.path.dirname(work), ignore_errors=True)
    try: raw = json.loads(r.stdout); t = raw['result']; obj = json.loads(t[t.find('{'):t.rfind('}') + 1])
    except Exception as e: raw, obj = {'error': str(e), 'stdout': r.stdout[-2000:]}, {}
    return obj, raw.get('total_cost_usd', 0.0), round(time.time() - t0), raw
cfg, key, rnd, scratch = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
v = json.load(open(os.path.join(H, 'may.json')))[key]; P = open(os.path.join(H, f'prompt_{cfg}.txt')).read()
out = os.path.join(H, f'runs_{cfg}', f'{key}-r{rnd}'); os.makedirs(out, exist_ok=True)
G = {r['canh']: {'edge': r['canh']} for r in v['edges']}
if cfg == 'moi':
    for r in v['edges']:
        if r['may_dung']: G[r['canh']].update(status='supported', by='máy', type='code' if r['code'] else 'pom' if r['pom'] else 'qua_con')
        elif not r.get('A_co_code'): G[r['canh']].update(status='not_supported', by='máy', type='A_khong_co_code')
todo = [e for e in G if 'status' not in G[e]]; log = []
for k in (1, 2):
    if not todo: break
    mods = {m: v['module_dirs'][m] for e in todo for m in e.split('->')}
    diag = ({'components': {m: {'dir': d} for m, d in mods.items()}, 'edges': todo} if cfg == 'cu' else {'modules': mods, 'relationships': todo})
    obj, cost, sec, raw = call(P + '\n' + json.dumps(diag, indent=1), v['repo'], scratch)
    json.dump(raw, open(os.path.join(out, f'raw{k}.json'), 'w')); log.append((f'lần {k}', cost, sec))
    V = {x.get('edge', '').replace(' ', ''): x for x in obj.get('edges', [])}
    for e in todo:
        x = V.get(e)
        if not x: continue
        st = x.get('verdict') if cfg == 'cu' else ('supported' if x.get('type') in KEEP else 'not_supported')
        G[e].update(status=st, type=x.get('type'), evidence=x.get('evidence', []), reason=x.get('reason', ''), by=f'agent lần {k}')
    todo = [e for e in todo if 'status' not in G[e]]
for r in G.values(): r.setdefault('status', 'không trả lời'); r['keep'] = r['status'] in ('supported', 'conditional')
json.dump({'key': key, 'cfg': cfg, 'round': rnd, 'edges': list(G.values()), 'log': log}, open(os.path.join(out, 'result.json'), 'w'), indent=1, ensure_ascii=False)
print(cfg, key, rnd, 'giữ', sum(r['keep'] for r in G.values()), '/', len(G), f'${sum(c for _, c, _ in log):.2f}')
