#!/usr/bin/env python3
"""Đối chiếu mũi tên tham chiếu G-R2A với GT tất định. Chạy sau build_gt.py; không đổi cấu hình đã chốt."""
import json, collections, sys
rows = []
for k in sys.argv[1:]:
    ref = json.load(open(f'{k}_ref.json')); gt = {e['edge']: e for e in json.load(open(f'out/{k}/gt_edges.json'))['edges']}
    R = {f'{a}->{b}' for a, b in ref['edges_system']}
    c = collections.Counter(); det = []
    for e in sorted(R):
        a, b = e.split('->'); st = gt.get(e, {}).get('status', 'no_code_owner')
        if st != 'verified' and gt.get(f'{b}->{a}', {}).get('status') == 'verified': st = 'reverse_only'
        c[st] += 1; det.append((e, st))
    code_only = sorted(x for x, v in gt.items() if v['status'] == 'verified' and x not in R and '->'.join(x.split('->')[::-1]) not in R)
    chk = c['verified'] + c['reverse_only'] + c['no_evidence']
    print(f"== {k}: ref={len(R)} checkable={chk} | " + ", ".join(f"{s}={c[s]}" for s in ('verified', 'reverse_only', 'no_evidence', 'no_code_owner', 'weak_exception_only', 'verified_test_only')))
    for e, st in det: print(f"   {st:<20}{e}")
    print(f"   code-only verified (không có trong sơ đồ, cả 2 chiều): {len(code_only)} {code_only}")
    rows.append({'repo': k, 'ref': len(R), 'checkable': chk, **c, 'code_only': len(code_only)})
json.dump(rows, open('summary.json', 'w'), indent=1)
