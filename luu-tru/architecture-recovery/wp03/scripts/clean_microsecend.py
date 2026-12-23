"""Làm sạch GT microSecEnD và chuyển sang quy ước mũi tên của đề tài (A->B = A gọi/phụ thuộc B). 2026-12-23.
Dùng: python3 -I clean_microsecend.py <dataset_dir> <trace_validation.tsv> <out_dir>

Luật ghi ra trước khi chạy (agent đặt, chưa có người duyệt):
 L1 chuẩn hóa tên: lower, '-' -> '_', strip.
 L2 sửa chính tả: tên trong trace không có trong tập node DFD -> difflib close match (cutoff 0.8) với node DFD; ghi lại mỗi lần sửa.
 L3 bỏ cạnh tự trỏ.
 L4 tập cạnh = DFD ∪ trace (ghi nguồn). Cặp A-B và B-A gộp thành một cặp không hướng trước khi định chiều.
 L5 định chiều theo vai trò (stereotype), bên cấp thấp hơn là bên gọi:
    cấp 0 user; cấp 1 gateway / entrypoint / web_server / monitoring_dashboard / monitoring_server / administration_server
    (dashboard, turbine, admin kéo dữ liệu từ service); cấp 2 service còn lại; cấp 3 hạ tầng bị gọi: database, external_database,
    in_memory_data_store, configuration_server, service_discovery, message_broker, logging_server, tracing_server,
    search_engine, mail_server, authorization_server, authentication_server, token_server, github_repository, external_website.
    Cạnh tới message_broker: cả producer và consumer đều -> broker.
 L6 hai đầu cùng cấp: bên gọi là bên sở hữu file trace của cạnh (file nằm dưới thư mục của node, lấy từ trace node).
    Không xác định được, hoặc hai node có cùng thư mục dài nhất -> 'ambiguous', giữ chiều DFD.
"""
import collections, difflib, json, os, re, sys

ds, tsv, out = sys.argv[1:4]
os.makedirs(out, exist_ok=True)
norm = lambda x: str(x).strip().lower().replace('-', '_')
def load(p):
    raw = open(p).read()
    try: return json.loads(raw)
    except json.JSONDecodeError: return json.loads(re.sub(r',(\s*[}\]])', r'\1', raw))
LV1 = {'gateway', 'entrypoint', 'web_server', 'monitoring_dashboard', 'monitoring_server', 'administration_server'}
LV3 = {'configuration_server', 'service_discovery', 'message_broker', 'logging_server', 'tracing_server',
       'authorization_server', 'authentication_server', 'token_server'}
LV4 = {'database', 'external_database', 'in_memory_data_store', 'search_engine', 'mail_server', 'github_repository', 'external_website'}
def level(st):
    st = set(st)
    if 'user_stereotype' in st: return 0
    if st & LV4: return 4
    if st & LV3: return 3
    if st & LV1: return 1
    return 2
URL = re.compile(r'https://github\.com/[^/]+/[^/]+/blob/[^/]+/(.+?)(?:#L\d+)?$')
def path_of(u):
    m = URL.match(str(u)); p = m.group(1) if m else ''
    return re.sub(r'^(master|main)/', '', p)
# file trace cạnh đã giải ở commit snapshot (WP02)
val = {}
for ln in open(tsv).read().splitlines()[1:]:
    p = ln.split('\t')
    if len(p) >= 4 and p[2] == 'ok': val[(p[0], p[1])] = p[3]
