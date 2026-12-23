"""Kiểm tất định phần HTML5 (JS/TS, Meteor) của BigBlueButton. 2026-12-23.

KHÔNG kiểm mù: agent đã biết PCM có 2 cạnh HTML5 (HTML5 Client->HTML5 Server, HTML5 Server->Redis PubSub).
Luật ghi ra trước khi chạy:
 R-JS1 sở hữu (quy ước thư mục của Meteor, gold standard ArDoCo gán Client và Server cùng thư mục):
   file trong bigbluebutton-html5/ có đoạn thư mục 'server' -> HTML5 Server;
   có đoạn 'client' hoặc 'ui' -> HTML5 Client; còn lại (collection dùng chung, utils) -> không gán.
 R-JS2 X -> Redis PubSub: file của X import gói npm 'redis' VÀ trong file có createClient và subscribe/publish.
   Nếu file gọi lệnh lưu trữ (get/set/hget/hset/hgetall/del) thì ghi thêm X -> Redis DB.
 R-JS3 HTML5 Client -> HTML5 Server: file Client gọi makeCall/Meteor.call('ten') hoặc Meteor.subscribe('ten')
   và 'ten' được khai báo trong file Server qua Meteor.methods({...}) hoặc Meteor.publish('ten').
   Chiều ngược (Server -> Client) theo cùng luật: file Server gọi tên do file Client khai báo.
 R-JS4 import chéo: file của A import (đường dẫn tương đối hoặc '/imports/...') một file của B -> A -> B.
 Không có luật cho WebRTC-SFU/kurento/FreeSWITCH (không có code trong repo; URL nằm trong settings): chỉ liệt kê marker.
"""
import collections, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '../../../../artifacts/ardoco_code/bigbluebutton'))
APP = 'bigbluebutton-html5'
OUT = os.path.join(HERE, 'out/bigbluebutton')
EXT = ('.js', '.jsx', '.ts', '.tsx')


def owner(rel):
    parts = rel.split('/')[1:-1]
    if 'server' in parts: return 'HTML5 Server'
    if 'client' in parts or 'ui' in parts: return 'HTML5 Client'
    return None


files = {}
for d, ds, fs in os.walk(os.path.join(ROOT, APP)):
    ds[:] = sorted(x for x in ds if x not in ('node_modules', 'tests', '.meteor'))
    for f in sorted(fs):
        if f.endswith(EXT) and '.test.' not in f:
            p = os.path.join(d, f); files[os.path.relpath(p, ROOT)] = open(p, errors='ignore').read().splitlines()

hits = collections.defaultdict(list)  # (a,b) -> [(file, line, kind)]
# R-JS2
for rel, L in files.items():
    a = owner(rel); txt = '\n'.join(L)
    if not a: continue
    imp = [i for i, l in enumerate(L, 1) if re.search(r"""(from\s+|require\()\s*['"]redis['"]""", l)]
    if imp and 'createClient' in txt and re.search(r'\.(p?subscribe|publish)\(', txt):
        hits[(a, 'Redis PubSub')] += [(rel, i, 'npm_redis') for i in imp]
        st = [i for i, l in enumerate(L, 1) if re.search(r'\.(get|set|hget|hset|hgetall|del)\(', l) and 'Prometheus' not in l]
        if st: hits[(a, 'Redis DB')] += [(rel, i, 'redis_store_cmd') for i in st]
# R-JS3: khai báo
decl = collections.defaultdict(set)  # ten -> {owner}
for rel, L in files.items():
    o = owner(rel)
    if not o: continue
    txt = '\n'.join(L)
    for m in re.finditer(r'Meteor\.methods\(\{(.*?)\}\)', txt, re.S):
        for n in re.findall(r'^\s*([A-Za-z_]\w*)\s*[,:(]', m.group(1), re.M): decl[n].add(o)
    for n in re.findall(r"""Meteor\.publish\(\s*['"]([\w-]+)['"]""", txt): decl[n].add(o)
calls = collections.Counter()
for rel, L in files.items():
    a = owner(rel)
    if not a: continue
    for i, l in enumerate(L, 1):
        for n in re.findall(r"""(?:makeCall|Meteor\.call|Meteor\.callAsync|Meteor\.subscribe)\(\s*['"]([\w-]+)['"]""", l):
            calls[n] += 1
            for b in decl.get(n, ()):
                if b != a: hits[(a, b)].append((rel, i, 'meteor_rpc'))
# R-JS4
for rel, L in files.items():
    a = owner(rel)
    if not a: continue
    for i, l in enumerate(L, 1):
        m = re.search(r"""(?:from\s+|import\s+|require\()\s*['"]([./][^'"]+)['"]""", l)
        if not m: continue
        s = m.group(1)
        base = os.path.join(APP, s.lstrip('/')) if s.startswith('/') else os.path.normpath(os.path.join(os.path.dirname(rel), s))
        tgt = next((c for c in [base] + [base + e for e in EXT] + [base + '/index' + e for e in EXT] if c in files), None)
        if tgt and owner(tgt) and owner(tgt) != a: hits[(a, owner(tgt))].append((rel, i, 'import'))
markers = collections.Counter()
for rel, L in files.items():
    for l in L:
        for k in ('bbb-webrtc-sfu', 'kurento', 'sip.js', 'verto'):
            if k in l.lower(): markers[(owner(rel), k)] += 1
rows = [{'edge': f'{a}->{b}', 'status': 'verified', 'kinds': dict(collections.Counter(h[2] for h in H)), 'n_hits': len(H),
         'examples': [f'{h[0]}:{h[1]} ({h[2]})' for h in sorted(H)[:3]]} for (a, b), H in sorted(hits.items())]
unresolved = sorted(n for n in calls if n not in decl)
res = {'note': __doc__.strip().splitlines()[0], 'n_files': len(files),
       'owned': dict(collections.Counter(owner(r) for r in files)), 'edges': rows,
       'rpc_names_called': len(calls), 'rpc_names_unresolved': unresolved,
       'markers_no_rule': {f'{o}|{k}': v for (o, k), v in sorted(markers.items(), key=str)}}
json.dump(res, open(os.path.join(OUT, 'js_html5.json'), 'w'), indent=1, ensure_ascii=False)
print(json.dumps({k: v for k, v in res.items() if k != 'rpc_names_unresolved'}, indent=1, ensure_ascii=False))
print('unresolved rpc names:', len(unresolved), unresolved[:15])
