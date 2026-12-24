"""F3 bước 4: sơ đồ chỉ gồm quan hệ gateway -> service của 11 gateway, nhãn từ bộ quét (quet_gateway.json):
  khai_bao -> nên là 'supported'; ngam_dinh -> nên là 'implicit' (prompt mới) ; bi_chan -> nên là 'not_supported'.
Bỏ config server/Eureka server (gateway là client của chúng) và khong_dk (S không đăng ký Eureka: quan hệ gateway -> S, nếu có, là loại khác như client của config/registry) và node 'user'.
Workspace: app/ + repo config riêng (nếu có) ở thư mục anh em, như điều kiện cfg của bang-chung-ngoai-repo.
Dùng: python3 -I make_inputs.py"""
import os, re, json, collections
R = '/Users/thaiminhhuy/docs/Research'; AR = f'{R}/luu-tru/architecture-recovery'; H = os.path.dirname(os.path.abspath(__file__))
Q = json.load(open(f'{H}/quet_gateway.json'))
CFGREPO = {'anilallewar_microservices-basics-spring-boot': 'anilallewar_microservices-basics-cloud-config', 'rohitghatol_spring-boot-microservices': 'anilallewar_sample-config',
           'callistaenterprise_blog-microservices': 'callistaenterprise_blog-microservices-config', 'fernandoabcampos_spring-netflix-oss-microservices': 'fernandoabcampos_microservices-config',
           'mdeket_spring-cloud-movie-recommendation': 'mdeket_spring-cloud-example-config-repo', 'shabbirdwd53_Springboot-Microservice': 'shabbirdwd53_config-server'}
WANT = {'khai_bao': 'supported', 'ngam_dinh': 'implicit', 'bi_chan': 'not_supported'}
D, tot = {}, collections.Counter()
for key, v in Q.items():
    app = v['app']; nmf = next(f'{AR}/spring-verifier/out/{t}_cfg/{app}.json' for t in ('test', 'dev') if os.path.exists(f'{AR}/spring-verifier/out/{t}_cfg/{app}.json'))
    nm = json.load(open(nmf))['node_mapping']
    def infra(n):  # config server / discovery server: gateway là client của chúng, không phải route
        mods = [m for m in ((nm.get(n) or {}).get('modules') or []) if not m.startswith('compose:')]
        for m in mods[:1]:
            for dp, _, fs in os.walk(f'{R}/artifacts/apps/{app}/{m}'):
                for f in fs:
                    if f.endswith('.java') and re.search(r'@Enable(ConfigServer|EurekaServer)', open(os.path.join(dp, f), errors='ignore').read()): return True
        return False
    lab = {e: c for e, c in v['edges'].items() if c in WANT and 'user' not in e.split('->') and not infra(e.split('->')[1])}
    if not lab: continue
    comps = {}
    for n in {x for e in lab for x in e.split('->')}:
        mods = [m for m in ((nm.get(n) or {}).get('modules') or []) if not m.startswith('compose:')]
        comps[n] = {'dir': 'app/' + mods[0]}
    D[app] = {'app_dir': f'{R}/artifacts/apps/{app}', 'config_repo_dir': f'{R}/artifacts/config_repos/{CFGREPO[app]}' if app in CFGREPO else '',
              'components': comps, 'edges': sorted(lab), 'labels': lab}
    tot.update(lab.values()); print(f'{app[:45]:45}', dict(collections.Counter(lab.values())))
print('TỔNG', dict(tot))
json.dump(D, open(f'{H}/inputs.json', 'w'), indent=1)
