#!/usr/bin/env python3
"""Chọn mẫu kiểm tay (seed cố định 20261223): 15 hit của cạnh verified và 10 cạnh no_evidence trong 14 app (out/test_cfg).
Script này chỉ chọn mẫu và in dòng file; việc đánh đúng/sai do agent đọc và ghi vào out/sample_check.tsv."""
import glob, json, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import spring_verifier as sv
rng = random.Random(20261223)
ver, none = [], []
for f in sorted(glob.glob(os.path.join(sv.OUT_DIR, 'test_cfg', '*.json'))):
    d = json.load(open(f))
    for e in d['edges']:
        if e['status'] == 'verified':
            for h in e['hits_fwd']:
                if h['tier'] != 'compose':
                    ver.append((d['app'], e['edge'], h))
        elif e['status'] == 'no_evidence':
            none.append((d['app'], e['edge']))
sv_ = rng.sample(ver, 15)
sn = rng.sample(none, 10)
def line_of(app, h):
    fp = h['file']
    if ':' in fp and '@' in fp.split(':')[0]:
        lab, r = fp.split(':', 1)
        repo = lab.split('@')[0].replace('/', '_')
        p = os.path.join(sv.CFG_REPOS_DIR, repo, r)
    else:
        p = os.path.join(sv.APPS_DIR, app, fp)
    ls = sv.read_lines(p)
    return ls[h['line'] - 1].strip()[:140] if 0 < h['line'] <= len(ls) else '?'
for i, (app, edge, h) in enumerate(sv_, 1):
    print('V%02d\t%s\t%s\t%s\t%s:%d\t%s\t%s' % (i, app, edge, h['kind'], h['file'], h['line'], h['how'], line_of(app, h)))
for i, (app, edge) in enumerate(sn, 1):
    print('N%02d\t%s\t%s' % (i, app, edge))
