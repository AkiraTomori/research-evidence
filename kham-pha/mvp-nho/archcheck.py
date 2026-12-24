"""MVP nhỏ: sinh sơ đồ component (mỗi class là một component) cho một package Java, rồi chỉ giữ quan hệ có bằng chứng.
Ghép lại các bước đã đo ở kham-pha/ (không thêm cơ chế mới):
  1. Sinh   : agent đọc code (prompt_gen.txt, giống tap-test/f5), có thể kèm đặc tả ngôn ngữ tự nhiên (--spec).
  2. Quét trước: tìm tên class B trong file của A (bỏ import, comment). Thấy -> có bằng chứng file:line, không cần hỏi agent (P1).
     Không thấy -> quét kế thừa: class cha/interface của A (đệ quy 3 tầng, cả ngoài package) có tham chiếu B -> quan hệ gián tiếp.
  3. Kiểm   : quan hệ còn lại gửi cho V0 (prompt_verify.txt = prompt_v0.txt). Không trả lời hoặc lý do yếu -> chạy lại một lần (P2).
  4. Lọc    : chỉ giữ supported/conditional (G2). Kiểm bằng chứng agent dẫn: dòng ±3 có nhắc tên B không.
             Agent xác nhận mà lý do nói gián tiếp, HOẶC bằng chứng không nhắc tên B -> nhóm gián tiếp / cần xem.
  5. Xuất   : diagram.mmd (Mermaid), report.md (bằng chứng từng quan hệ), result.json.
Dùng: python3 -I archcheck.py --repo <dir> --package <java.package> --out <dir> [--spec file.txt | --diagram so-do.json] [--model sonnet]"""
import argparse, json, os, re, shutil, subprocess, tempfile, time
H = os.path.dirname(os.path.abspath(__file__))
WEAK = re.compile(r"not verified|not confirm|did not (open|read|verify|check)|not (opened|read|checked|inspected)|"
                  r"no import|not imported|imports? do(es)? not show|without import|no evidence found|not found", re.I)
INDIRECT = re.compile(r"\bindirect|transitiv|through (its |the )?(super|parent|base)", re.I)

def classes(repo, pkg):
    out = {}
    for dp, _, fs in os.walk(repo):
        if '/src/test/' in dp + '/' or '/.git' in dp: continue
        for f in fs:
            if not f.endswith('.java') or f == 'package-info.java': continue
            p = os.path.join(dp, f); t = open(p, errors='ignore').read()
            if re.search(r'^\s*package\s+' + re.escape(pkg) + r'\s*;', t, re.M):
                out[f[:-5]] = os.path.relpath(p, repo)
    return dict(sorted(out.items()))

def claude(prompt, repo, model, scratch):
    work = tempfile.mkdtemp(dir=scratch); shutil.copytree(repo, work, dirs_exist_ok=True, ignore=shutil.ignore_patterns('.git'))
    cmd = ['claude', '-p', '--model', model, '--output-format', 'json', '--no-session-persistence', '--strict-mcp-config',
           '--setting-sources', '', '--max-budget-usd', '3', '--tools', 'Read,Grep,Glob', '--allowedTools', 'Read,Grep,Glob', '--', prompt]
    t0 = time.time(); r = subprocess.run(cmd, cwd=work, capture_output=True, text=True); shutil.rmtree(work, ignore_errors=True)
    try:
        raw = json.loads(r.stdout); t = raw['result']; obj = json.loads(t[t.find('{'):t.rfind('}') + 1])
    except Exception as e:
        raw, obj = {'error': str(e), 'stdout': r.stdout[-2000:]}, {}
    return obj, raw.get('total_cost_usd', 0.0), round(time.time() - t0), raw

def code_lines(path):
    L = open(path, errors='ignore').read().splitlines(); out, block = [], False
    for i, l in enumerate(L, 1):
        s = l.strip()
        if block: block = '*/' not in s; continue
        if s.startswith('/*'): block = '*/' not in s; continue
        if s.startswith(('//', 'import ', 'package ')): continue
        out.append((i, l))
    return out

def prescan(repo, C, a, b):
    rx = re.compile(r'\b' + re.escape(b) + r'\b')
    return [f'{C[a]}:{i}' for i, l in code_lines(os.path.join(repo, C[a])) if rx.search(l)][:3]

_IDX = {}
def find_file(repo, name):
    if repo not in _IDX:
        d = {}
        for dp, _, fs in os.walk(repo):
            if '/.git' in dp or '/src/test/' in dp + '/': continue
            for f in fs:
                if f.endswith('.java'): d.setdefault(f[:-5], []).append(os.path.relpath(os.path.join(dp, f), repo))
        _IDX[repo] = d
    L = _IDX[repo].get(name, [])
    return L[0] if len(L) == 1 else None  # tên trùng nhiều file -> không đoán

