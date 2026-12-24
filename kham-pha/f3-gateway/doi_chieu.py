"""F3 bước 3: đối chiếu nhãn bộ quét gateway (quet_gateway.json) với đáp án microSecEnD và với kết luận V0 trong các lần chạy F3 đã có.
Không gọi LLM. Nguồn lần chạy:
  dev : bang-chung-ngoai-repo/runs + di-sau-f3-f5/runs/f3 (nocfg, cfg), chan-f3-f5/runs/f3u (unk)
  test: tap-test-f3/runs (nocfg, cfg, unk)
Với mỗi cạnh gateway->service CÓ trong sơ đồ: nhãn bộ quét, nhãn đáp án (app/cfg = có trong GT; fake = không), tỉ lệ V0 nói có.
Bỏ node 'user' (ánh xạ trùng thư mục, như các thí nghiệm trước).
Dùng: python3 -I doi_chieu.py"""
import os, re, json, glob, collections
KP = '/Users/thaiminhhuy/docs/Research/kham-pha'; H = os.path.dirname(os.path.abspath(__file__))
Q = json.load(open(f'{H}/quet_gateway.json')); scan = {}
for v in Q.values():
    for e, c in v['edges'].items(): scan[(v['app'].lower(), e)] = c
has = lambda v: v in ('supported', 'conditional')
SETS = {'dev': (json.load(open(f'{KP}/bang-chung-ngoai-repo/labels.json')),
                {'nocfg': glob.glob(f'{KP}/bang-chung-ngoai-repo/runs/nocfg-*') + glob.glob(f'{KP}/di-sau-f3-f5/runs/f3/nocfg-*'),
                 'cfg': glob.glob(f'{KP}/bang-chung-ngoai-repo/runs/cfg-*') + glob.glob(f'{KP}/di-sau-f3-f5/runs/f3/cfg-*'),
                 'unk': glob.glob(f'{KP}/chan-f3-f5/runs/f3u/*')}),
        'test': (json.load(open(f'{KP}/tap-test-f3/labels.json')),
                 {c: glob.glob(f'{KP}/tap-test-f3/runs/{c}-*') for c in ('nocfg', 'cfg', 'unk')})}
rows = collections.defaultdict(lambda: collections.defaultdict(collections.Counter)); summ = collections.defaultdict(collections.Counter)
for tag, (L, conds) in SETS.items():
    for cond, ps in conds.items():
        for p in ps:
            b = re.sub(r'-r\d+$', '', os.path.basename(p)); app = re.sub(r'^(nocfg|cfg|unk)-', '', b)
            t = json.load(open(p + '/raw.json')).get('result', '')
            try: V = {x['edge'].replace(' ', ''): x['verdict'] for x in json.loads(t[t.find('{'):t.rfind('}') + 1]).get('edges', [])}
            except Exception: continue
            for e, g in L[app].items():
                c = scan.get((app.lower(), e))
                if c is None or 'user' in e.split('->'): continue
                v = V.get(e, 'missing'); rows[(tag, app, e, c, g)][cond][v] += 1
                summ[(tag, cond, c, 'GT' if g != 'fake' else 'fake')]['yes' if has(v) else ('unknown' if v == 'unknown' else 'no')] += 1
print('Từng cạnh gateway có trong sơ đồ (tỉ lệ V0 nói có theo điều kiện):')
for (tag, app, e, c, g), cd in sorted(rows.items()):
    f = lambda cond: (f"{sum(n for v, n in cd[cond].items() if has(v))}/{sum(cd[cond].values())}" + (f" unk{cd[cond]['unknown']}" if cd[cond]['unknown'] else '')) if cd[cond] else '-'
    print(f"  {tag:4} {app[:24]:24} {e:42} quét={c:9} GT={g:4} | nocfg {f('nocfg'):8} cfg {f('cfg'):8} unk {f('unk')}")
print('\nGộp theo nhãn bộ quét:')
for k in sorted(summ): print(' ', k, dict(summ[k]))
