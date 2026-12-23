"""Dựng GT mũi tên có kiểm chứng (verified-merge) cho dự án Java, TẤT ĐỊNH, không dùng LLM để phán.
1) Component <- file: gold standard SAM->code của ArDoCo (tiền tố dài nhất).
2) Bộ kiểm chứng: với mỗi file thuộc A, tìm tham chiếu tới T:
   import  : import FQN của type khai báo trong file thuộc T (hoặc import pkg.* của T)
   use     : dòng dùng tên type của T đã import / cùng package
   channel : marker kênh khai báo trong config dự án (REST enum, client lib, thư viện ngoài)
   config  : ejbconfig.xml nối required interface của A tới EJB cung cấp T (MediaStore)
3) Ứng viên = mọi cặp có hit ∪ mũi tên do PCM / đáp án cũ / các lượt LLM đề xuất.
4) Kiểm nội dung evidence của LLM: file thuộc A? cửa sổ ±3 dòng có hit tới T?
Dùng: python3 -I build_gt.py <config.json> <project> <out_dir>"""
import sys, os, re, csv, json, collections
cfgp, proj, outd = sys.argv[1:4]
CF = json.load(open(cfgp)); C = CF[proj]; base = os.path.dirname(os.path.abspath(cfgp))
P = lambda x: os.path.normpath(os.path.join(base, x))
repo = P(C['repo'])
pref = [(r[2].rstrip('/'), r[1].split(': ', 1)[1]) for r in list(csv.reader(open(P(C['goldstandard']))))[1:] if r[1].startswith('Component: ')]
pref += [(x[0].rstrip('/'), x[1]) for x in C.get('ownership_extra', [])]  # thêm 2026-12-23: ánh xạ bổ sung do agent đặt, ghi rõ trong config
def owner(f):
    f = f.lstrip('./'); b = max(((p, c) for p, c in pref if f == p or f.startswith(p + '/') or (p.endswith('.java') and f == p) or f.startswith(p)), key=lambda x: len(x[0]), default=(None, None))
    return b[1]
is_test = lambda f: '/src/test/' in f or '/test/' in f.split('src/', 1)[-1][:6] or f.startswith(('src/test/', 'src/e2e/'))
# --- quét file Java: package, type khai báo
files = {}
EXTS = tuple('.' + x for x in C.get('languages', ['java']))  # thêm 2026-12-23 cho BigBlueButton: mặc định chỉ Java
for dp, _, fs in os.walk(repo):
    for fn in fs:
        if fn.endswith(EXTS):
            rel = os.path.relpath(os.path.join(dp, fn), repo)
            if re.search(r'(^|/)\.mvn/|(^|/)gradle/wrapper/', rel): continue  # sửa 2026-12-23 (sau kiểm mù G-R2A): bỏ file công cụ build
            files[rel] = open(os.path.join(dp, fn), errors='ignore').read().splitlines()
pkg_of, fqn_comp, pkg_comps, ambiguous = {}, {}, collections.defaultdict(set), set()
for rel, L in files.items():
    pkre = r'\s*package\s+([\w.]+)\s*;' if rel.endswith('.java') else r'\s*package\s+([\w.]+)\s*;?\s*$'
    pk = next((m.group(1) for l in L if (m := re.match(pkre, l))), '')
    pkg_of[rel] = pk; c = owner(rel)
    if not c: continue
    for l in L:
        m = re.match(r'\s*(?:public\s+|protected\s+|private\s+)?(?:abstract\s+|final\s+|static\s+)*(?:class|interface|enum|@interface)\s+(\w+)', l)
        if not m and rel.endswith('.scala'):
            m = re.match(r'\s*(?:(?:private|protected)(?:\[\w+\])?\s+|sealed\s+|final\s+|abstract\s+|case\s+|implicit\s+)*(?:class|object|trait)\s+(\w+)', l)
        if m:
            q = f'{pk}.{m.group(1)}'
            if q in fqn_comp and fqn_comp[q] != c: ambiguous.add(q)  # cùng FQN khai báo ở nhiều component (vd. default package giữa các module)
            fqn_comp[q] = c; pkg_comps[pk].add(c)
