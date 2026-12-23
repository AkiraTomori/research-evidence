"""Chấm thí nghiệm phát hiện lệch mô hình↔code so với answer_key.json (tất định).
Dùng: python3 -I score_drift.py <raw.json> <answer_key.json> <project> <code_dir>"""
import json, re, sys, os
raw, keyp, proj, src = sys.argv[1:5]
n = lambda e: re.sub(r'\s*->\s*', '->', re.sub(r'\s+', ' ', str(e).strip().lower()))
d = json.load(open(raw)); m = re.search(r'\{.*\}', d.get('result', ''), re.S)
if d.get('is_error') or not m: print('LOI:', d.get('result', '')[:200]); sys.exit()
out = json.loads(m.group(0)); K = json.load(open(keyp))[proj]
key = {n(k): v for k, v in K['model_edges'].items()}; miss = {n(x) for x in K['missing_from_model']}
ver = {n(x['edge']): x['verdict'] for x in out.get('model_edges', [])}
flag = lambda v: v in ('not_found', 'contradicted')
lab = {e: v for e, v in key.items() if v != 'excluded'}
tp = sum(1 for e, v in lab.items() if v == 'not_in_code' and flag(ver.get(e)))
fp = sum(1 for e, v in lab.items() if v == 'supported' and flag(ver.get(e)))
fn = sum(1 for e, v in lab.items() if v == 'not_in_code' and not flag(ver.get(e)))
acc = sum(1 for e, v in lab.items() if (v == 'supported') == (ver.get(e) == 'supported')) / len(lab)
nmiss = sum(1 for e in lab if e not in ver)
pm = {n(x['edge']) for x in out.get('missing_from_model', [])}
print(f"turns {d.get('num_turns')} | edges cham {len(lab)} (bo qua {len(key)-len(lab)}) | thieu verdict {nmiss}")
print(f"phat hien canh mo hinh SAI (not_in_code): TP {tp} FP {fp} FN {fn} | accuracy supported-vs-khac {acc:.2f}")
print('  verdicts:', {e: ver.get(e) for e in key})
print(f"canh code THIEU trong mo hinh: recall {len(pm & miss)}/{len(miss)} | de xuat ngoai dap an {len(pm - miss)}: {sorted(pm - miss)[:8]}")
if 'notable_missing' in K: print('  notable:', {x: n(x) in pm for x in K['notable_missing']})
ok = bad = 0
for it in out.get('model_edges', []) + out.get('missing_from_model', []):
    for e in it.get('evidence') or []:
        p = os.path.join(src, str(e.get('file', '')).lstrip('./'))
        try: good = os.path.isfile(p) and 1 <= int(e.get('line') or 0) <= len(open(p, errors='ignore').read().splitlines())
        except Exception: good = False
        ok += good; bad += not good
print(f'evidence ok {ok} | sai {bad}')
