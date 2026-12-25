"""Đầu vào bước B (mức service). Dùng lại sơ đồ + nhãn đã có, không đổi:
  dev : ../../bang-chung-ngoai-repo (5 app); workspace = app/ + repo config riêng ở thư mục anh em (cơ chế "tải repo config").
  test: ../../tap-test-f3 (8 app); workspace = app/ là bản code gốc nguyên vẹn (config nằm trong app), từ artifacts/apps/.
Đáp án: nhãn app/cfg = quan hệ có thật (GT microSecEnD do tác giả dataset gán tay); fake = cặp không có quan hệ.
Loại trừ chốt trước: quan hệ có node 'user' được gán thư mục (lỗi ánh xạ đã biết ở TN02, TN09: user stereotype trỏ vào thư mục user-webservice).
Dùng: python3 -I make_inputs.py"""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); K = os.path.join(H, '..', '..'); ART = os.path.join(K, '..', 'artifacts')
out = {}
for split, p in [('dev', 'bang-chung-ngoai-repo'), ('test', 'tap-test-f3')]:
    d = json.load(open(os.path.join(K, p, 'diagrams.json'))); l = json.load(open(os.path.join(K, p, 'labels.json')))
    for a, v in d.items():
        comps = v['components']; bad = {c for c in comps if c == 'user' and 'dir' in comps[c]}
        edges = [e for e in v['edges'] if not set(e.split('->')) & bad]
        ws = {'app': os.path.join(ART, 'apps', a)}
        if split == 'dev':
            cr = v['config_repo_dir']; ws[os.path.basename(cr).split('_', 1)[1]] = cr
        out[a] = {'split': split, 'workspace': ws, 'components': {c: x for c, x in comps.items() if c not in bad},
                  'edges': edges, 'truth': {e: l[a][e] != 'fake' for e in edges}, 'excluded': [e for e in v['edges'] if e not in edges]}
json.dump(out, open(os.path.join(H, 'inputs.json'), 'w'), indent=1)
for a, v in out.items(): print(v['split'], a[:42], 'quan hệ', len(v['edges']), 'thật', sum(v['truth'].values()), 'giả', sum(not t for t in v['truth'].values()), 'loại', len(v['excluded']))
