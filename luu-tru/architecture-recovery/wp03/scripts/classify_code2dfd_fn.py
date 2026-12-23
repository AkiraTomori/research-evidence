"""Phân loại cạnh Code2DFD bỏ sót (FN) so với GT microSecEnD gốc (DFD ∪ trace, cùng chiều DFD như Code2DFD). 2026-12-23.
Dùng: python3 -I classify_code2dfd_fn.py <dataset_dir> <wp02/bang-chung> <out_dir>

Tầng 1 (cấu trúc): endpoint_missing (Code2DFD không có node đầu/cuối) > reverse_only (có chiều ngược) > nodes_present.
Tầng 2 (loại bằng chứng, regex trên dòng trace đã giải ở commit snapshot, theo thứ tự ưu tiên):
  implicit (trace không phải URL) | trace_file_missing | trace_line_bad (dòng rỗng/vượt file; span vượt dòng vẫn xét nội dung) | messaging | http_call |
  annotation | build_dep | config_addr | docker | other.
Tầng 3 (nguyên nhân, gán theo thứ tự, thêm sau khi xem tầng 1-2):
  C1 bằng chứng ngoài repo: trace trỏ file không có ở snapshot, tên '<x>.yml' không nằm dưới src/ (repo Spring Cloud Config riêng);
  C2 GT không có bằng chứng: không có trace hoặc trace 'implicit'; C3 trace trỏ file khác không tồn tại / dòng hỏng;
  C4 Code2DFD thiếu node đầu/cuối; C5 Code2DFD có chiều ngược; C6 đủ node, bằng chứng trong repo -> chia theo loại bằng chứng.
Thêm vai trò hai đầu (cấp như clean_microsecend.py) để xem FN dồn vào loại cạnh nào.
"""
import ast, collections, glob, json, os, re, sys

ds, bc, out = sys.argv[1:4]
os.makedirs(out, exist_ok=True)
norm = lambda x: str(x).strip().lower().replace('-', '_')
def load(p):
    raw = open(p).read()
    try: return json.loads(raw)
    except json.JSONDecodeError: return json.loads(re.sub(r',(\s*[}\]])', r'\1', raw))
idx = load(os.path.join(ds, 'dataset.json')); slug2app = {idx[a]['slug'].lower(): a for a in idx}
trace = {}  # (app, edge raw) -> (status, file, content)
for ln in open(os.path.join(bc, 'microsecend-edge-trace-validation.tsv')).read().splitlines()[1:]:
    p = ln.split('\t') + [''] * 6; trace[(p[0], p[1])] = (p[2], p[3], p[5])
KINDS = [('messaging', r'kafka|rabbit|amqp|StreamListener|@KafkaListener|spring-cloud-stream|\bbus\b'),
         ('http_call', r'restTemplate|RestTemplate|WebClient|getForObject|getForEntity|postForObject|exchange\(|https?://[\w-]+/\w|@FeignClient|feign'),
         ('annotation', r'^\s*@|import org\.springframework'),
         ('build_dep', r'<artifactId>|<groupId>|compile[ (]|implementation[ (]'),
         ('config_addr', r'uri:|url:|defaultZone|host:|https?://|servers?:|address|:\d{4}'),
         ('docker', r'links:|depends_on|image:|^\s*-\s*[\w-]+:?\s*$')]
def kind(st, content):
    if st == 'khong_phai_url': return 'implicit'
    if st == 'file_khong_ton_tai': return 'trace_file_missing'
    if st not in ('ok', 'span_vuot_dong'): return 'trace_line_bad'
    for k, rx in KINDS:
        if re.search(rx, content): return k
    return 'other'
def role(stl):
    s = set(stl)
    for k in ('user_stereotype', 'database', 'external_database', 'configuration_server', 'service_discovery', 'message_broker',
              'gateway', 'authorization_server', 'monitoring_dashboard', 'monitoring_server', 'logging_server', 'tracing_server',
              'github_repository'):
        if k in s: return k
    return 'service'
def pred_current(name, sha):
    f = glob.glob(os.path.join(bc, 'code2dfd-output', sha, '*_json_architecture.json'))
    if not f: return None
    d = json.load(open(f[0]))
    return ({norm(s['name']) for s in d.get('microservices', []) + d.get('external_components', [])},
            {(norm(x['sender']), norm(x['receiver'])) for x in d.get('information_flows', [])})
