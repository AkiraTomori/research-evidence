"""Ngách 3: tìm commit của apollo làm đổi quan hệ nội bộ package biz.service, gán nhãn bằng Spoon trước/sau commit.
Luật chọn (chốt trước khi chạy agent):
  - Commit không phải merge, có sửa file trong thư mục package, tính từ HEAD 3e4d1524 trở về trước.
  - Spoon (extractor nhóm Dokovic) chạy trên apollo-biz/src/main/java ở commit cha P và commit C.
  - 'change': tập quan hệ nội bộ package khác nhau giữa P và C. Lấy 10 commit gần nhất.
  - 'control': quan hệ không đổi. Lấy 3 commit gần nhất (agent phải giữ nguyên sơ đồ).
Dùng: python3 -I find_commits.py <apollo_repo> <spoon_cp> <scratch>"""
import sys, os, json, subprocess, shutil
REPO, CP, SCR = sys.argv[1:4]; H = os.path.dirname(os.path.abspath(__file__))
PKG = 'com.ctrip.framework.apollo.biz.service'; MOD = 'apollo-biz/src/main/java'; DIR = MOD + '/' + PKG.replace('.', '/')
git = lambda *a: subprocess.run(['git', '-C', REPO, *a], capture_output=True, text=True, check=True).stdout

def spoon(rev):
    t = os.path.join(SCR, 'sp_' + rev); shutil.rmtree(t, ignore_errors=True); os.makedirs(t)
    subprocess.run(f'git -C {REPO} archive {rev} {MOD} | tar -x -C {t}', shell=True, check=True)
    subprocess.run(['java', '-cp', CP, 'thesis.App', t, 'x'], cwd=t, capture_output=True)
    cl = {c['name']: set(c['depends_on_internal']) for c in json.load(open(os.path.join(t, 'sa-output/x.json')))['classes'] if c['package'] == PKG}
    shutil.rmtree(t)
    return sorted(cl), sorted(f'{a}->{b}' for a in cl for b in cl[a] if b in cl and b != a)

change, control = [], []
for c in git('log', '--no-merges', '--format=%h', '3e4d1524', '--', DIR).split():
    if len(change) >= 10 and len(control) >= 3: break
    p = git('rev-parse', '--short', c + '^').strip()
    try: cp_, ep = spoon(p); cc, ec = spoon(c)
    except Exception as e: print(c, 'spoon fail', e); continue
    rec = {'commit': c, 'parent': p, 'subject': git('log', '-1', '--format=%s', c).strip(),
           'classes_before': cp_, 'edges_before': ep, 'classes_after': cc, 'edges_after': ec,
           'added': sorted(set(ec) - set(ep)), 'removed': sorted(set(ep) - set(ec))}
    kind = 'change' if rec['added'] or rec['removed'] else 'control'
    if kind == 'change' and len(change) < 10: change.append(rec)
    elif kind == 'control' and len(control) < 3: control.append(rec)
    print(c, kind, '+', len(rec['added']), '-', len(rec['removed']), rec['subject'][:70])
json.dump({'change': change, 'control': control}, open(os.path.join(H, 'commits.json'), 'w'), indent=1)
