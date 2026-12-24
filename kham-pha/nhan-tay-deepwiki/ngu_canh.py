"""In ngữ cảnh để gán nhãn tay một mũi tên A -> B (không dùng LLM, không đọc output công cụ).
Dùng: python3 -I ngu_canh.py <repo_key> <A> <B>"""
import json, os, re, sys, subprocess
H = os.path.dirname(os.path.abspath(__file__))
I = json.load(open(os.path.join(H, '..', 'so-do-deepwiki', 'inputs.json')))
key, A, B = sys.argv[1:4]; repo = I[key]['repo_dir']
def files(name):
    return subprocess.run(['find', repo, '-name', name + '.java', '-not', '-path', '*/test/*'], capture_output=True, text=True).stdout.split()
def head(f):
    t = open(f, errors='ignore').read().splitlines(); out = []
    for i, l in enumerate(t, 1):
        s = l.strip()
        if re.search(r'\b(class|interface|enum|record)\s+\w+', s) and not s.startswith(('*', '//')): out.append(f'{i}: {s[:200]}'); break
    for i, l in enumerate(t, 1):
        s = l.strip()
        if re.match(r'(private|protected|public)?\s*(final\s+|static\s+)*[A-Z][\w<>, ?]*\s+\w+\s*(=|;)', s) and '(' not in s.split('=')[0]: out.append(f'{i}: {s[:160]}')
    return out[:25]
fa, fb = files(A), files(B)
print('A:', [os.path.relpath(f, repo) for f in fa]); print('B:', [os.path.relpath(f, repo) for f in fb])
for f in fa[:1]: print('-- khai báo + field của A'); print('\n'.join(head(f)))
for f in fb[:1]: print('-- khai báo của B'); print('\n'.join(head(f)[:1]))
print('-- file nhắc cả A và B (bỏ test):')
r = subprocess.run(['grep', '-rlw', '--include=*.java', B, repo], capture_output=True, text=True).stdout.split()
both = [f for f in r if '/test/' not in f and re.search(r'\b' + A + r'\b', open(f, errors='ignore').read())]
for f in both[:8]:
    t = open(f, errors='ignore').read().splitlines()
    hits = [f'{i}: {l.strip()[:150]}' for i, l in enumerate(t, 1) if re.search(r'\b(' + A + '|' + B + r')\b', l) and not l.strip().startswith('import')]
    print(' ', os.path.relpath(f, repo)); print('    ' + '\n    '.join(hits[:6]))
print('-- A trong code của B:', sum(1 for f in fb for l in open(f, errors='ignore') if re.search(r'\b' + A + r'\b', l) and not l.startswith('import')))
# gợi ý theo Spoon: B có lớp cha / interface nào mà A nhắc tới; A có bản cài đặt nào nhắc B
sp = json.load(open(I[key]['spoon']))['classes']
sup = {}; deps = {}
for c in sp:
    sup.setdefault(c['name'], set()).update(set(c.get('implements') or []) | ({c['extends']} if c.get('extends') else set()))
    deps.setdefault(c['name'], set()).update(c['depends_on_internal'])
def anc(x):
    out, fr = set(), {x}
    for _ in range(3): fr = {s for f in fr for s in sup.get(f, ())} - out; out |= fr
    return out
for T in sorted(anc(B) & deps.get(A, set())):
    impls = sorted(n for n in sup if T in anc(n))
    print(f'-- GỢI Ý I: A dùng {T}; bản cài đặt/lớp con của {T}: {impls[:12]}{" ..." if len(impls) > 12 else ""} ({len(impls)})')
subsA = sorted(n for n in sup if A in anc(n))
if subsA: print(f'-- lớp con/bản cài đặt của A: {subsA[:10]}; trong đó dùng B: {[n for n in subsA if B in deps.get(n, set()) or deps.get(n, set()) & anc(B)]}')
mid = sorted(x for x in deps.get(A, set()) if B in deps.get(x, set()))
if mid: print(f'-- GỢI Ý G: A -> X -> B qua {mid[:6]}')
