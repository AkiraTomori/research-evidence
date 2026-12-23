"""Chấm lại pilot B1/B2 (3 app microSecEnD) với GT gốc (chiều DFD) và GT đã làm sạch (chiều bên gọi -> bên bị gọi).
Dùng: python3 -I rescore_pilot_clean.py  (đường dẫn tương đối từ thư mục architecture-recovery)"""
import json, re, os
DS = '../../artifacts/tuhh-softsec_microSecEnD/dataset'
APPS = {'koushikkothagal': 'koushikkothagal_spring-boot-microservices-workshop', 'ewolff-kafka': 'ewolff_microservice-kafka',
        'callista': 'callistaenterprise_blog-microservices'}
_n = lambda x: re.sub(r'[\s\-\.]+', '_', str(x).strip().lower())
def load(p):
    t = open(p).read()
    try: return json.loads(t)
    except json.JSONDecodeError: return json.loads(re.sub(r',(\s*[}\]])', r'\1', t))
def prf(p, g):
    tp = len(p & g); return f'P={tp/len(p):.2f} R={tp/len(g):.2f} (TP {tp}/{len(p)} pred, {len(g)} GT)'
for short, app in APPS.items():
    A = json.load(open('pilot/scripts/alias_callista.json')) if short == 'callista' else {}
    norm = lambda x: A.get(_n(x), _n(x))
    gt = load(f'{DS}/{app}/{app}.json'); tr = load(f'{DS}/{app}/{app}_traceability.json')
    raw = {(norm(x['sender']), norm(x['receiver'])) for x in gt['information_flows']} | {tuple(norm(x) for x in k.split(' -> ', 1)) for k in tr['edges']}
    cl = json.load(open(f'wp03/microsecend_clean/{app}.json'))
    clean = {tuple(norm(x) for x in e['edge'].split('->')) for e in cl['edges']}
    amb = {tuple(norm(x) for x in e['edge'].split('->')) for e in cl['edges'] if e['rule'] == 'ambiguous'}
    for b in ('B1', 'B2'):
        o = json.loads(re.search(r'\{.*\}', json.load(open(f'pilot/runs/{short}/{b}/raw.json'))['result'], re.S).group(0))
        pe = {(norm(e['source']), norm(e['target'])) for e in o['edges']}
        print(f'{short:<16}{b}  GT gốc: {prf(pe, raw)}  |  GT sạch: {prf(pe, clean)}  | FP vs sạch: {sorted("->".join(x) for x in pe - clean)[:6]}')
