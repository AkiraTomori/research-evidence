"""Audit microSecEnD: đếm node/edge trong DFD và chất lượng traceability.
Dùng: python3 -I audit_microsecend.py <thư mục dataset>"""
import json, re, sys, os, collections
root = sys.argv[1]
idx = json.load(open(os.path.join(root, 'dataset.json')))
SHA = re.compile(r'/blob/[0-9a-f]{40}/')
rows = []; tot = collections.Counter()
for app in sorted(idx):
    d = os.path.join(root, app)
    dfd = json.load(open(os.path.join(d, app + '.json')))
    raw = open(os.path.join(d, app + '_traceability.json')).read()
    try:
        tr = json.loads(raw); malformed = 0
    except json.JSONDecodeError:
        tr = json.loads(re.sub(r',(\s*[}\]])', r'\1', raw)); malformed = 1
        tot['file_json_loi'] += 1
    n_nodes = len(dfd.get('services', [])) + len(dfd.get('external_entities', []))
    n_edges = len(dfd.get('information_flows', []))
    c = collections.Counter()
    for kind in ('nodes', 'edges'):
        for name, e in tr.get(kind, {}).items():
            items = [e] + list(e.get('sub_items', {}).values())
            for i, it in enumerate(items):
                f = str(it.get('file', '')); ln = str(it.get('line', ''))
                lvl = kind if i == 0 else kind + '_sub'
                c[lvl] += 1
                if f == 'heuristic': c[lvl + '_heuristic'] += 1
                elif not f.startswith('http'): c[lvl + '_khac'] += 1
                else:
                    if SHA.search(f): c[lvl + '_sha'] += 1
                    else: c[lvl + '_branch'] += 1
                    if ln in ('0', ''): c[lvl + '_line0'] += 1
    rows.append((app, n_nodes, n_edges, c['nodes'], c['edges'], c['edges_sha'], c['edges_branch'], c['edges_line0'] + c['nodes_line0'] + c['nodes_sub_line0'], c['nodes_sub_heuristic'], malformed))
    tot.update(c); tot['dfd_nodes'] += n_nodes; tot['dfd_edges'] += n_edges
print('app | dfd_nodes | dfd_edges | trace_nodes | trace_edges | edge_sha | edge_branch | line0 | sub_heuristic | json_loi')
for r in rows: print(' | '.join(map(str, r)))
print('TONG', dict(tot))