for q in ambiguous: fqn_comp.pop(q, None)  # sửa 2026-12-23: không gán FQN mơ hồ cho component nào
same_pkg_types = collections.defaultdict(dict)  # pkg -> {Name: comp}
for q, c in fqn_comp.items(): same_pkg_types[q.rsplit('.', 1)[0]][q.rsplit('.', 1)[1]] = c
chan = [(re.compile(x['regex']), x['target'], x.get('kind', 'channel'), None) for x in C.get('channels', []) if not x.get('on_import')]
chan_imp = [(re.compile(x['regex']), x['target'], x.get('kind', 'channel')) for x in C.get('channels', []) if x.get('on_import')]
# --- ejbconfig (MediaStore): EJB -> component qua file beanName.java; required interface -> EJB cung cấp
cfg_edges = []
if 'ejbconfig' in C:
    X = open(P(C['ejbconfig'])).read().splitlines(); ejb2c, cur, prev = {}, None, ''
    for i, l in enumerate(X, 1):
        if (m := re.search(r'<EJB name="(\w+)">', l)): cur = m.group(1)
        if cur and (m := re.search(r'<beanName>(\w+)</beanName>', l)):
            f = next((r for r in files if r.endswith('/' + m.group(1) + '.java')), None); ejb2c[cur] = owner(f) if f else None
        if '<RequiredInterface>' in prev and (m := re.search(r'<name>(\w+)</name>', l)):
            rname = m.group(1); pm = next((re.search(r'<providingEJBName>(\w+)<', X[j]) for j in range(i, min(i + 4, len(X))) if '<providingEJBName>' in X[j]), None)
            if pm: cfg_edges.append((cur, rname, pm.group(1), i))
        prev = l
    for s_, rname, t_, i in cfg_edges:
        a, b = ejb2c.get(s_), ejb2c.get(t_)
        if a and b and a != b:
            chan.append((re.compile(r'\b' + rname + r'\b'), b, 'ejb_required_iface', a))
comment = lambda l: l.lstrip().startswith(('//', '*', '/*'))
# hits[(A,T)] = list of (file, line, kind, test)
hits = collections.defaultdict(list); hit_lines = collections.defaultdict(set)  # (file,T) -> {line}
unowned_hits = collections.Counter()
def import_entries(rel, l):
    """(FQN, wildcard?) của một dòng import. Java: giữ đúng regex cũ. Scala/Groovy: thêm 2026-12-23."""
    if rel.endswith('.java'):
        m = re.match(r'\s*import\s+(?:static\s+)?([\w.]+?)(\.\*)?\s*;', l)
        return [(m.group(1), bool(m.group(2)))] if m else []
    m = re.match(r'\s*import\s+(?:static\s+)?([\w.]+?)(?:\.(\*|_)|\.\{([^}]*)\})?\s*;?\s*$', l)
    if not m: return []
    base, wild, sel = m.groups()
    if sel:
        parts = [x.split('=>')[0].strip() for x in sel.split(',') if x.strip()]
        return [(base + '.' + x, False) for x in parts if x != '_'] + ([(base, True)] if '_' in parts else [])
    return [(base, bool(wild))]
for rel, L in files.items():
    a = owner(rel); names = {}
    for n, c in same_pkg_types.get(pkg_of[rel], {}).items(): names[n] = c
    for i, l in enumerate(L, 1):
      for q, wild in import_entries(rel, l):
        t = None
        for r, tt, k in chan_imp:
            if r.search(q) and a and a != tt: hits[(a, tt)].append((rel, i, k, is_test(rel))); hit_lines[(rel, tt)].add(i)
        if wild and q in pkg_comps and len(pkg_comps[q]) == 1: t = next(iter(pkg_comps[q]))
        else:
            for k in (q, q.rsplit('.', 1)[0]):  # import static pkg.Type.member
                if k in fqn_comp: t = fqn_comp[k]; names[k.rsplit('.', 1)[1]] = t; break
        if t:
            if a and a != t: hits[(a, t)].append((rel, i, 'import', is_test(rel))); hit_lines[(rel, t)].add(i)
            elif not a: unowned_hits[t] += 1
    rx = re.compile(r'\b(' + '|'.join(map(re.escape, names)) + r')\b') if names else None
    # biến/field khai báo với kiểu của T -> tên biến là marker của T trong file này
    var = {}
    for l in L:
        if comment(l): continue
        for ty, v in re.findall(r'\b([A-Z]\w*)(?:<[^>]*>)?\s+(\w+)\s*[;=,)]', l):
            t = names.get(ty) or next((tt for r, tt, k, only in chan if r.fullmatch(ty) and (only is None or only == a)), None)
            if t and v[0].islower() and len(v) > 2: var[v] = t
    vrx = re.compile(r'\b(' + '|'.join(map(re.escape, var)) + r')\s*\.') if var else None
    for i, l in enumerate(L, 1):
        if comment(l) or l.lstrip().startswith(('import ', 'package ')): continue
        found = set()
        if rx:
            for n in rx.findall(l): found.add((names[n], 'use'))
        if vrx:
            for v in vrx.findall(l): found.add((var[v], 'var_use'))
        for r, t, k, only in chan:
            if r.search(l) and (only is None or only == a): found.add((t, k))
        for t, k in sorted(found):  # sắp xếp để output tất định (set có thứ tự hash ngẫu nhiên)
            if a and a != t: hits[(a, t)].append((rel, i, k, is_test(rel))); hit_lines[(rel, t)].add(i)
            elif not a: unowned_hits[t] += 1