def supertypes(repo, rel):
    """(tên, dòng) của các type sau extends/implements trong khai báo type đầu tiên của file."""
    L = open(os.path.join(repo, rel), errors='ignore').read().splitlines(); txt, start = '', None
    for i, l in enumerate(L, 1):
        if start is None and re.search(r'\b(class|interface|enum|record)\s+\w+', l) and not l.strip().startswith(('*', '//', '/*')): start = i
        if start is not None:
            txt += ' ' + l
            if '{' in l: break
    if start is None: return []
    txt = txt.split('{')[0]
    while re.search(r'<[^<>]*>', txt): txt = re.sub(r'<[^<>]*>', '', txt)  # bỏ generic
    out = []
    for kw in ('extends', 'implements'):
        m = re.search(r'\b' + kw + r'\s+([\w.,\s]+?)(?=\bimplements\b|\bpermits\b|$)', txt)
        if m: out += [(x.strip().split('.')[-1], start) for x in m.group(1).split(',') if x.strip()]
    return out

def indirect(repo, C, a, b, depth=3):
    """A->B gián tiếp qua kế thừa: lớp cha/interface X của A (đệ quy) có tham chiếu B. Trả về chuỗi bằng chứng."""
    frontier, seen = [(C[a], [])], {C[a]}
    for _ in range(depth):
        nxt = []
        for rel, chain in frontier:
            for x, line in supertypes(repo, rel):
                if x == b: 
                    if chain: return chain + [f'{rel}:{line}'], [c.split(':')[0] for c in chain]
                    continue
                f = C.get(x) or find_file(repo, x)
                if not f or f in seen: continue
                seen.add(f); nxt.append((f, chain + [f'{rel}:{line}']))
        frontier = nxt
    return None, None

def evidence_ok(repo, C, ev, b):
    rx = re.compile(r'\b' + re.escape(b) + r'\b')
    for e in ev:
        m = re.match(r'(.+?):(\d+)', e.strip())
        if not m: continue
        p = os.path.join(repo, m.group(1).lstrip('./'))
        if not os.path.isfile(p): continue
        L = open(p, errors='ignore').read().splitlines(); n = int(m.group(2))
        if any(rx.search(L[j]) for j in range(max(0, n - 4), min(len(L), n + 3))): return True
    return False

