"""F4 bước 2: quét deterministic tìm code bị khóa bởi điều kiện cấu hình. Không gọi LLM.
Định nghĩa đã chốt (2026-12-24): quan hệ A->B là CONDITIONAL nếu nó chỉ có khi một điều kiện cấu hình đúng, bất kể mặc định là gì.
Điều kiện cấu hình (người dùng bật/tắt được): @Profile, @ConditionalOnProperty, @ConditionalOnExpression.
Báo riêng (không thuộc định nghĩa chính, phụ thuộc classpath/bean): @ConditionalOnClass/OnMissingClass/OnBean/OnMissingBean.
Mức khóa: 'class' = annotation ngay trên khai báo class (cả class chỉ tồn tại khi điều kiện đúng);
          'method' = annotation trên một method @Bean bên trong (chỉ một bean bị khóa).
Ứng viên quan hệ (repo có nhãn Spoon): A bị khóa mức class, B trong depends_on_internal của A -> A->B là conditional.
Dùng: python3 -I quet_dieu_kien.py <out.json>"""
import os, re, sys, json, collections
R = '/Users/thaiminhhuy/docs/Research'
S2 = '/private/tmp/claude-501/s/204832710770/scratchpad'; T = '/private/tmp/claude-501/s/789748765980/scratchpad'
REPOS = {'apollo': f'{S2}/repos/apollo', 'mall': f'{S2}/repos/mall', 'sba': f'{T}/test_repos/sba'}
REPOS |= {a: f'{R}/artifacts/apps/{a}' for a in sorted(os.listdir(f'{R}/artifacts/apps')) if os.path.isdir(f'{R}/artifacts/apps/{a}')}
SPOON = {'apollo': f'{S2}/spoon_out/sa-output/apollo.json', 'mall': f'{S2}/spoon_out/sa-output/mall.json', 'sba': f'{T}/spoon_test/sa-output/sba.json'}
CFG = re.compile(r'^\s*@(Profile|ConditionalOnProperty|ConditionalOnExpression)\b(\(.*)?', re.M)
CLS = re.compile(r'^\s*@(ConditionalOnClass|ConditionalOnMissingClass|ConditionalOnBean|ConditionalOnMissingBean)\b', re.M)
DECL = re.compile(r'^\s*(?:public\s+|protected\s+|private\s+)?(?:abstract\s+|final\s+|static\s+)*(?:class|interface|enum|record)\s+(\w+)', re.M)
out = {}
for name, root in REPOS.items():
    gated = []; cnt = collections.Counter()
    for dp, _, fs in os.walk(root):
        if '/src/test/' in dp + '/' or '/node_modules' in dp or '/target/' in dp: continue
        for f in fs:
            if not f.endswith('.java'): continue
            p = os.path.join(dp, f); s = open(p, errors='ignore').read()
            cnt['cls_bean'] += bool(CLS.search(s))
            m = DECL.search(s)
            for a in CFG.finditer(s):
                level = 'class' if m and a.start() < m.start() else 'method'
                line = s[:a.start()].count('\n') + 1
                gated.append({'file': os.path.relpath(p, root), 'line': line, 'class': m.group(1) if m else f[:-5],
                              'level': level, 'ann': a.group(0).strip()[:160]})
                cnt[level] += 1
    rec = {'root': root, 'gated': gated, 'n_class': cnt['class'], 'n_method': cnt['method'], 'n_files_cls_bean': cnt['cls_bean']}
    if name in SPOON:
        cls = json.load(open(SPOON[name]))['classes']; names = collections.Counter(c['name'] for c in cls)
        dep = {c['name']: c['depends_on_internal'] for c in cls if names[c['name']] == 1}
        G = sorted({g['class'] for g in gated if g['level'] == 'class' and g['class'] in dep})
        rec['edges'] = sorted(f'{a}->{b}' for a in G for b in set(dep[a]) if b in dep and b != a)
    out[name] = rec
    print(f"{name[:45]:45} khóa mức class {cnt['class']:3} | mức method {cnt['method']:3} | file có OnClass/OnBean {cnt['cls_bean']:3}"
          + (f" | ứng viên quan hệ (Spoon) {len(rec['edges'])}" if 'edges' in rec else ''))
json.dump(out, open(sys.argv[1], 'w'), indent=1, ensure_ascii=False)