tot = collections.Counter(); summary = []
for app in sorted(load(os.path.join(ds, 'dataset.json'))):
    d = load(os.path.join(ds, app, app + '.json')); t = load(os.path.join(ds, app, app + '_traceability.json'))
    nodes = {norm(s['name']): s['stereotypes'] for s in d['services'] + d.get('external_entities', [])}
    log = []
    def fix(n):
        n0 = norm(n)
        if n0 in nodes: return n0
        m = difflib.get_close_matches(n0, list(nodes), 1, 0.8)
        if m: log.append(f'L2 sửa tên trace {n!r} -> {m[0]!r}'); return m[0]
        log.append(f'L2 tên trace {n!r} không khớp node nào: bỏ cạnh'); return None
    # thư mục của mỗi node (L6)
    ndir = {}
    for n, v in t.get('nodes', {}).items():
        p = path_of(v.get('file', '') if isinstance(v, dict) else '')
        k = norm(n) if norm(n) in nodes else None
        if k and '/src/' in p: ndir[k] = p.split('/src/')[0] + '/'
        elif k and '/' in p: ndir[k] = p.rsplit('/', 1)[0] + '/'
    pairs = collections.defaultdict(lambda: {'dfd': set(), 'trace': set(), 'files': set(), 'flow_st': set()})
    for f in d['information_flows']:
        a, b = norm(f['sender']), norm(f['receiver'])
        if a == b: log.append(f'L3 bỏ cạnh tự trỏ DFD {a}'); continue
        P = pairs[frozenset((a, b))]; P['dfd'].add((a, b)); P['flow_st'].update(f['stereotypes'])
    for k, v in t['edges'].items():
        a, _, b = k.partition(' -> '); a, b = fix(a), fix(b)
        if not a or not b: continue
        if a == b: log.append(f'L3 bỏ cạnh tự trỏ trace {k}'); continue
        P = pairs[frozenset((a, b))]; P['trace'].add((a, b))
        fp = val.get((app, k)) or path_of(v.get('file', ''))
        if fp: P['files'].add(fp)
    edges = []
    for key, P in sorted(pairs.items(), key=lambda x: sorted(x[0])):
        a, b = sorted(key); la, lb = level(nodes.get(a, [])), level(nodes.get(b, []))
        orig = sorted(P['dfd'] | P['trace'])
        if la != lb:
            call = (a, b) if la < lb else (b, a); rule = 'L5'
        else:
            own = set()
            for fp in P['files']:
                cand = [(len(dv), n) for n, dv in ndir.items() if n in key and fp.startswith(dv)]
                if cand:
                    m = max(cand)[0]; best = {n for l, n in cand if l == m}
                    if len(best) == 1: own.add(best.pop())
                    else: own.add(None); own.add('__tie__')
            if len(own) == 1 and None not in own:
                c = own.pop(); call = (c, b if c == a else a); rule = 'L6'
            else:
                call = orig[0]; rule = 'ambiguous'
        both = len(orig) == 2
        flip = 'both_dirs' if both else ('kept' if call in orig else 'flipped')
        tot[rule] += 1; tot[flip] += 1; tot['src_' + '+'.join(k for k in ('dfd', 'trace') if P[k])] += 1
        edges.append({'edge': f'{call[0]}->{call[1]}', 'rule': rule, 'vs_original': flip, 'original': [f'{x}->{y}' for x, y in orig],
                      'sources': [k for k in ('dfd', 'trace') if P[k]], 'flow_stereotypes': sorted(P['flow_st']),
                      'trace_files': sorted(P['files'])})
    res = {'app': app, 'nodes': {n: {'level': level(s), 'stereotypes': s} for n, s in sorted(nodes.items())},
           'edges': edges, 'changelog': log, 'rules': __doc__.strip().split('\n', 3)[3]}
    json.dump(res, open(os.path.join(out, app + '.json'), 'w'), indent=1, ensure_ascii=False)
    c = collections.Counter(e['vs_original'] for e in edges); r = collections.Counter(e['rule'] for e in edges)
    summary.append((app, len(nodes), len(edges), dict(c), dict(r), len(log)))
    tot['nodes'] += len(nodes); tot['edges'] += len(edges); tot['fixes'] += len(log)
with open(os.path.join(out, 'summary.txt'), 'w') as fo:
    for s in summary: print(*s, sep=' | ', file=fo)
    print('TONG', dict(tot), file=fo)
print(open(os.path.join(out, 'summary.txt')).read())
