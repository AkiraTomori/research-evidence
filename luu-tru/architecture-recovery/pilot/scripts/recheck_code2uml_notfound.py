import csv,re,sys,pathlib,collections
rows_csv,repo,project=sys.argv[1],pathlib.Path(sys.argv[2]),sys.argv[3]
corpus=sys.argv[4] if len(sys.argv)>4 else None
files={}
for p in repo.rglob('*.java'):
    if '/test/' in str(p): continue
    files.setdefault(p.stem,[]).append(p)
def strip(s):
    s=re.sub(r'/\*.*?\*/','',s,flags=re.S); s=re.sub(r'//[^\n]*','',s)
    return '\n'.join(l for l in s.split('\n') if not l.strip().startswith(('import ','package ')))
out=collections.Counter(); ex=[]
for x in csv.DictReader(open(rows_csv)):
    if x['project']!=project or x['kind']!='assoc' or x['status']!='not_found': continue
    if corpus and x['corpus']!=corpus: continue
    a,b=x['source_class'],x['to_class']
    a=re.sub(r'<.*','',a).split('.')[-1]; b=re.sub(r'<.*','',b).split('.')[-1]
    if not re.fullmatch(r'[A-Z]\w*',b) or not re.fullmatch(r'[A-Z]\w*',a): out['parse_artifact']+=1; continue
    if a==b: out['self_or_nested']+=1; continue
    fs=files.get(a)
    if not fs: out['source_file_missing']+=1; continue
    hits=[]
    for f in fs:
        for i,l in enumerate(strip(f.read_text(errors='ignore')).split('\n'),1):
            if re.search(r'\b'+re.escape(b)+r'\b',l): hits.append((f.name,l.strip()[:90]))
    k='used_in_body' if hits else 'no_use'
    if not hits:
        # reverse direction
        for f in files.get(b,[]):
            if re.search(r'\b'+re.escape(a)+r'\b',strip(f.read_text(errors='ignore'))): k='reverse_only'
    out[k]+=1; ex.append((k,a,b,hits[0] if hits else ''))
print(dict(out),sum(out.values()))
for e in ex:
    if e[0]!='used_in_body': print(e)
import random; random.seed(1)
for e in random.sample([e for e in ex if e[0]=='used_in_body'],min(6,len(ex))): print(e)
