"""F3 bước 1-2: phân loại quan hệ gateway -> service bằng quét deterministic. Không gọi LLM.
Định nghĩa (bước 2): với app có gateway, quan hệ gateway -> S là
  khai_bao  : có route khai báo trỏ tới S (zuul.routes.*.serviceId, khóa route = tên service, url tới host S, hoặc Spring Cloud Gateway uri lb://S),
              hoặc code gateway gọi thẳng S (@FeignClient("S"), "http://S...")
  ngam_dinh : KHÔNG có route khai báo, nhưng framework tự tạo route (Zuul + Eureka khi không có ignoredServices '*';
              Spring Cloud Gateway khi bật discovery.locator.enabled) và S đăng ký với Eureka
  bi_chan   : không có route khai báo và route mặc định bị tắt (ignoredServices '*', hoặc SCG không bật locator)
  khong_dk  : S không đăng ký Eureka (không có route mặc định tới S)
Nguồn config: mọi *.yml/*.yaml/*.properties dưới module gateway + file của repo config riêng (nếu có) có khối zuul/gateway\n+ file ở module khác của app có khối zuul ở cột 0 (vd. config-server native). Route theo url: host của url tính là service được route.
Tên service: spring.application.name của module S (đọc trong module và repo config), so sánh sau khi bỏ ký tự khác chữ/số, không phân biệt hoa thường.
Dùng: python3 -I quet_gateway.py <out.json>"""
import os, re, sys, json, collections
R = '/Users/thaiminhhuy/docs/Research'; AR = f'{R}/luu-tru/architecture-recovery'
CFGREPO = {'anilallewar_microservices-basics-spring-boot': 'anilallewar_microservices-basics-cloud-config',
           'rohitghatol_spring-boot-microservices': 'anilallewar_sample-config',
           'callistaenterprise_blog-microservices': 'callistaenterprise_blog-microservices-config',
           'fernandoabcampos_spring-netflix-oss-microservices': 'fernandoabcampos_microservices-config',
           'mdeket_spring-cloud-movie-recommendation': 'mdeket_spring-cloud-example-config-repo',
           'shabbirdwd53_Springboot-Microservice': 'shabbirdwd53_config-server'}
norm = lambda s: re.sub(r'[^a-z0-9]', '', (s or '').lower())
def texts(root, exts=('.yml', '.yaml', '.properties')):
    for dp, _, fs in os.walk(root):
        if '/.git' in dp or '/src/test/' in dp or '/target/' in dp or 'node_modules' in dp: continue
        for f in fs:
            if f.endswith(exts): yield os.path.join(dp, f), open(os.path.join(dp, f), errors='ignore').read()

def block(text, key):
    """Trả các dòng con của khối YAML 'key:' (mọi mức thụt), kèm mức thụt của khóa."""
    L = text.splitlines(); out = []
    for i, l in enumerate(L):
        m = re.match(r'^(\s*)' + re.escape(key) + r':\s*(#.*)?$', l)
        if not m: continue
        ind = len(m.group(1)); body = []
        for l2 in L[i + 1:]:
            if not l2.strip() or l2.strip().startswith('#'): continue
            if len(l2) - len(l2.lstrip()) <= ind: break
            body.append(l2)
        out.append(body)
    return out

def zuul(text):
    ign, routes = set(), set()
    for m in re.finditer(r'zuul\.ignored-?[sS]ervices\s*[=:]\s*(\S+)', text): ign |= set(m.group(1).strip('\'"').split(','))
    for m in re.finditer(r'zuul\.routes\.([\w-]+)\.service-?[iI]d\s*[=:]\s*(\S+)', text): routes.add(m.group(2))
    for body in block(text, 'zuul'):
        for l in body:
            m = re.match(r'\s*ignored-?[sS]ervices:\s*(.+)', l)
            if m: ign |= {x.strip(' \'"') for x in m.group(1).split(',')}
        for rb in block('\n'.join(body), 'routes'):
            if not rb: continue
            base = min(len(l) - len(l.lstrip()) for l in rb); cur = None; sid = None; url = False
            def flush():
                if cur and not url: routes.add(sid or cur)
            for l in rb:
                ind = len(l) - len(l.lstrip()); m = re.match(r'\s*([\w.-]+):\s*(.*)', l)
                if not m: continue
                if ind == base:
                    flush(); cur, sid, url = m.group(1), None, False
                    if m.group(2).strip().startswith('/'): routes.add(cur); cur = None
                elif cur:
                    if m.group(1) in ('serviceId', 'service-id'): sid = m.group(2).strip(' \'"')
                    if m.group(1) == 'url':
                        url = True; h = re.match(r'\s*https?://(?:\$\{)?([\w-]+)', m.group(2))
                        if h: routes.add(h.group(1))  # route theo url trỏ tới host của service (kể cả placeholder ${authserver.hostname})
            flush()
    return ign, routes

