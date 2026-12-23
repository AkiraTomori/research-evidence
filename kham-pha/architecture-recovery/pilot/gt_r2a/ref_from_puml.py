#!/usr/bin/env python3
"""Tách mũi tên từ sơ đồ tham chiếu G-R2A (ad.puml) thành file dạng PCM cho build_gt.py.
- Node = alias. A --> B, A ..> B: cạnh A->B; A <-- B: B->A; A <--> B: hai cạnh. Bỏ nhãn.
- Nâng cạnh (lifting): node không có ánh xạ code nhưng nằm trong package có ánh xạ -> dùng package đó.
- Cạnh tự trỏ sau khi nâng thì bỏ.
Dùng: ref_from_puml.py <ad.puml> <mapping.csv> <out.json>
"""
import csv, json, re, sys
puml, mapf, out = sys.argv[1:4]
rows = list(csv.reader(open(mapf)))[1:]
mapped = {r[1].split(': ', 1)[1] for r in rows if r[1].startswith('Component: ')}
alias = dict(r[1].split(': ', 1)[1].split('=') for r in rows if r[1].startswith('Alias: '))  # node trùng code -> node chính
parent, stack, nodes = {}, [], []
for l in open(puml):
    s = l.strip()
    m = re.match(r'(package|rectangle|component|node|database|file|queue|actor|folder|frame|cloud)\s+"[^"]*"\s+as\s+(\w+)', s)
    if m:
        a = m.group(2); nodes.append(a)
        if stack: parent[a] = stack[-1]
        if s.endswith('{'): stack.append(a)
        continue
    if s.startswith('}') and stack: stack.pop()
raw = []
for l in open(puml):
    m = re.match(r'\s*(\w+)\s+(<-+>|<\.+>|-+>|\.+>|<-+|<\.+)\s+(\w+)', l)
    if not m: continue
    a, ar, b = m.groups(); a, b = alias.get(a, a), alias.get(b, b)
    if ar.startswith('<') and ar.endswith('>'): raw += [(a, b), (b, a)]
    elif ar.startswith('<'): raw.append((b, a))
    else: raw.append((a, b))
def lift(x):
    while x not in mapped and x in parent: x = parent[x]
    return x
edges, log = [], []
for a, b in raw:
    la, lb = lift(a), lift(b)
    log.append({'ref': f'{a}->{b}', 'lifted': f'{la}->{lb}'})
    if la != lb and [la, lb] not in edges: edges.append([la, lb])
json.dump({'components': sorted(set(nodes)), 'edges_system': edges, 'edges_interface': [], 'ref_edges_raw': log,
           'mapped_nodes': sorted(mapped), 'aliases': alias}, open(out, 'w'), indent=1)
print(f'{out}: nodes={len(nodes)} raw_edges={len(raw)} lifted_edges={len(edges)} mapped={len(mapped)}')
