"""Ngách 2: bằng chứng nằm ngoài repo (repo Spring Cloud Config riêng).
Sơ đồ = toàn bộ cạnh GT microSecEnD đã làm sạch (quy ước A->B = A gọi/phụ thuộc B) + 4 cạnh giả mỗi app.
Nhóm cạnh (chốt trước khi chạy agent):
  cfg  : cạnh GT mà mọi trace file là file của repo config (không có trong repo app) VÀ bộ kiểm Spring
         khi không có repo config không xác nhận được (status khác 'verified'). Bằng chứng đã biết chỉ ở repo config.
  app  : cạnh GT còn lại.
  fake : cặp node có module (service thật), không có trong GT theo cả hai chiều; seed 20261224, 4 cạnh mỗi app.
App: 5 app microSecEnD có repo config còn tải được và cùng thời điểm với code app (bỏ petclinic: code app ở HEAD 2026-12,
repo config ở 2021; bỏ apssouza22: repo config là chính repo app; bỏ shabbirdwd53: không có cạnh nào thuộc nhóm cfg).
Dùng: python3 -I make_inputs.py <Research root>"""
import sys, os, json, random
R = sys.argv[1]; H = os.path.dirname(os.path.abspath(__file__))
AR = os.path.join(R, 'luu-tru/architecture-recovery')
APPS = {  # app -> (tag bộ kiểm, thư mục repo config trong artifacts/config_repos)
    'anilallewar_microservices-basics-spring-boot': ('test', 'anilallewar_microservices-basics-cloud-config'),
    'rohitghatol_spring-boot-microservices': ('test', 'anilallewar_sample-config'),
    'callistaenterprise_blog-microservices': ('dev', 'callistaenterprise_blog-microservices-config'),
    'fernandoabcampos_spring-netflix-oss-microservices': ('test', 'fernandoabcampos_microservices-config'),
    'mdeket_spring-cloud-movie-recommendation': ('test', 'mdeket_spring-cloud-example-config-repo'),
}
rng = random.Random(20261224)
diagrams, labels = {}, {}
for a, (tag, cr) in APPS.items():
    gt = json.load(open(os.path.join(AR, f'wp03/microsecend_clean/{a}.json')))
    no = {e['edge']: e['status'] for e in json.load(open(os.path.join(AR, f'spring-verifier/out/{tag}_nocfg/{a}.json')))['edges']}
    nm = json.load(open(os.path.join(AR, f'spring-verifier/out/{tag}_cfg/{a}.json')))['node_mapping']
    app = os.path.join(R, 'artifacts/apps', a)
    comps = {}
    for n in gt['nodes']:
        mods = (nm.get(n) or {}).get('modules') or []
        mods = [m for m in mods if not m.startswith('compose:')]
        comps[n] = {'dir': 'app/' + mods[0]} if mods else {'kind': ', '.join(gt['nodes'][n].get('stereotypes', [])[:2]) or 'external'}
    lab = {}
    for e in gt['edges']:
        tf = e.get('trace_files', [])
        cfg = bool(tf) and all('/' not in t.replace('MASTER/', '') and not os.path.exists(os.path.join(app, t)) for t in tf) and no.get(e['edge']) != 'verified'
        lab[e['edge']] = 'cfg' if cfg else 'app'
    svc = sorted(n for n in comps if 'dir' in comps[n])
    pairs = [f'{x}->{y}' for x in svc for y in svc if x != y and f'{x}->{y}' not in lab and f'{y}->{x}' not in lab]
    for p in rng.sample(pairs, min(4, len(pairs))): lab[p] = 'fake'
    edges = sorted(lab); rng2 = random.Random(a); rng2.shuffle(edges)
    diagrams[a] = {'app_dir': app, 'config_repo_dir': os.path.join(R, 'artifacts/config_repos', cr), 'components': comps, 'edges': edges}
    labels[a] = lab
    print(a, {g: sum(v == g for v in lab.values()) for g in ('cfg', 'app', 'fake')})
json.dump(diagrams, open(os.path.join(H, 'diagrams.json'), 'w'), indent=1)
json.dump(labels, open(os.path.join(H, 'labels.json'), 'w'), indent=1)
