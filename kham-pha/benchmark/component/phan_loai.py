"""Thăm dò ($0, không LLM): xếp 89 quan hệ module của DeepWiki theo loại bằng chứng có thể dò máy móc.
Thứ tự: code (Spoon, đúng chiều) > pom (A khai báo dependency B) > chứa (B nằm trong <modules> của A) > ngược (code hoặc pom chiều B->A) > không thấy.
Dùng: python3 -I phan_loai.py"""
import os, re, json, collections
H = os.path.dirname(os.path.abspath(__file__)); A = os.path.join(H, '..', '..', '..', 'artifacts')
RD = {'apollo': 'deepwiki_repos/apollo', 'sba': 'deepwiki_repos/spring-boot-admin', 'mall': 'deepwiki_repos/mall', 'eladmin': 'bench_candidates/elunez_eladmin', 'powerjob': 'bench_candidates/PowerJob_PowerJob'}
G = json.load(open(os.path.join(H, 'dap_an.json'))); tot = collections.Counter(); out = {}
for key, rows in G.items():
    repo = os.path.join(A, RD[key]); mods = {}
    for dp, _, fs in os.walk(repo):
        if 'pom.xml' in fs and '/node_modules' not in dp: mods.setdefault(os.path.basename(dp), set()).update(re.findall(r'<module>([^<]+)</module>', open(os.path.join(dp, 'pom.xml'), errors='ignore').read()))
    for r in rows:
        a, b = r['canh'].split('->'); sub = {os.path.basename(m.strip('/')) for m in mods.get(a, set())}
        t = 'code' if r['nhom'] == 'S' else 'pom' if r['pom'] else 'chứa' if b in sub else 'ngược' if r['nhom'] == 'R' or r['pom_nguoc'] else 'không thấy'
        r['loai'] = t; tot[t] += 1
    out[key] = rows; print(key, dict(collections.Counter(r['loai'] for r in rows)))
    for r in rows:
        if r['loai'] == 'không thấy': print('   không thấy:', r['canh'])
print('tổng', sum(tot.values()), dict(tot))
json.dump(out, open(os.path.join(H, 'phan_loai.json'), 'w'), indent=1, ensure_ascii=False)
