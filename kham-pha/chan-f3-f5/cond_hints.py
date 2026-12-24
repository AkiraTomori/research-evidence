"""Cơ chế chặn F4: quét deterministic dấu hiệu điều kiện trong cả repo, đưa vào prompt làm gợi ý (không kết luận thay agent).
Dấu hiệu: @ConditionalOnProperty/@ConditionalOnExpression/@Profile/@ConditionalOnMissingProperty trong Java main;
khóa *.enabled / *enable* / spring.profiles.* trong application*.yml|properties; <profile><id> trong pom.xml; dòng có -P hoặc
spring.profiles.active trong script build (*.sh, Dockerfile). Bỏ test. Tối đa 80 dòng, ưu tiên theo thứ tự trên.
Dùng: python3 -I cond_hints.py <repo>  -> in ra danh sách file:line: nội dung"""
import sys, os, re
repo = sys.argv[1]; out = {k: [] for k in ('java', 'cfg', 'pom', 'build')}
JAVA = re.compile(r'@(ConditionalOnProperty|ConditionalOnExpression|Profile|ConditionalOnMissingProperty)\b')
CFG = re.compile(r'^\s*([\w.\-]*(enabled|enable[\w-]*|profiles\.(active|include)|EnableInnerLog)[\w.\-]*)\s*[:=]', re.I)
BUILD = re.compile(r'(-P\s*\S+|-Dspring\.profiles\.active\S*|SPRING_PROFILES_ACTIVE\S*|spring\.profiles\.active\S*)')
for dp, dn, fs in os.walk(repo):
    dn[:] = [d for d in dn if d not in ('.git', 'node_modules', 'test', 'target', 'tests')]
    for f in fs:
        p = os.path.join(dp, f); rel = os.path.relpath(p, repo)
        kind = 'java' if f.endswith('.java') and '/src/main/' in '/' + rel else 'cfg' if re.match(r'(application|bootstrap)[\w-]*\.(ya?ml|properties)$', f) \
            else 'pom' if f == 'pom.xml' else 'build' if f.endswith('.sh') or f.startswith('Dockerfile') else None
        if not kind: continue
        try: lines = open(p, errors='ignore').read().split('\n')
        except Exception: continue
        for i, l in enumerate(lines, 1):
            if (kind == 'java' and JAVA.search(l)) or (kind == 'cfg' and CFG.search(l)) or (kind == 'build' and BUILD.search(l)) \
               or (kind == 'pom' and '<id>' in l and any('<profile>' in x for x in lines[max(0, i - 3):i])):
                out[kind].append(f'{rel}:{i}: {l.strip()[:160]}')
res = [x for k in ('java', 'build', 'pom', 'cfg') for x in sorted(out[k])][:80]
print('\n'.join(res))
