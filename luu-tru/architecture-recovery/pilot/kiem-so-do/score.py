"""Chấm V0/V1/V2 với labels.json. Deterministic.
Quy đổi kết luận về 5 loại: supported / conditional / not_supported / no_code / cannot_check.
  V1: verified->supported, not_in_code->not_supported, no_code->no_code
  V2: verified->supported, reverse_only|weak_only|no_evidence->not_supported, unmapped_node->cannot_check
  V0: giữ nguyên verdict của agent (thiếu cạnh -> cannot_check)
Đúng khi: T->supported, F->not_supported, C->conditional, N->no_code.
Dùng: python3 -I score.py <kiem-so-do dir>"""
import sys, os, json, collections
K = sys.argv[1]; L = json.load(open(os.path.join(K, 'labels.json')))
M1 = {'verified': 'supported', 'not_in_code': 'not_supported', 'no_code': 'no_code'}
M2 = {'verified': 'supported', 'reverse_only': 'not_supported', 'weak_only': 'not_supported', 'no_evidence': 'not_supported', 'unmapped_node': 'cannot_check'}
WANT = {'T': 'supported', 'F': 'not_supported', 'C': 'conditional', 'N': 'no_code'}
def load(ck, repo):
    if ck == 'V0':
        p = os.path.join(K, 'runs', f'V0-{repo}-r1', 'raw.json')
        if not os.path.exists(p) or not os.path.getsize(p): return None, None
        raw = json.load(open(p)); txt = raw.get('result', '')
        s, e = txt.find('{'), txt.rfind('}')
        try: J = json.loads(txt[s:e + 1])
        except Exception: return None, raw
        return {x['edge'].replace(' ', ''): x['verdict'] for x in J.get('edges', [])}, raw
    p = os.path.join(K, 'runs', f'{ck}-{repo}.json')
    if not os.path.exists(p): return None, None
    m = M1 if ck == 'V1' else M2
    return {x['edge']: m[x['verdict']] for x in json.load(open(p))['edges']}, None
rows, tot = [], collections.defaultdict(collections.Counter)
for repo in ('apollo', 'mall'):
    for ck in ('V0', 'V1', 'V2'):
        V, raw = load(ck, repo)
        if V is None: print(f'{repo} {ck}: chưa có kết quả'); continue
        for e, lab in L[repo].items():
            v = V.get(e, 'cannot_check'); ok = v == WANT[lab]
            tot[ck][(lab, 'ok' if ok else v)] += 1; tot[ck]['n'] += 1; tot[ck]['ok'] += ok
            rows.append((repo, e, lab, ck, v, ok))
        if raw: tot[ck]['usd'] += raw.get('total_cost_usd', 0); tot[ck]['sec'] += raw.get('duration_ms', 0) / 1000
print('\nTừng quan hệ (nhãn: T đúng, F không có, C có điều kiện, N không có code):')
by = collections.defaultdict(dict)
for repo, e, lab, ck, v, ok in rows: by[(repo, e, lab)][ck] = ('✓ ' if ok else '✗ ') + v
for (repo, e, lab), d in by.items():
    print(f"{repo:<7}{e:<28}{lab:<3}" + ''.join(f"{d.get(c, '-'):<17}" for c in ('V0', 'V1', 'V2')))
print('\nTổng:')
for ck in ('V0', 'V1', 'V2'):
    t = tot[ck]
    if not t['n']: continue
    def c(lab): n = sum(v for k, v in t.items() if isinstance(k, tuple) and k[0] == lab); return f"{t[(lab, 'ok')]}/{n}"
    print(f"{ck}: đúng {t['ok']}/{t['n']} | T {c('T')} | F {c('F')} | C {c('C')} | N {c('N')}"
          + (f" | ${t['usd']:.2f}, {t['sec']:.0f}s" if t['usd'] else ''))
    errs = {k: v for k, v in t.items() if isinstance(k, tuple) and k[1] != 'ok'}
    print('    sai:', ', '.join(f'{l}->{v}: {n}' for (l, v), n in sorted(errs.items())) or 'không')