def pred_v2023(name, sha):
    p = os.path.join(bc, 'code2dfd-v2023-output', name + '.txt')
    if not os.path.exists(p): return None
    N, E, sec = set(), set(), None
    for l in open(p):
        if l.strip().endswith(':') and not l.startswith('{'): sec = l.strip(); continue
        if l.startswith('{'):
            d = ast.literal_eval(l.strip())
            if sec == 'Information Flows:': E.add((norm(d['sender']), norm(d['receiver'])))
            elif 'name' in d or 'servicename' in d: N.add(norm(d.get('name') or d['servicename']))
    return N, E
rows = []
for ver, fn in (('current', pred_current), ('v2023', pred_v2023)):
    for ln in open(os.path.join(bc, 'microsecend-apps-sha.txt')):
        slug, _, snap, _ = ln.split(); sha = snap.split('=')[1][:7]; name = slug.replace('/', '_')
        app = slug2app[slug.lower()]; P = fn(name, sha)
        if P is None: print('thiếu output', ver, app); continue
        pn, pe = P
        gt = load(os.path.join(ds, app, app + '.json')); tr = load(os.path.join(ds, app, app + '_traceability.json'))
        st = {norm(s['name']): s['stereotypes'] for s in gt['services'] + gt.get('external_entities', [])}
        ge = {(norm(f['sender']), norm(f['receiver'])) for f in gt['information_flows']}
        raw = {tuple(norm(x) for x in k.split(' -> ', 1)): k for k in tr['edges']}
        ge |= set(raw)
        for a, b in sorted(ge - pe):
            s1 = 'endpoint_missing' if a not in pn or b not in pn else ('reverse_only' if (b, a) in pe else 'nodes_present')
            t = trace.get((app, raw.get((a, b), '')), ('no_trace', '', ''))
            k = kind(*t[::2]) if t[0] != 'no_trace' else 'no_trace'
            fp = t[1] or ''
            if k == 'trace_file_missing' and fp.endswith('.yml') and '/src/' not in fp: cause = 'C1_ngoai_repo_config'
            elif k in ('no_trace', 'implicit'): cause = 'C2_gt_khong_bang_chung'
            elif k in ('trace_file_missing', 'trace_line_bad'): cause = 'C3_trace_hong'
            elif s1 == 'endpoint_missing': cause = 'C4_thieu_node'
            elif s1 == 'reverse_only': cause = 'C5_chieu_nguoc'
            else: cause = 'C6_trong_repo:' + k
            rows.append({'ver': ver, 'cause': cause, 'app': app, 'edge': f'{a}->{b}', 'struct': s1, 'evidence': k,
                         'roles': f'{role(st.get(a, []))}->{role(st.get(b, []))}', 'trace_file': t[1], 'trace_line': t[2][:120]})
json.dump(rows, open(os.path.join(out, 'code2dfd_fn.json'), 'w'), indent=1, ensure_ascii=False)
with open(os.path.join(out, 'code2dfd_fn_summary.txt'), 'w') as fo:
    for ver in ('current', 'v2023'):
        R = [r for r in rows if r['ver'] == ver]
        print(f'== {ver}: {len(R)} FN', file=fo)
        print('  NGUYÊN NHÂN:', sorted(collections.Counter(r['cause'] for r in R).items()), file=fo)
        print('  cấu trúc:', collections.Counter(r['struct'] for r in R).most_common(), file=fo)
        print('  bằng chứng:', collections.Counter(r['evidence'] for r in R).most_common(), file=fo)
        print('  cấu trúc x bằng chứng:', collections.Counter((r['struct'], r['evidence']) for r in R).most_common(12), file=fo)
        print('  vai trò:', collections.Counter(r['roles'] for r in R).most_common(12), file=fo)
        print('  theo app:', collections.Counter(r['app'] for r in R).most_common(), file=fo)
    a = {(r['app'], r['edge']) for r in rows if r['ver'] == 'current'}; b = {(r['app'], r['edge']) for r in rows if r['ver'] == 'v2023'}
    print(f'== giao: {len(a & b)} | chỉ current: {len(a - b)} | chỉ v2023: {len(b - a)}', file=fo)
print(open(os.path.join(out, 'code2dfd_fn_summary.txt')).read())