def scg(text):
    routes = set(re.findall(r'uri:\s*lb://([\w.-]+)', text)); loc = bool(re.search(r'locator:\s*\n\s*enabled:\s*true|discovery\.locator\.enabled\s*[=:]\s*true', text))
    return routes, loc

out = {}
for gtf in sorted(os.listdir(f'{AR}/wp03/microsecend_clean')):
    if not gtf.endswith('.json'): continue
    gt = json.load(open(f'{AR}/wp03/microsecend_clean/{gtf}'))
    app = next((a for a in os.listdir(f'{R}/artifacts/apps') if a.lower() == gtf[:-5].lower()), None)
    nmf = next((f'{AR}/spring-verifier/out/{t}_cfg/{app}.json' for t in ('test', 'dev') if app and os.path.exists(f'{AR}/spring-verifier/out/{t}_cfg/{app}.json')), None)
    if not nmf: continue
    root = f'{R}/artifacts/apps/{app}'; nm = json.load(open(nmf))['node_mapping']
    mod = {n: [m for m in ((nm.get(n) or {}).get('modules') or []) if not m.startswith('compose:')] for n in gt['nodes']}
    mod = {n: m[0] for n, m in mod.items() if m}
    def has(rel, rx, exts):
        return any(re.search(rx, s, re.M) for _, s in texts(os.path.join(root, rel), exts))
    zgw = [n for n, m in mod.items() if has(m, r'@EnableZuulProxy', ('.java',))]
    sgw = [n for n, m in mod.items() if has(m, r'spring-cloud-starter-gateway', ('.xml', '.gradle'))]
    if not zgw and not sgw: continue
    cfgtexts = [s for _, s in texts(f'{R}/artifacts/config_repos/{CFGREPO[app]}')] if app in CFGREPO else []
    appname = {}
    for n, m in mod.items():
        for p, s in list(texts(os.path.join(root, m))):
            mm = re.search(r'^\s*application:\s*\n\s*name:\s*([\w.${}:-]+)|spring\.application\.name\s*[=:]\s*([\w.-]+)', s, re.M)
            if mm: appname[n] = (mm.group(1) or mm.group(2)).strip(); break
    reg = {n: has(m, r'eureka-client|starter-eureka(?!-server)|starter-netflix-eureka-client|@EnableDiscoveryClient|@EnableEurekaClient', ('.xml', '.gradle', '.java')) for n, m in mod.items()}
    for g in zgw + sgw:
        gtexts = [s for _, s in texts(os.path.join(root, mod[g]))] + [s for s in cfgtexts if re.search(r'^\s*zuul:|zuul\.|gateway:', s, re.M)]
        gtexts += [s for p, s in texts(root) if not p.startswith(os.path.join(root, mod[g])) and re.search(r'^zuul:\s*$|^zuul\.', s, re.M)]  # config gateway đặt ở module khác (vd. config-server native)
        kind = 'zuul' if g in zgw else 'scg'; ign, routes, loc = set(), set(), False
        for s in gtexts:
            if kind == 'zuul': i, r = zuul(s); ign |= i; routes |= r
            else: r, l = scg(s); routes |= r; loc |= l
        gjava = [s for _, s in texts(os.path.join(root, mod[g]), ('.java',))]
        default_on = ('*' not in ign) if kind == 'zuul' else loc
        R_ = {norm(x) for x in routes}; I_ = {norm(x) for x in ign}
        cls = {}
        for n, m in mod.items():
            if n == g: continue
            names = {norm(n), norm(os.path.basename(m)), norm(appname.get(n))} - {''}
            called = any(re.search(r'(https?://|@FeignClient\(\s*(name\s*=\s*|value\s*=\s*)?")' + re.escape(x) + r'\b', s, re.I)
                         for x in {n.replace('_', '-'), os.path.basename(m), appname.get(n) or '#'} for s in gjava)
            if names & R_ or called: c = 'khai_bao'
            elif not reg[n]: c = 'khong_dk'
            elif default_on and not (names & I_): c = 'ngam_dinh'
            else: c = 'bi_chan'
            cls[f'{g}->{n}'] = c
        out[f'{app}:{g}'] = {'app': app, 'gateway': g, 'kind': kind, 'default_route_on': default_on, 'ignored': sorted(ign),
                            'routes': sorted(routes), 'edges': cls}
        print(f"{app[:38]:38} {g:18} {kind:4} route mặc định {'BẬT' if default_on else 'tắt'} | routes {sorted(routes)} | "
              f"{dict(collections.Counter(cls.values()))}")
json.dump(out, open(sys.argv[1], 'w'), indent=1, ensure_ascii=False)
