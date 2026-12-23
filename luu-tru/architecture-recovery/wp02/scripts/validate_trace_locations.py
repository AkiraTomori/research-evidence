"""Kiểm tra evidence-location của trace cạnh trong microSecEnD.
Với mỗi trace cạnh có URL GitHub: file có tồn tại ở commit không, số dòng có hợp lệ không,
span cột có nằm trong dòng không. Kiểm ở commit snapshot (trước pushed_at) và ở HEAD.
Dùng: python3 -I validate_trace_locations.py <dataset_dir> <apps_dir> <apps-sha.txt> <out.tsv>"""
import json, re, sys, os, subprocess, collections
ds, apps, shafile, out = sys.argv[1:5]
snap = {}
for ln in open(shafile):
    p = ln.split()
    snap[p[0]] = (p[2].split('=')[1], p[3].split('=')[1])
def load(p):
    raw = open(p).read()
    try: return json.loads(raw)
    except json.JSONDecodeError: return json.loads(re.sub(r',(\s*[}\]])', r'\1', raw))
URL = re.compile(r'https://github\.com/([^/]+/[^/]+)/blob/([^/]+)/(.+?)(?:#L(\d+))?$')
cache = {}
def show(repo, sha, path):
    k = (repo, sha, path)
    if k not in cache:
        r = subprocess.run(['git', '-C', repo, 'show', f'{sha}:{path}'], capture_output=True)
        cache[k] = r.stdout.decode('utf-8', 'replace').split('\n') if r.returncode == 0 else None
    return cache[k]
idx = json.load(open(os.path.join(ds, 'dataset.json')))
tot = collections.Counter(); rows = []
for app in sorted(idx):
    slug = idx[app]['slug']; repo = os.path.join(apps, slug.replace('/', '_'))
    s_sha, h_sha = snap[slug]
    t = load(os.path.join(ds, app, app + '_traceability.json'))
    for edge, e in t['edges'].items():
        f = str(e.get('file')); line = str(e.get('line')); span = str(e.get('span'))
        m = URL.match(f)
        if not m:
            tot['khong_phai_url'] += 1; rows.append((app, edge, 'khong_phai_url', f, '', '')); continue
        path = m.group(3)
        # sửa lỗi đường dẫn đã thấy: ref bị lặp ('master/master/...')
        for at, sha in (('snap', s_sha), ('head', h_sha)):
            lines = show(repo, sha, path)
            if lines is None and path.startswith(m.group(2) + '/'):
                lines = show(repo, sha, path[len(m.group(2)) + 1:]); 
                if at == 'snap' and lines is not None: tot['duong_dan_lap_ref'] += 1
            if lines is None: st = 'file_khong_ton_tai'
            elif not line.isdigit() or int(line) < 1: st = 'so_dong_khong_hop_le'
            elif int(line) > len(lines): st = 'dong_vuot_qua_file'
            else:
                txt = lines[int(line) - 1]
                sm = re.match(r'\((\d+)\s*[,:]\s*(\d+)\)', span)
                st = 'ok' if txt.strip() else 'dong_trong'
                if sm and st == 'ok' and int(sm.group(2)) > len(txt) + 1: st = 'span_vuot_dong'
            tot[f'{at}_{st}'] += 1
            if at == 'snap':
                snippet = lines[int(line) - 1].strip()[:100] if st in ('ok', 'span_vuot_dong', 'dong_trong') else ''
                rows.append((app, edge, st, path, line, snippet))
with open(out, 'w') as w:
    w.write('app\tedge\ttrang_thai_snapshot\tfile\tline\tnoi_dung_dong\n')
    for r in rows: w.write('\t'.join(map(str, r)) + '\n')
for k in sorted(tot): print(k, tot[k])