for s_, rname, t_, i in cfg_edges:
    a, b = ejb2c.get(s_), ejb2c.get(t_)
    if a and b and a != b: hits[(a, b)].append((os.path.relpath(P(C['ejbconfig']), repo), i, 'config', False))
# --- nguồn ứng viên
comps = set(json.load(open(P(C['pcm'])))['components']); code_comps = {c for _, c in pref}
src = collections.defaultdict(set); llm_ev = []  # (run, A, T, file, line)
g = json.load(open(P(C['pcm'])))
for e in (g['edges_system'] or g['edges_interface']): src[tuple(e)].add('PCM')
if 'answer_key' in C:
    K = json.load(open(P(C['answer_key'])))[proj]
    for e in list(K['model_edges']) + K['missing_from_model']: src[tuple(e.split('->'))].add('key_cu')
if 'rules' in C:
    RU = json.load(open(P(C['rules'])))
    for x in RU['allowed']: src[tuple(x['edge'].split('->'))].add('SAD_allowed')
    for x in RU['forbidden']: src[tuple(x['edge'].split('->'))].add('SAD_forbidden')
def parse(rawp):
    d = json.load(open(rawp)); m = re.search(r'\{.*\}', d.get('result', ''), re.S)
    return None if d.get('is_error') or not m else json.loads(m.group(0))
for run in C.get('drift_runs', []):
    o = parse(P(run)); tag = 'drift:' + '/'.join(run.split('/')[-2:-1])
    if not o: continue
    for x in [y for y in o.get('model_edges', []) if y.get('verdict') == 'supported'] + o.get('missing_from_model', []):
        a, _, b = [s.strip() for s in x['edge'].partition('->')]; src[(a, b)].add(tag)
        for ev in x.get('evidence') or []: llm_ev.append((tag, a, b, str(ev.get('file', '')), ev.get('line')))
for run in C.get('recovery_runs', []):
    o = parse(P(run)); tag = 'recov:' + run.split('/')[-2]
    if not o: continue
    mp = {}
    for c in o['components']:
        v = collections.Counter(x for x in (owner(str(e.get('file', ''))) for e in c.get('evidence') or []) if x)
        mp[c['name']] = v.most_common(1)[0][0] if v else None
    for e in o['edges']:
        a, b = mp.get(e['source']), mp.get(e['target'])
        if a and b and a != b:
            src[(a, b)].add(tag)
            for ev in e.get('evidence') or []: llm_ev.append((tag, a, b, str(ev.get('file', '')), ev.get('line')))
comp_types = collections.defaultdict(set)
for q, c in fqn_comp.items(): comp_types[c].add(q.rsplit('.', 1)[1])
cfg_lines = collections.defaultdict(set)
for k, H in hits.items():
    for h in H:
        if h[2] == 'config': cfg_lines[k].add((h[0], h[1]))
own_files = collections.defaultdict(list)
for rel in files:
    if owner(rel): own_files[owner(rel)].append(rel)
test_comps = {c for c, fs in own_files.items() if fs and all(is_test(f) for f in fs)}  # component vốn là code test
sinks = set(C.get('sink_components', []))  # quy ước R2 (2026-12-23): kho dữ liệu chỉ nhận mũi tên X -> sink
# --- hợp nhất
rows = []
for k in sorted(set(hits) | set(src)):
    a, b = k; H = hits.get(k, [])
    if a not in comps or b not in comps: continue
    main = [h for h in H if not h[3] or a in test_comps]
    def exc_only(h):
        if h[2] == 'lib_import': return bool(re.search(r'\.\w+Exception\s*;', files.get(h[0], [''])[h[1] - 1]))
        if h[2] not in ('import', 'use'): return False
        l = files.get(h[0], [''])[h[1] - 1]; refs = {n for n in comp_types[b] if re.search(r'\b' + n + r'\b', l)}
        return bool(refs) and all(n.endswith('Exception') for n in refs)
    strong = [h for h in main if not exc_only(h)]
    if a in sinks: st = 'excluded_convention_sink'
    elif strong: st = 'verified'
    elif main: st = 'weak_exception_only'
    elif H: st = 'verified_test_only'
    elif a not in code_comps or b not in code_comps: st = 'no_code_owner'
    else: st = 'no_evidence'
    kinds = collections.Counter(h[2] for h in (main or H))
    rows.append({'edge': f'{a}->{b}', 'status': st, 'kinds': dict(kinds), 'n_hits': len(main or H),
                 'examples': [f'{h[0]}:{h[1]} ({h[2]})' for h in (main or H)[:3]], 'sources': sorted(src.get(k, [])) or ['chi_code_scan']})
