"""Bước B (mức service). Hai cấu hình chỉ khác prompt và cách ra quyết định:
  cu : prompt_cu.txt (= bang-chung-ngoai-repo/prompt_v0.txt, agent tự phán: supported|conditional|not_supported|no_code)
  moi: prompt_moi.txt (agent trả loại kết nối), luật RULE quyết định.
Cả hai: một lần gọi agent + một lần hỏi lại cho các quan hệ agent không trả lời. sonnet, chỉ Read/Grep/Glob, như các thí nghiệm trước.
Dùng: python3 -I run.py <cu|moi> <app> <lượt> <scratch>"""
import json, os, sys, shutil, subprocess, tempfile, time
H = os.path.dirname(os.path.abspath(__file__))
KEEP = {'service_call', 'gateway_route', 'infrastructure', 'datastore', 'messaging', 'external'}   # chốt trước khi chạy
def rule(x):  # -> trạng thái
    t = x.get('type')
    if t in KEEP: return 'conditional' if x.get('condition') else 'supported'
    if t == 'implicit': return 'implicit'      # ngầm định: không có dòng bằng chứng, không tính là đã kiểm chứng
    if t == 'no_code': return 'no_code'
    return 'not_supported'
def call(prompt, ws, scratch):
    work = tempfile.mkdtemp(dir=scratch)
    for name, src in ws.items(): shutil.copytree(src, os.path.join(work, name), ignore=shutil.ignore_patterns('.git'), symlinks=True)
    cmd = ['claude', '-p', '--model', 'sonnet', '--output-format', 'json', '--no-session-persistence', '--strict-mcp-config',
           '--setting-sources', '', '--max-budget-usd', '3', '--tools', 'Read,Grep,Glob', '--allowedTools', 'Read,Grep,Glob', '--', prompt]
    t0 = time.time(); r = subprocess.run(cmd, cwd=work, capture_output=True, text=True); shutil.rmtree(work, ignore_errors=True)
    try: raw = json.loads(r.stdout); t = raw['result']; obj = json.loads(t[t.find('{'):t.rfind('}') + 1])
    except Exception as e: raw, obj = {'error': str(e), 'stdout': r.stdout[-2000:]}, {}
    return obj, raw.get('total_cost_usd', 0.0), round(time.time() - t0), raw
cfg, app, rnd, scratch = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
v = json.load(open(os.path.join(H, 'inputs.json')))[app]; P = open(os.path.join(H, f'prompt_{cfg}.txt')).read()
out = os.path.join(H, f'runs_{cfg}', f'{app}-r{rnd}'); os.makedirs(out, exist_ok=True)
G = {e: {'edge': e} for e in v['edges']}; todo = list(G); log = []
for k in (1, 2):
    if not todo: break
    diag = {'components': {c: x for c, x in v['components'].items() if any(c in e.split('->') for e in todo)}, 'edges': todo}
    obj, cost, sec, raw = call(P + '\n' + json.dumps(diag, indent=1), v['workspace'], scratch)
    json.dump(raw, open(os.path.join(out, f'raw{k}.json'), 'w')); log.append((f'lần {k}', cost, sec))
    V = {x.get('edge', '').replace(' ', ''): x for x in obj.get('edges', [])}
    for e in todo:
        x = V.get(e)
        if not x: continue
        st = rule(x) if cfg == 'moi' else x.get('verdict')
        G[e].update(status=st, type=x.get('type'), condition=x.get('condition'), evidence=x.get('evidence', []), reason=x.get('reason', ''), by=f'agent lần {k}')
    todo = [e for e in todo if 'status' not in G[e]]
for r in G.values():
    r.setdefault('status', 'không trả lời'); r['keep'] = r['status'] in ('supported', 'conditional')
json.dump({'app': app, 'cfg': cfg, 'round': rnd, 'edges': list(G.values()), 'log': log}, open(os.path.join(out, 'result.json'), 'w'), indent=1, ensure_ascii=False)
print(cfg, app[:30], rnd, {s: sum(r['status'] == s for r in G.values()) for s in sorted({r['status'] for r in G.values()})}, f'${sum(c for _, c, _ in log):.2f}')
