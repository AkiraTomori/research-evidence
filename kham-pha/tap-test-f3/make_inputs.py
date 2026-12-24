"""Tập test F3 (bằng chứng ở ngoài repo). 5 app có repo config riêng đã dùng hết ở tập dev, nên dựng lại điều kiện đó
trên 8 app microSecEnD CHƯA dùng cho F3: chuyển mọi file config Spring (*.yml, *.yaml, *.properties nằm dưới src/main/resources/)
ra thư mục anh em '<app>-config/', giữ đường dẫn gốc (giống tách ra repo Spring Cloud Config). Code Java, pom, docker-compose giữ nguyên.
Nhãn (chốt trước khi chạy agent), từ GT microSecEnD đã làm sạch (A->B = A gọi/phụ thuộc B):
  cfg  : mọi trace file của cạnh là file đã chuyển ra ngoài (bằng chứng đã biết chỉ nằm ở config).
  app  : cạnh GT còn lại (kể cả cạnh không có trace).
  fake : cặp service (có module), không có trong GT theo cả hai chiều, hai node không chung thư mục; seed 20261225, 4 cạnh mỗi app.
Bỏ cạnh GT có trace file không tồn tại trong bản app đang có (lệch phiên bản).
Thành phần: như bang-chung-ngoai-repo/make_inputs.py (node_mapping của bộ kiểm Spring; node không có module -> kind).
Dùng: python3 -I make_inputs.py <Research root> <out_dir_for_stripped_apps>"""
import sys, os, json, random, shutil, re
R, OUTD = sys.argv[1:3]; H = os.path.dirname(os.path.abspath(__file__)); AR = os.path.join(R, 'luu-tru/architecture-recovery')
APPS = {'apssouza22_java-microservice': 'apssouza22_java-microservice', 'jferrater_tap-and-eat-microservices': 'jferrater_Tap-And-Eat-MicroServices',
        'mudigal-technologies_microservices-sample': 'mudigal-technologies_microservices-sample', 'piomin_sample-spring-oauth2-microservices': 'piomin_sample-spring-oauth2-microservices',
        'shabbirdwd53_springboot-microservice': 'shabbirdwd53_Springboot-Microservice', 'spring-petclinic_spring-petclinic-microservices': 'spring-petclinic_spring-petclinic-microservices',
        'sqshq_piggymetrics': 'sqshq_piggymetrics', 'yidongnan_spring-cloud-netflix-example': 'yidongnan_spring-cloud-netflix-example'}
is_cfg = lambda p: '/src/main/resources/' in '/' + p and p.endswith(('.yml', '.yaml', '.properties'))
rng = random.Random(20261225); diagrams, labels = {}, {}
for g_name, a in APPS.items():
    gt = json.load(open(os.path.join(AR, f'wp03/microsecend_clean/{g_name}.json')))
    nm = json.load(open(os.path.join(AR, f'spring-verifier/out/test_cfg/{a}.json')))['node_mapping']
    src = os.path.join(R, 'artifacts/apps', a); app_dir = os.path.join(OUTD, a, 'app'); cfg_dir = os.path.join(OUTD, a, 'config')
    if os.path.exists(os.path.join(OUTD, a)): shutil.rmtree(os.path.join(OUTD, a))
    shutil.copytree(src, app_dir, ignore=shutil.ignore_patterns('.git', 'node_modules', 'target'), symlinks=True)
    moved = []
    for dp, _, fs in os.walk(app_dir):
        for f in fs:
            rel = os.path.relpath(os.path.join(dp, f), app_dir)
            if is_cfg(rel):
                os.makedirs(os.path.dirname(os.path.join(cfg_dir, rel)), exist_ok=True); shutil.move(os.path.join(app_dir, rel), os.path.join(cfg_dir, rel)); moved.append(rel)
    moved = set(moved); comps = {}
    for n in gt['nodes']:
        mods = [m for m in ((nm.get(n) or {}).get('modules') or []) if not m.startswith('compose:')]
        comps[n] = {'dir': 'app/' + mods[0]} if mods else {'kind': ', '.join(gt['nodes'][n].get('stereotypes', [])[:2]) or 'external'}
    lab, dropped = {}, 0
    for e in gt['edges']:
        tf = e.get('trace_files', [])
        if any(not os.path.exists(os.path.join(src, t)) for t in tf): dropped += 1; continue
        lab[e['edge']] = 'cfg' if tf and all(t in moved for t in tf) else 'app'
    svc = sorted(n for n in comps if 'dir' in comps[n])
    pairs = [f'{x}->{y}' for x in svc for y in svc if x != y and comps[x]['dir'] != comps[y]['dir'] and f'{x}->{y}' not in lab and f'{y}->{x}' not in lab]
    for p in rng.sample(pairs, min(4, len(pairs))): lab[p] = 'fake'
    edges = sorted(lab); random.Random(a).shuffle(edges)
    diagrams[a] = {'app_dir': app_dir, 'config_dir': cfg_dir, 'components': comps, 'edges': edges}
    labels[a] = lab
    print(f"{a[:40]:40} chuyển {len(moved):3} file config | bỏ {dropped} cạnh lệch phiên bản |", {k: sum(v == k for v in lab.values()) for k in ('cfg', 'app', 'fake')})
json.dump(diagrams, open(os.path.join(H, 'diagrams.json'), 'w'), indent=1)
json.dump(labels, open(os.path.join(H, 'labels.json'), 'w'), indent=1)