os.makedirs(outd, exist_ok=True)
json.dump({'project': proj, 'note': 'Sinh tự động bởi build_gt.py; status verified = có hit tất định trong code main.', 'edges': rows}, open(os.path.join(outd, 'gt_edges.json'), 'w'), indent=1, ensure_ascii=False)
# --- báo cáo
st = collections.Counter(r['status'] for r in rows)
print(f'== {proj}: {len(files)} file java, {len(rows)} ứng viên | {dict(st)} | hit trong file không thuộc component nào: {dict(unowned_hits)}')
for r in rows:
    if r['status'] != 'verified' or r['sources'] == ['chi_code_scan'] or True:
        print(f"  {r['status']:<19}{r['edge']:<45}{str(r['kinds']):<38}{','.join(r['sources'])}")
# kiểm nội dung evidence
agg = collections.defaultdict(lambda: collections.Counter())
bad_ex = collections.defaultdict(list)
for tag, a, b, f, ln in llm_ev:
    f = f.lstrip('./'); A = agg[tag]; A['n'] += 1
    try: ln = int(ln)
    except Exception: ln = 0
    if f not in files and not os.path.isfile(os.path.join(repo, f)): A['sai_vi_tri'] += 1; continue
    nl = len(files[f]) if f in files else len(open(os.path.join(repo, f), errors='ignore').read().splitlines())
    if not 1 <= ln <= nl: A['sai_vi_tri'] += 1; continue
    o = owner(f)
    near = any(abs(ln - x) <= 3 for x in hit_lines.get((f, b), ()))
    if any(cf == f and abs(ln - cl) <= 3 for cf, cl in cfg_lines.get((a, b), ())): o, near = a, True  # trích đúng chỗ nối trong config
    if o == a and near: A['dung_noi_dung'] += 1
    elif o == a: A['dung_chu_the_khong_marker'] += 1; bad_ex[tag].append(f'{a}->{b} @ {f.split("/")[-1]}:{ln}')
    else: A['sai_chu_the'] += 1; bad_ex[tag].append(f'{a}->{b} @ {f.split("/")[-1]}:{ln} (thuộc {o})')
print('  -- kiểm nội dung evidence LLM (vị trí đúng chưa đủ):')
for tag in sorted(agg):
    A = agg[tag]; print(f"  {tag:<16} n={A['n']:<3} đúng_nội_dung={A['dung_noi_dung']:<3} đúng_chủ_thể_không_marker={A['dung_chu_the_khong_marker']:<3} sai_chủ_thể={A['sai_chu_the']:<3} sai_vị_trí={A['sai_vi_tri']}  vd: {bad_ex[tag][:2]}")
# --- chấm lại: tập mũi tên mỗi nguồn so với GT verified (P/R có hướng)
G = {tuple(r['edge'].split('->')) for r in rows if r['status'] == 'verified'}
print(f'  -- P/R so với GT verified ({len(G)} mũi tên):')
by = collections.defaultdict(set)
for k, ss in src.items():
    if k[0] in comps and k[1] in comps:
        for s_ in ss: by[s_].add(k)
for s_ in sorted(by):
    if s_ in ('key_cu', 'SAD_allowed', 'SAD_forbidden'): continue
    if not G: continue
    p = by[s_]; tp = len(p & G)
    print(f"  {s_:<16} P={tp/len(p):.2f} R={tp/len(G):.2f} (TP {tp}, FP {len(p-G)}, FN {len(G-p)})  FP: {sorted('->'.join(x) for x in p-G)[:4]}")
# --- đối chiếu quy tắc SAD (nếu có)
if 'rules' in C:
    st_of = {r['edge']: r for r in rows}
    print('  -- quy tắc SAD:')
    for x in RU['forbidden'] + RU['allowed']:
        r = st_of.get(x['edge'], {'status': 'khong_co_hit', 'n_hits': 0, 'examples': []}); bad = x in RU['forbidden'] and r['status'] == 'verified'
        print(f"  {'VI PHẠM' if bad else ('cấm' if x in RU['forbidden'] else 'cho phép'):<9}{x['edge']:<22}{r['status']:<20}hits={r['n_hits']:<5}{r['examples'][:1]}")
