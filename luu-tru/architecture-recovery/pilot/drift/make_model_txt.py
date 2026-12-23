"""Tạo mô tả mô hình kiến trúc (từ PCM) để đưa cho LLM: component + thư mục code (gold standard SAM->code) + mũi tên.
Dùng: python3 -I make_model_txt.py <gt_pcm.json> <gs.csv> <system|interface>"""
import sys, json, csv, collections
gt, gs, kind = sys.argv[1:4]; g = json.load(open(gt)); rows = list(csv.reader(open(gs)))[1:]
loc = collections.defaultdict(list)
for r in rows:
    if r[1].startswith('Component: '): loc[r[1].split(': ', 1)[1]].append(r[2])
print('ARCHITECTURE MODEL (components and their code locations):')
for c in g['components']: print(f'- {c}: ' + (', '.join(loc[c]) if loc[c] else '(no code location given)'))
print('\nMODEL EDGES (A -> B means A requires an interface provided by B):')
for a, b in g['edges_system' if kind == 'system' else 'edges_interface']: print(f'- {a} -> {b}')
