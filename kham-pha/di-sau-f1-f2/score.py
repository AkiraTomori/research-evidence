"""Chấm F1 và F2 trên mọi lần chạy V0 trong runs/<key>-r<n>/.
V0 nói có = supported hoặc conditional; khác hoặc không trả lời = không.
F1: 'sót rõ' = quan hệ T mà build_gt xác nhận (có tham chiếu trực tiếp) nhưng V0 nói không.
    Một lần chạy là 'đi tắt' nếu sót rõ >= 3 (chốt trước khi chạy). Đếm thêm số lần V0 tự ghi chưa mở/chưa đọc file.
F2: tỉ lệ sót quan hệ T cùng package so với khác package; số lần sót mà lý do nhắc tới 'import'.
Dùng: python3 -I score.py runs/"""
import sys, os, json, re, glob, collections
H = os.path.dirname(os.path.abspath(__file__)); I = json.load(open(os.path.join(H, 'inputs.json')))
has = lambda v: v in ('supported', 'conditional')
NOP = re.compile(r"did not (open|confirm|read|verify)|not opened|didn't (open|read)|not (read|inspected)", re.I)
agg = collections.defaultdict(lambda: collections.Counter()); runs_by = collections.defaultdict(list); total_cost = 0
for run in sorted(glob.glob(os.path.join(sys.argv[1], '*'))):
    key = os.path.basename(run).rsplit('-r', 1)[0]; inp = I[key]
    raw = json.load(open(os.path.join(run, 'raw.json'))); t = raw.get('result', ''); c = raw.get('total_cost_usd', 0); total_cost += c
    try: o = json.loads(t[t.find('{'):t.rfind('}') + 1]); V = {x['edge'].replace(' ', ''): x for x in o.get('edges', [])}
    except Exception: print(run, 'PARSE FAIL'); continue
    lab, det, pkg = inp['labels'], inp['det'], inp['pkg']
    ok = sum(has(V.get(e, {}).get('verdict', '')) == (l == 'T') for e, l in lab.items())
    miss = [e for e, l in lab.items() if l == 'T' and not has(V.get(e, {}).get('verdict', ''))]
    clear = [e for e in miss if det[e] == 'supported']
    fa = [e for e, l in lab.items() if l == 'F' and has(V.get(e, {}).get('verdict', ''))]
    unans = sum(e not in V for e in lab)
    nop = len(NOP.findall(t))
    short = len(clear) >= 3
    runs_by[key].append(short)
    a = agg[key]
    for e, l in lab.items():
        if l != 'T': continue
        s = 'cung' if pkg[e.split('->')[0]] == pkg[e.split('->')[1]] else 'khac'
        a['T_' + s] += 1
        if e in miss:
            a['sot_' + s] += 1
            if det[e] == 'supported': a['sotro_' + s] += 1
            if re.search(r'import', V.get(e, {}).get('reason', ''), re.I): a['sot_import_' + s] += 1
    print(f'{os.path.basename(run):16} đúng {ok}/{len(lab)} | sót T {len(miss)} (rõ {len(clear)}) | nhận sai F {len(fa)} | không trả lời {unans} | chưa mở {nop} | {"ĐI TẮT" if short else ""} ${c:.2f}')
    if clear: print('   sót rõ:', clear[:12])
print('\n=== F1: tỉ lệ lần chạy đi tắt ===')
for k, v in runs_by.items(): print(f'{k}: {sum(v)}/{len(v)}')
print(f'tổng: {sum(sum(v) for v in runs_by.values())}/{sum(len(v) for v in runs_by.values())}')
print('\n=== F2: sót theo cùng/khác package (cộng dồn mọi lần chạy) ===')
for k, a in agg.items():
    for s in ('cung', 'khac'):
        if a['T_' + s]: print(f'{k} {s}: sót {a["sot_"+s]}/{a["T_"+s]} ({100*a["sot_"+s]/a["T_"+s]:.1f}%), sót rõ {a["sotro_"+s]}, lý do nhắc import {a["sot_import_"+s]}')
print(f'\nchi phí ${total_cost:.2f}')
