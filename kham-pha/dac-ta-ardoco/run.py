"""Pilot đặc tả <-> code. Dùng: python3 -I run.py <verify|extract> <mediastore|teastore> <lượt> <scratch>"""
import json, os, sys, csv, collections, tempfile
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'mvp-nho'))
import archcheck as M
A = '/Users/thaiminhhuy/docs/Research/artifacts'
CFG = {'mediastore': ('ardoco_code/MediaStore3', 'ardoco_benchmark/mediastore/goldstandards/goldstandard_sam_2016-code_2016.csv', 'ardoco_benchmark/mediastore/text_2016/mediastore.txt'),
       'teastore': ('ardoco_code/TeaStore', 'ardoco_benchmark/teastore/goldstandards/goldstandard_sam_2020-code_2022.csv', 'ardoco_benchmark/teastore/text_2020/teastore.txt')}
mode, proj, rnd, scratch = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
repo, gs, sad = (os.path.join(A, x) for x in CFG[proj])
dirs = collections.defaultdict(set)
for r in csv.DictReader(open(gs)):
    if r['ae_name'].startswith('Component: '):
        for c in r['ce_ids'].split():
            if '/test/' in c or not (c.endswith('/') or c.endswith('.java')): continue
            dirs[r['ae_name'][11:]].add(c if c.endswith('/') else os.path.dirname(c) + '/')
out = os.path.join(H, 'runs', f'{mode}-{proj}-r{rnd}'); os.makedirs(out, exist_ok=True)
if mode == 'verify':
    claims = [c['edge'] for c in json.load(open(os.path.join(H, 'claims_tay.json')))[proj]['claims']]
    names = sorted({n for e in claims for n in e.split('->')})
    diag = {'components': {n: {'directories': sorted(dirs[n]) or ['(no code in this repository)']} for n in names}, 'edges': claims}
    prompt = open(os.path.join(H, '..', 'mvp-nho', 'prompt_verify.txt')).read() + '\n' + json.dumps(diag, indent=1)
    obj, cost, sec, raw = M.claude(prompt, repo, 'sonnet', scratch)
else:
    lines = open(sad).read().splitlines()
    prompt = open(os.path.join(H, 'prompt_extract.txt')).read() + ', '.join(sorted(dirs)) + '\n\nText:\n' + '\n'.join(f'{i}: {l}' for i, l in enumerate(lines, 1))
    empty = tempfile.mkdtemp(dir=scratch)
    obj, cost, sec, raw = M.claude(prompt, empty, 'sonnet', scratch)
json.dump(raw, open(os.path.join(out, 'raw.json'), 'w')); json.dump(obj, open(os.path.join(out, 'result.json'), 'w'), indent=1)
print(mode, proj, rnd, f'${cost:.2f}', len(obj.get('edges', obj.get('claims', []))))