def verify(repo, C, edges, model, scratch):
    diag = {'components': {c: {'file': C[c]} for e in edges for c in e.split('->')}, 'edges': edges}
    obj, cost, sec, raw = claude(open(os.path.join(H, 'prompt_verify.txt')).read() + '\n' + json.dumps(diag, indent=1), repo, model, scratch)
    return {x['edge'].replace(' ', ''): x for x in obj.get('edges', [])}, cost, sec, raw

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--repo', required=True); ap.add_argument('--package', required=True)
    ap.add_argument('--out', required=True); ap.add_argument('--spec'); ap.add_argument('--model', default='sonnet')
    ap.add_argument('--diagram', help='kiểm sơ đồ có sẵn (JSON {"edges":[{"edge":"A->B"}]} hoặc output claude -p) thay vì sinh')
    ap.add_argument('--scratch', default=tempfile.gettempdir()); A = ap.parse_args()
    repo = os.path.abspath(A.repo); os.makedirs(A.out, exist_ok=True); C = classes(repo, A.package); log = []
    if not C: raise SystemExit(f'không thấy class nào của package {A.package}')
    if A.diagram:  # chế độ đánh giá: bỏ bước sinh
        d = json.load(open(A.diagram))
        if 'result' in d: t = d['result']; d = json.loads(t[t.find('{'):t.rfind('}') + 1])
        gen = d
    else:  # 1. Sinh
        prompt = open(os.path.join(H, 'prompt_gen.txt')).read()
        if A.spec:
            prompt += ('\nThe diagram should explain the following specification (natural language). '
                       'Prefer the classes and relationships it talks about:\n' + open(A.spec).read().strip() + '\n')
        prompt += '\n' + A.package + '\n' + '\n'.join(f'{k}: {v}' for k, v in C.items())
        gen, cost, sec, raw = claude(prompt, repo, A.model, A.scratch); json.dump(raw, open(os.path.join(A.out, 'raw_gen.json'), 'w'))
        log.append(('sinh', cost, sec))
    G = {}
    for x in gen.get('edges', []):
        e = (x['edge'] if isinstance(x, dict) else x).replace(' ', ''); a, _, b = e.partition('->')
        if a in C and b in C and a != b: G[e] = {'edge': e, 'label': x.get('label', '') if isinstance(x, dict) else ''}
    if not G: raise SystemExit('bước sinh không trả về quan hệ hợp lệ, xem raw_gen.json')
    # 2. Quét trước
    for e, r in G.items():
        a, b = e.split('->'); ev = prescan(repo, C, a, b)
        if ev: r.update(verdict='supported', evidence=ev, by='quét trước', reason=f'tên {b} xuất hiện trong code của {a}', ev_ok=True, kind='trực tiếp'); continue
        ch, via = indirect(repo, C, a, b)
        if ch:
            names = ' -> '.join(os.path.basename(f)[:-5] for f in via)
            r.update(verdict='supported', evidence=ch, by='quét kế thừa', reason=f'{a} kế thừa {b} qua {names}', ev_ok=True, kind='gián tiếp', via=names)
    # 3. Kiểm bằng agent + chạy lại có chọn lọc
    todo = [e for e, r in G.items() if 'verdict' not in r]
    for rnd in (1, 2):
        if not todo: break
        V, cost, sec, raw = verify(repo, C, todo, A.model, A.scratch)
        json.dump(raw, open(os.path.join(A.out, f'raw_verify{rnd}.json'), 'w')); log.append((f'kiểm lần {rnd}', cost, sec))
        again = []
        for e in todo:
            v = V.get(e)
            if v: G[e].update(verdict=v.get('verdict'), evidence=v.get('evidence', []), reason=v.get('reason', ''), by=f'agent lần {rnd}')
            if rnd == 1 and (not v or (v.get('verdict') == 'not_supported' and WEAK.search(v.get('reason', '')))): again.append(e)
        todo = again
    for r in G.values():
        r.setdefault('verdict', 'không trả lời')
        if r.get('by', '').startswith('agent'):
            r['ev_ok'] = evidence_ok(repo, C, r.get('evidence', []), r['edge'].split('->')[1])
            # luật 2026-12-24 (chốt trước tập test): bằng chứng không nhắc tên đích (vd. qua getter) -> không để ở nhóm trực tiếp
            r['kind'] = 'gián tiếp' if INDIRECT.search(r.get('reason', '')) or not r['ev_ok'] else 'trực tiếp'
    # 4. Lọc + 5. Xuất
    keep = [r for r in G.values() if r['verdict'] in ('supported', 'conditional')]
    direct = [r for r in keep if r.get('kind') != 'gián tiếp']; ind = [r for r in keep if r.get('kind') == 'gián tiếp']
    drop = [r for r in G.values() if r not in keep]
    lab = lambda r: re.sub(r'[|"]', '', r['label'])[:40]
    arrow = lambda r: '-.->' if r['verdict'] == 'conditional' else '-->'
    mm = ['flowchart LR'] + ['  {} {}|{}| {}'.format(r['edge'].split('->')[0], arrow(r), lab(r), r['edge'].split('->')[1]) for r in direct]
    mm += ['  {} --o|{}| {}'.format(r['edge'].split('->')[0], 'gián tiếp' + (' qua ' + r['via'] if r.get('via') else ''), r['edge'].split('->')[1]) for r in ind]
    open(os.path.join(A.out, 'diagram.mmd'), 'w').write('\n'.join(mm) + '\n')
    total = sum(c for _, c, _ in log)
    row = lambda r: f'| {r["edge"]} | {r["verdict"]} | {r["by"]} | {"<br>".join(r.get("evidence", []))} | {"✅" if r.get("ev_ok") else "📝"} | {r.get("reason", "")} |'
    R = [f'# Sơ đồ có kiểm chứng: `{A.package}`', '',
         f'- {len(C)} class; đề xuất {len(G)} quan hệ; **giữ {len(keep)}** ({len(direct)} trực tiếp, {len(ind)} gián tiếp), bỏ {len(drop)} (không có bằng chứng).',
         f'- Quét trước xác nhận {sum(r.get("by") == "quét trước" for r in G.values())}; quét kế thừa {sum(r.get("by") == "quét kế thừa" for r in G.values())}; '
         f'agent xác nhận {sum(r.get("by", "").startswith("agent") for r in keep)}; bằng chứng agent dẫn không khớp tên đích: '
         f'{sum(1 for r in keep if not r.get("ev_ok"))}.',
         f'- Chi phí theo giá API ${total:.2f}; ' + (', '.join(f'{n} ${c:.2f}/{s}s' for n, c, s in log) or 'không gọi agent') + '.',
         '', 'Ký hiệu: `-->` trực tiếp, `-.->` có điều kiện, `--o` gián tiếp hoặc cần xem (qua class cha/interface, hoặc bằng chứng không nhắc tên đích).', '',
         '```mermaid', *mm, '```', '', '## Quan hệ trực tiếp', '', '| Quan hệ | Kết luận | Bởi | Bằng chứng | Khớp | Lý do |', '|---|---|---|---|---|---|']
    R += [row(r) for r in direct]
    R += ['', '## Quan hệ gián tiếp / cần xem', '', '| Quan hệ | Kết luận | Bởi | Bằng chứng | Khớp | Lý do |', '|---|---|---|---|---|---|']
    R += [row(r) for r in ind]
    R += ['', '## Quan hệ bị bỏ', '', '| Quan hệ | Kết luận | Lý do |', '|---|---|---|']
    R += [f'| {r["edge"]} | {r["verdict"]} | {r.get("reason", "")} |' for r in drop]
    open(os.path.join(A.out, 'report.md'), 'w').write('\n'.join(R) + '\n')
    json.dump({'package': A.package, 'classes': C, 'edges': list(G.values()), 'log': log}, open(os.path.join(A.out, 'result.json'), 'w'), indent=1, ensure_ascii=False)
    print(R[2]); print(R[3]); print(R[4])

if __name__ == '__main__':
    main()
