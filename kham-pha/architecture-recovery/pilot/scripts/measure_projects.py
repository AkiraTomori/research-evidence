#!/usr/bin/env python3
"""Đo kích thước dự án cho data card (WP03 #5, #7).
Token: tiktoken cl100k_base (xấp xỉ; hệ số quy đổi sang tokenizer Claude ghi trong báo cáo).
- flat_tokens: chuỗi làm phẳng kiểu B1 (flatten.py: có số dòng, bỏ test/build)
- java_main_tokens: chỉ file .java không phải test, không đánh số dòng
Dùng: measure_projects.py <out.json> name=path [name=path ...]
"""
import json, os, re, subprocess, sys
import tiktoken
enc = tiktoken.get_encoding("cl100k_base")
here = os.path.dirname(os.path.abspath(__file__))
is_test = re.compile(r'(/|^)(src/test|test|tests)(/|$)')
res = {}
for arg in sys.argv[2:]:
    name, path = arg.split('=', 1)
    flat = subprocess.run([sys.executable, '-I', os.path.join(here, 'flatten.py'), path], capture_output=True, text=True).stdout
    jm, jt, loc, jtext = 0, 0, 0, []
    for dp, dn, fn in os.walk(path):
        if '/.git' in dp: continue
        for f in fn:
            if not f.endswith('.java'): continue
            rel = os.path.relpath(os.path.join(dp, f), path)
            if is_test.search(rel) or '/.mvn/' in '/' + rel: jt += 1; continue
            t = open(os.path.join(dp, f), errors='ignore').read(); jm += 1; loc += t.count('\n'); jtext.append(t)
    lic = sorted(f for f in os.listdir(path) if re.match(r'(LICEN[CS]E|COPYING)', f, re.I))
    try: commit = subprocess.run(['git', '-C', path, 'rev-parse', '--short=10', 'HEAD'], capture_output=True, text=True).stdout.strip()
    except Exception: commit = ''
    res[name] = {'path': path, 'commit': commit, 'license_files': lic, 'java_main_files': jm, 'java_test_files': jt,
                 'java_main_loc': loc, 'java_main_tokens': len(enc.encode('\n'.join(jtext), disallowed_special=())),
                 'flat_tokens': len(enc.encode(flat, disallowed_special=()))}
    print(name, res[name]['java_main_files'], res[name]['java_main_loc'], res[name]['java_main_tokens'], res[name]['flat_tokens'], lic, commit, flush=True)
json.dump(res, open(sys.argv[1], 'w'), indent=1)
