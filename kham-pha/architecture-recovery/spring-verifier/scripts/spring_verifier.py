#!/usr/bin/env python3
"""Bộ kiểm tất định cho cạnh của microSecEnD (Spring Cloud). Không dùng LLM.

Chạy (từ bất kỳ đâu, script nằm ngoài thư mục dữ liệu):
  python3 -I spring_verifier.py --apps dev   [--no-config-repo]
  python3 -I spring_verifier.py --apps test  [--no-config-repo]
  python3 -I spring_verifier.py --apps <app_dir_name>[,<app_dir_name>...]

Luật: xem README.md (mục "Luật") và rules.json. Tóm tắt:
  M*  gán node GT -> module (thư mục) / dịch vụ docker-compose / node giả (hạ tầng chỉ làm đích).
  E*  bộ phát hiện bằng chứng; mỗi hit = (bên gọi, file:line, loại, đích thô, node đích, cách giải đích, tier).
      tier: explicit (địa chỉ/tên cụ thể trong code/config), marker (annotation/dependency/API, đích giải theo vai trò),
            compose (docker-compose: links/depends_on/environment/logging; bằng chứng yếu hơn).
  S*  chấm cạnh GT: verified / reverse_only / weak_only / no_evidence / unmapped_node.
Output tất định (sorted).
"""
import argparse
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..'))  # /Users/.../Research
APPS_DIR = os.path.join(ROOT, 'artifacts', 'apps')
CFG_REPOS_DIR = os.path.join(ROOT, 'artifacts', 'config_repos')
GT_DIR = os.path.join(ROOT, 'kham-pha', 'architecture-recovery', 'wp03', 'microsecend_clean')
FN_FILE = os.path.join(ROOT, 'kham-pha', 'architecture-recovery', 'wp03', 'code2dfd_fn', 'code2dfd_fn.json')
OUT_DIR = os.path.abspath(os.path.join(HERE, '..', 'out'))
RULES = json.load(open(os.path.join(HERE, 'rules.json')))

DEV_APPS = ['koushikkothagal_spring-boot-microservices-workshop', 'ewolff_microservice-kafka',
            'callistaenterprise_blog-microservices']

# ----------------------------------------------------------------- helpers

def norm(s):
    """L1 giống clean_microsecend: lower, '-'/'.'/space -> '_', tách camelCase."""
    s = re.sub(r'([a-z0-9])([A-Z])', r'\1_\2', s.strip())
    s = re.sub(r'[^A-Za-z0-9]+', '_', s).strip('_').lower()
    return s


def squash(s):
    return re.sub(r'[^a-z0-9]', '', s.lower())


def tokens(s):
    return [t for t in norm(s).split('_') if t]


def rel(path, base):
    return os.path.relpath(path, base).replace(os.sep, '/')


def read_lines(path):
    try:
        with open(path, encoding='utf-8', errors='replace') as f:
            return f.read().split('\n')
    except OSError:
        return []


def strip_quotes(v):
    v = v.strip()
    if len(v) >= 2 and v[0] == v[-1] and v[0] in '"\'':
        v = v[1:-1]
    return v


# ----------------------------------------------------------------- config parsers

def strip_yaml_comment(line):
    out, q = [], None
    for i, ch in enumerate(line):
        if q:
            if ch == q:
                q = None
        elif ch in '"\'':
            q = ch
        elif ch == '#' and (i == 0 or line[i - 1] in ' \t'):
            break
        out.append(ch)
    return ''.join(out).rstrip()


def flatten_yaml(lines):
    """Trả list (lineno, doc_idx, dotted_key, value). Parser dòng, xấp xỉ, đủ cho file cấu hình Spring/compose.
    Phần tử list '- x' cho ra (key cha, x); '- k: v' cho ra (cha.k, v)."""
    out = []
    stack = []  # (indent, keypart)
    doc = 0
    block_indent = None
    for no, raw in enumerate(lines, 1):
        if re.match(r'^---\s*$', raw) or re.match(r'^\.\.\.\s*$', raw):
            doc += 1
            stack = []
            block_indent = None
            continue
        if not raw.strip() or raw.lstrip().startswith('#'):
            continue
        ind = len(raw) - len(raw.lstrip(' '))
        if block_indent is not None:
            if ind > block_indent:
                continue
            block_indent = None
        line = strip_yaml_comment(raw)
        if not line.strip():
            continue
        content = line.strip()
        eff = ind
        if content.startswith('- ') or content == '-':
            rest = content[1:]
            content = rest.lstrip()
            eff = ind + 1 + (len(rest) - len(content))
            while stack and stack[-1][0] > ind:
                stack.pop()
        else:
            while stack and stack[-1][0] >= ind:
                stack.pop()
        parent = '.'.join(k for _, k in stack)
        m = re.match(r'^("[^"]+"|\'[^\']+\'|[^:{}\[\]]+?)\s*:(\s+(.*))?$', content) if content else None
        if m and not re.match(r'^[a-z]+://', content):
            key = strip_quotes(m.group(1))
            val = (m.group(3) or '').strip()
            full = (parent + '.' + key) if parent else key
            if val in ('|', '>', '|-', '>-', '|+', '>+'):
                block_indent = eff
                continue
            if val == '':
                stack.append((eff, key))
            else:
                out.append((no, doc, full, strip_quotes(val)))
        elif content:
            # scalar list item
            if content.startswith('[') and content.endswith(']'):
                for part in content[1:-1].split(','):
                    out.append((no, doc, parent, strip_quotes(part)))
            else:
                out.append((no, doc, parent, strip_quotes(content)))
        else:
            pass
    return out


def flatten_properties(lines):
    out = []
    for no, raw in enumerate(lines, 1):
        s = raw.strip()
        if not s or s[0] in '#!':
            continue
        m = re.match(r'^([^=:\s]+)\s*[=:]\s*(.*)$', s) or re.match(r'^([^=:\s]+)\s+(.*)$', s)
        if m:
            out.append((no, 0, m.group(1), m.group(2).strip()))
    return out


def flatten_config(path):
    lines = read_lines(path)
    if path.endswith('.properties'):
        return flatten_properties(lines)
    return flatten_yaml(lines)


# ----------------------------------------------------------------- inventory

def is_compose(name):
    return bool(re.match(r'^(docker-)?compose([.-].*)?\.ya?ml$', name))


def is_spring_config(path, name):
    if not (name.endswith('.yml') or name.endswith('.yaml') or name.endswith('.properties')):
        return False
    if is_compose(name):
        return False
    if '/src/main/resources/' in path or re.match(r'^(application|bootstrap)([-.].*)?\.(ya?ml|properties)$', name):
        return True
    return False


def walk_files(base):
    res = []
    skip = set(RULES['skip_dirs'])
    for dp, dns, fns in os.walk(base):
        keep = []
        for d in dns:
            if d in skip:
                continue
            if d == 'build' and any(os.path.isdir(os.path.join(dp, d, x)) for x in ('classes', 'libs', 'tmp')):
                continue
            keep.append(d)
        dns[:] = sorted(keep)
        for fn in sorted(fns):
            res.append(os.path.join(dp, fn))
    return res


def pom_artifact(lines):
    txt = '\n'.join(lines)
    txt = re.sub(r'<parent>.*?</parent>', '', txt, flags=re.S)
    txt = re.sub(r'<dependencies>.*', '', txt, flags=re.S)
    m = re.search(r'<artifactId>\s*([^<\s]+)\s*</artifactId>', txt)
    return m.group(1) if m else None


def dep_lines(path):
    """(lineno, coordinate) cho dependency trong pom.xml / build.gradle."""
    lines = read_lines(path)
    out = []
    if path.endswith('pom.xml'):
        for no, l in enumerate(lines, 1):
            m = re.search(r'<artifactId>\s*([^<\s]+)\s*</artifactId>', l)
            if m:
                out.append((no, m.group(1)))
    else:
        for no, l in enumerate(lines, 1):
            s = l.strip()
            if s.startswith('//'):
                continue
            m = re.search(r'(compile|implementation|runtime|runtimeOnly|api|compileOnly)\s*\(?\s*[\'"]([^\'"]+)[\'"]', s)
            if m:
                out.append((no, m.group(2)))
    return out


class App:
    def __init__(self, name, use_config_repo):
        self.name = name
        self.base = os.path.join(APPS_DIR, name)
        self.use_config_repo = use_config_repo
        self.files = walk_files(self.base)
        self.modules = {}  # id -> dict(dir, names:set, kind, roles:set)
        self.notes = []
        self.config_cache = {}

    # -------------------------------------------------- M1: modules
    def build_modules(self):
        base = self.base
        for f in self.files:
            r = rel(f, base)
            d = os.path.dirname(r)
            fn = os.path.basename(r)
            if fn in ('pom.xml', 'build.gradle', 'build.gradle.kts'):
                if os.path.isdir(os.path.join(base, d, 'src', 'main')):
                    self._add_module(d, 'build')
            elif fn == 'Dockerfile' or fn.startswith('Dockerfile.'):
                self._add_module(d, 'docker')
        for mid, m in self.modules.items():
            if m['dir'] not in ('', '.'):
                m['names'].add(os.path.basename(m['dir']))
            p = os.path.join(base, m['dir'], 'pom.xml')
            if os.path.exists(p):
                a = pom_artifact(read_lines(p))
                if a:
                    m['names'].add(a)
        # spring.application.name
        for f in self.files:
            r = rel(f, base)
            fn = os.path.basename(r)
            if is_spring_config(r, fn):
                mid = self.owner_module(r)
                if mid is None:
                    continue
                for no, doc, k, v in self.cfg(f):
                    if k.lower() in ('spring.application.name',) and v and '${' not in v:
                        self.modules[mid]['names'].add(v)
        self.compose_services = {}
        for f in self.files:
            r = rel(f, base)
            if is_compose(os.path.basename(r)):
                self._parse_compose(f, r)

    def _add_module(self, d, kind):
        d = '' if d == '.' else d
        if d not in self.modules:
            self.modules[d] = {'dir': d, 'names': set(), 'kind': kind, 'roles': set(), 'mounts': set(), 'images': set()}

    def owner_module(self, r):
        best = None
        for mid, m in self.modules.items():
            if m['kind'] == 'compose_image':
                continue
            d = m['dir']
            if d == '' or r == d or r.startswith(d + '/'):
                if best is None or len(d) > len(self.modules[best]['dir']):
                    best = mid
        # volume mounts of image-only compose services
        for mid, m in self.modules.items():
            for mp in m['mounts']:
                if r == mp or r.startswith(mp + '/'):
                    if best is None or len(mp) > len(self.modules[best]['dir']):
                        best = mid
        return best

    def cfg(self, f):
        if f not in self.config_cache:
            self.config_cache[f] = flatten_config(f)
        return self.config_cache[f]

    def _parse_compose(self, f, r):
        flat = self.cfg(f)
        cdir = os.path.dirname(r)
        has_services = any(k.startswith('services.') for _, _, k, _ in flat)
        svcs = {}
        for no, doc, k, v in flat + [(0, 0, k2, None) for _, _, k2, _ in flat]:
            parts = k.split('.')
            if has_services:
                if len(parts) < 2 or parts[0] != 'services':
                    continue
                svc, rest = parts[1], parts[2:]
            else:
                if any(parts[0].startswith(x) for x in RULES['compose_ignore_top']):
                    continue
                svc, rest = parts[0], parts[1:]
            svcs.setdefault(svc, [])
            if v is not None:
                svcs[svc].append((no, '.'.join(rest), v))
        for svc, items in svcs.items():
            build_ctx = None
            dockerfile = None
            image = None
            names = {svc}
            mounts = set()
            for no, k, v in items:
                if k == 'build' or k == 'build.context':
                    build_ctx = os.path.normpath(os.path.join(cdir, v)).replace(os.sep, '/')
                elif k == 'build.dockerfile':
                    dockerfile = v
                elif k == 'image':
                    image = v
                elif k in ('container_name', 'hostname'):
                    names.add(v)
                elif k == 'volumes':
                    hp = v.split(':')[0]
                    hp = re.sub(r'^\$\{?PWD\}?/', './', hp)
                    if not hp.startswith('/') and not hp.startswith('~') and '$' not in hp:
                        mounts.add(os.path.normpath(os.path.join(cdir, hp)).replace(os.sep, '/'))
            mid = None
            if build_ctx is not None:
                bc = '' if build_ctx == '.' else build_ctx
                cand = [bc]
                if dockerfile:
                    cand.insert(0, os.path.dirname(os.path.normpath(os.path.join(bc, dockerfile))).replace(os.sep, '/'))
                for c in cand:
                    c = '' if c == '.' else c
                    if c in self.modules:
                        mid = c
                        break
                if mid is None and bc and not bc.startswith('..'):
                    self._add_module(bc, 'compose_build')
                    mid = bc
            if mid is None:
                mid = 'compose:' + svc
                if mid not in self.modules:
                    self.modules[mid] = {'dir': mid, 'names': set(), 'kind': 'compose_image', 'roles': set(), 'mounts': set(), 'images': set()}
                if image:
                    img = image.split('@')[0]
                    img = re.sub(r':[^/]*$', '', img)
                    self.modules[mid]['images'].add(img.split('/')[-1])
                    self.modules[mid]['images'].add(img)
                self.modules[mid]['mounts'] |= mounts
            self.modules[mid]['names'] |= names
            self.compose_services.setdefault(svc, set()).add(mid)

    # -------------------------------------------------- roles (provider markers)
    def build_roles(self):
        pm = RULES['provider_markers']
        for f in self.files:
            r = rel(f, self.base)
            fn = os.path.basename(r)
            ext = os.path.splitext(fn)[1]
            mid = self.owner_module(r)
            if mid is None:
                continue
            if ext in RULES['code_ext']:
                txt = '\n'.join(read_lines(f))
                for role, spec in pm.items():
                    for a in spec['annotations']:
                        if re.search(r'@' + a + r'\b', txt):
                            self.modules[mid]['roles'].add(role)
            elif fn in ('pom.xml', 'build.gradle', 'build.gradle.kts'):
                for no, coord in dep_lines(f):
                    for role, spec in pm.items():
                        if any(d in coord for d in spec['deps']):
                            self.modules[mid]['roles'].add(role)
        for mid, m in self.modules.items():
            if m['kind'] == 'compose_image':
                hay = ' '.join(sorted(m['images'] | m['names'])).lower()
                for role, spec in pm.items():
                    if any(k in hay for k in spec['image_or_name']):
                        m['roles'].add(role)

    # -------------------------------------------------- M2: GT node -> module
    def map_nodes(self, gt_nodes):
        gen = set(RULES['generic_name_tokens'])
        self.node2mods = {}
        self.node_level = {}
        self.pseudo = {}  # node -> role (target-only)
        mods_names = {mid: {norm(n) for n in m['names']} for mid, m in self.modules.items()}
        for node in sorted(gt_nodes):
            n = norm(node)
            hits = sorted(mid for mid, ns in mods_names.items() if n in ns)
            lvl = 'M2a_exact'
            if not hits:
                hits = sorted(mid for mid, ns in mods_names.items() if squash(n) in {squash(x) for x in ns})
                lvl = 'M2b_squash'
            if not hits:
                nt = [t for t in n.split('_') if t not in gen]
                if nt:
                    hits = sorted(mid for mid, ns in mods_names.items()
                                  if any([t for t in x.split('_') if t not in gen] == nt for x in ns))
                lvl = 'M2c_generic_tokens'
            if not hits:
                nt = set(t for t in n.split('_') if t not in gen)
                if nt:
                    hits = sorted(mid for mid, ns in mods_names.items()
                                  if any(nt <= set(x.split('_')) for x in ns))
                    if len(hits) > 1:
                        self.notes.append('M2d nhiều ứng viên cho %s: %s -> bỏ' % (node, hits))
                        hits = []
                lvl = 'M2d_token_subset'
            if hits:
                # nhiều module cùng tên (vd hai compose file) -> giữ tất cả
                self.node2mods[node] = hits
                self.node_level[node] = lvl
            else:
                role = None
                for rname, spec in RULES['provider_markers'].items():
                    if any(k in n for k in spec['image_or_name']):
                        role = rname
                        break
                if role:
                    self.pseudo[node] = role
                    self.node_level[node] = 'M3_pseudo_target:' + role
                else:
                    self.node_level[node] = 'unmapped'
        self.mod2nodes = {}
        for node, mids in self.node2mods.items():
            for mid in mids:
                self.mod2nodes.setdefault(mid, set()).add(node)
        # alias table: tên -> node
        self.alias = {}
        for node, mids in self.node2mods.items():
            names = {norm(node)}
            for mid in mids:
                names |= {norm(x) for x in self.modules[mid]['names']}
            for a in names:
                self.alias.setdefault(a, set()).add(node)
        # ports
        self.ports = {}
        for f in self.files:
            r = rel(f, self.base)
            fn = os.path.basename(r)
            mid = self.owner_module(r)
            if is_spring_config(r, fn) and mid in self.mod2nodes:
                for no, doc, k, v in self.cfg(f):
                    if k.lower() == 'server.port' and re.match(r'^\d+$', v):
                        for node in self.mod2nodes[mid]:
                            self.ports.setdefault(v, set()).add(node)
            if is_compose(fn):
                pass
        for svc, mids in self.compose_services.items():
            pass
        for f in self.files:
            r = rel(f, self.base)
            if not is_compose(os.path.basename(r)):
                continue
            for svc, k, v, no in self._compose_items(f):
                if k == 'ports':
                    m = re.match(r'^(?:[\d.]+:)?(\d+):(\d+)', v)
                    if m:
                        for node in self._svc_nodes(svc):
                            self.ports.setdefault(m.group(1), set()).add(node)

    def _compose_items(self, f):
        flat = self.cfg(f)
        has_services = any(k.startswith('services.') for _, _, k, _ in flat)
        for no, doc, k, v in flat:
            parts = k.split('.')
            if has_services:
                if len(parts) < 2 or parts[0] != 'services':
                    continue
                svc, rest = parts[1], parts[2:]
            else:
                if any(parts[0].startswith(x) for x in RULES['compose_ignore_top']):
                    continue
                svc, rest = parts[0], parts[1:]
            yield svc, '.'.join(rest), v, no

    def _svc_nodes(self, svc):
        out = set()
        for mid in self.compose_services.get(svc, ()):
            out |= self.mod2nodes.get(mid, set())
        return out

    # -------------------------------------------------- target resolution
    def role_nodes(self, role):
        out = set()
        for mid, m in self.modules.items():
            if role in m['roles']:
                out |= self.mod2nodes.get(mid, set())
        for node, r in self.pseudo.items():
            if r == role:
                out.add(node)
        if not out:
            # tên node chứa từ khóa vai trò (vd 'eureka', 'zipkin')
            kws = RULES['provider_markers'].get(role, {}).get('image_or_name', [])
            for node in self.node2mods:
                if any(k in norm(node) for k in kws):
                    out.add(node)
        return out

    def resolve_host(self, host, port, kind_role):
        """Trả (nodes:set, cách_giải)."""
        h = host.lower().strip('[]')
        if h in RULES['local_hosts'] or re.match(r'^\d+\.\d+\.\d+\.\d+$', h):
            if port and port in self.ports and len(self.ports[port]) == 1:
                return set(self.ports[port]), 'R2_port:' + port
            if kind_role:
                rn = self.role_nodes(kind_role)
                if len(rn) == 1:
                    return rn, 'R4_role_fallback:' + kind_role
            return set(), 'unresolved_local'
        a = norm(h.split('.')[0]) if not re.search(r'\.[a-z]{2,}$', h) or h.endswith('.local') else norm(h)
        for cand in (norm(h), a, squash(h)):
            if cand in self.alias and len(self.alias[cand]) == 1:
                return set(self.alias[cand]), 'R1_alias'
        for cand_alias, nodes in sorted(self.alias.items()):
            if squash(cand_alias) == squash(h) and len(nodes) == 1:
                return set(nodes), 'R1_alias_squash'
        if '.' in h and re.search(r'\.[a-z]{2,}$', h):
            ext = self.role_nodes('external') if 'github' not in h else (self.role_nodes('github') or self.role_nodes('external'))
            if len(ext) == 1:
                return ext, 'R5_external_host'
            return set(), 'unresolved_external'
        if kind_role:
            rn = self.role_nodes(kind_role)
            if len(rn) == 1 and '{' in h:
                return rn, 'R4_role_fallback:' + kind_role
        return set(), 'unresolved_name'

    def resolve_role(self, role):
        rn = self.role_nodes(role) if role else set()
        if len(rn) == 1:
            return rn, 'R3_role:' + role
        return set(), ('ambiguous_role:' if rn else 'no_role_node:') + str(role)


# ----------------------------------------------------------------- evidence extraction

URL_RE = re.compile(r'(?i)\b([a-z][a-z0-9+.-]*)://(?:[^@/\s"\'<>]*@)?(\[[^\]]+\]|[A-Za-z0-9_.${}-]+)(?::(\d+))?')
HOSTPORT_RE = re.compile(r'^([A-Za-z0-9_.-]+)(?::(\d+))?$')


def resolve_placeholders(v, lookup, depth=0):
    for _ in range(6):
        m = re.search(r'\$\{([^${}]*)\}', v)
        if not m:
            break
        inner = m.group(1)
        if ':' in inner:
            k, d = inner.split(':', 1)
        else:
            k, d = inner, None
        val = lookup(k)
        if val is None:
            val = d if d is not None else 'UNRESOLVED'
        v = v[:m.start()] + val + v[m.end():]
    return v


def key_kind(key):
    kl = key.lower()
    for sub, kind in RULES['key_kind']:
        if sub in kl:
            return kind
    return 'generic'


KIND_ROLE = {'discovery': 'discovery', 'config': 'config', 'zipkin': 'zipkin', 'kafka': 'kafka', 'zookeeper': 'zookeeper',
             'rabbit': 'rabbit', 'mongo': 'mongo', 'redis': 'redis', 'logstash': 'logstash', 'elasticsearch': 'elasticsearch',
             'auth': 'auth', 'admin': 'admin'}


def strip_code_comments(lines):
    out = []
    inblock = False
    for l in lines:
        res = ''
        i = 0
        q = None
        while i < len(l):
            if inblock:
                j = l.find('*/', i)
                if j < 0:
                    i = len(l)
                    break
                inblock = False
                i = j + 2
                continue
            ch = l[i]
            if q:
                res += ch
                if ch == '\\' and i + 1 < len(l):
                    res += l[i + 1]
                    i += 2
                    continue
                if ch == q:
                    q = None
                i += 1
                continue
            if ch in '"\'':
                q = ch
                res += ch
                i += 1
                continue
            if l.startswith('//', i):
                break
            if l.startswith('/*', i):
                inblock = True
                i += 2
                continue
            res += ch
            i += 1
        out.append(res)
    return out


class Extractor:
    def __init__(self, app):
        self.app = app
        self.hits = []
        self.unowned = 0
        self.unresolved = []

    def add(self, callers, file, line, kind, raw, targets, how, tier, src):
        if not callers:
            self.unowned += 1
            return
        if not targets:
            self.unresolved.append({'callers': sorted(callers), 'file': file, 'line': line, 'kind': kind, 'raw': raw, 'how': how, 'src': src})
            return
        for c in sorted(callers):
            for t in sorted(targets):
                if c == t:
                    continue
                self.hits.append({'caller': c, 'target': t, 'file': file, 'line': line, 'kind': kind,
                                  'raw': raw[:160], 'how': how, 'tier': tier, 'src': src})

    # ---- module config lookup for placeholders
    def lookup_fn(self, mid):
        app = self.app
        def lk(key):
            for f in app.files:
                r = rel(f, app.base)
                if app.owner_module(r) == mid and is_spring_config(r, os.path.basename(r)):
                    for no, doc, k, v in app.cfg(f):
                        if k == key and v and '${' + key not in v:
                            return v
            return None
        return lk

    # ---- E1 config key/value
    def config_pairs(self, callers, file, pairs, tier, src, lookup, kind_prefix=''):
        app = self.app
        ign = RULES['ignore_key_substrings']
        suffixes = set(RULES['host_key_suffixes'])
        routes = {}
        for no, doc, key, val in pairs:
            kl = key.lower()
            if any(s in kl for s in ign):
                if 'spring.cloud.config.server.git.uri' not in kl:
                    continue
            kind = key_kind(key)
            v = resolve_placeholders(val, lookup)
            # E1g git repo của config server
            if re.search(r'config\.server\.git\.uri$', kl) or kl.endswith('config_server_git_uri'):
                t, how = app.resolve_role('github')
                self.add(callers, file, no, kind_prefix + 'git_repo_uri', val, t, how, tier, src)
                continue
            if re.search(r'native[._-]search[._-]locations', kl):
                continue
            # E1z route Zuul
            m = re.match(r'^zuul\.routes\.([^.]+)(?:\.(.+))?$', key, re.I)
            if m:
                rname, sub = m.group(1), (m.group(2) or '').lower()
                routes.setdefault(rname, {})[sub] = (no, v, val)
                continue
            if re.search(r'gateway\..*routes.*uri$', kl):
                mm = re.match(r'^lb://([^/\s]+)', v)
                if mm:
                    t, how = app.resolve_host(mm.group(1), None, None)
                    self.add(callers, file, no, kind_prefix + 'gateway_route_lb', val, t, how, tier, src)
                    continue
            # ribbon listOfServers: tên client là tên service
            m = re.match(r'^([^.]+)\.ribbon\.listofservers$', kl)
            if m:
                t, how = app.resolve_host(m.group(1), None, None)
                self.add(callers, file, no, kind_prefix + 'ribbon_client', key, t, how, tier, src)
            role = KIND_ROLE.get(kind)
            found = False
            # JDBC
            for mm in re.finditer(r'jdbc:([a-z0-9]+):(?://)?(?:[^@/\s]*@)?([A-Za-z0-9_.${}-]+)(?::(\d+))?', v, re.I):
                scheme = mm.group(1).lower()
                srole = RULES['jdbc_scheme_role'].get(scheme, None)
                if scheme in ('h2', 'hsqldb'):
                    found = True
                    continue
                t, how = app.resolve_host(mm.group(2), mm.group(3), srole)
                self.add(callers, file, no, kind_prefix + 'jdbc:' + scheme, val, t, how, tier, src)
                found = True
            if found:
                continue
            for mm in URL_RE.finditer(v):
                scheme = mm.group(1).lower()
                if scheme in ('file', 'classpath', 'jdbc'):
                    continue
                host, port = mm.group(2), mm.group(3)
                srole = role
                if scheme in ('mongodb', 'mongodb+srv'):
                    srole = 'mongo'
                elif scheme in ('redis', 'rediss'):
                    srole = 'redis'
                elif scheme in ('amqp', 'amqps'):
                    srole = 'rabbit'
                t, how = app.resolve_host(host, port, srole)
                self.add(callers, file, no, kind_prefix + 'config_url:' + kind, val, t, how, tier, src)
                found = True
            if found:
                continue
            last = kl.split('.')[-1].replace('_', '-') if '.' in kl else kl.split('_')[-1]
            if last in suffixes or last.replace('-', '') in suffixes:
                for part in v.split(','):
                    part = part.strip()
                    mm = HOSTPORT_RE.match(part)
                    if not mm or not part or part.isdigit() or part.lower() in ('true', 'false', 'none', 'unresolved'):
                        continue
                    t, how = app.resolve_host(mm.group(1), mm.group(2), role)
                    self.add(callers, file, no, kind_prefix + 'config_host:' + kind, val, t, how, tier, src)
        for rname, d in sorted(routes.items()):
            if 'url' in d:
                no, v, val = d['url']
                for mm in URL_RE.finditer(v):
                    t, how = app.resolve_host(mm.group(2), mm.group(3), None)
                    self.add(callers, file, no, kind_prefix + 'zuul_route_url', val, t, how, tier, src)
            elif 'serviceid' in d or 'service-id' in d or 'service_id' in d:
                no, v, val = d.get('serviceid') or d.get('service-id') or d.get('service_id')
                t, how = app.resolve_host(v, None, None)
                self.add(callers, file, no, kind_prefix + 'zuul_route_serviceId', val, t, how, tier, src)
            elif 'location' in d:
                no, v, val = d['location']
                mm = URL_RE.search(v)
                t, how = (app.resolve_host(mm.group(2), mm.group(3), None) if mm else app.resolve_host(v, None, None))
                self.add(callers, file, no, kind_prefix + 'zuul_route_location', val, t, how, tier, src)
            else:
                no = min(x[0] for x in d.values())
                t, how = app.resolve_host(rname, None, None)
                self.add(callers, file, no, kind_prefix + 'zuul_route_name', 'zuul.routes.' + rname, t, how, tier, src)

    # ---- E2 code
    def code_file(self, callers, f, r, mid, src):
        app = self.app
        lines = strip_code_comments(read_lines(f))
        txt = '\n'.join(lines)
        lookup = self.lookup_fn(mid)
        # E2-doc: file Swagger/OpenAPI chứa URL liên hệ/license -> không giải về host ngoài
        doc_file = any(mk in txt for mk in RULES['doc_file_markers'])
        for no, l in enumerate(lines, 1):
            for lit in re.findall(r'"((?:[^"\\]|\\.)*)"', l):
                for mm in URL_RE.finditer(lit):
                    scheme = mm.group(1).lower()
                    if scheme not in ('http', 'https', 'lb', 'ws', 'wss', 'amqp', 'mongodb', 'redis'):
                        continue
                    host = resolve_placeholders(mm.group(2), lookup)
                    t, how = app.resolve_host(host, mm.group(3), None)
                    if doc_file and how == 'R5_external_host':
                        continue
                    self.add(callers, r, no, 'code_url:' + scheme, lit, t, how, 'explicit', src)
            for a, role in RULES['consumer_annotations'].items():
                if re.search(r'@' + a + r'\b', l):
                    t, how = app.resolve_role(role)
                    self.add(callers, r, no, 'annotation:' + a, l.strip(), t, how, 'marker', src)
            for tok, role in RULES['consumer_code_tokens'].items():
                if re.search(r'\b' + tok + r'\b', l) and not l.strip().startswith('import '):
                    t, how = app.resolve_role(role)
                    self.add(callers, r, no, 'api:' + tok, l.strip(), t, how, 'marker', src)
                    break
            for tok in RULES['stream_tokens']:
                if re.search(r'@' + tok + r'\b', l):
                    role = self.binder_role(mid)
                    t, how = app.resolve_role(role) if role else (set(), 'no_binder_dep')
                    self.add(callers, r, no, 'stream:' + tok, l.strip(), t, how, 'marker', src)
        # FeignClient (có thể nhiều dòng)
        for mm in re.finditer(r'@FeignClient\s*\(([^)]*)\)', txt, re.S):
            no = txt[:mm.start()].count('\n') + 1
            args = mm.group(1)
            name = None
            m2 = re.search(r'\b(?:name|value|serviceId)\s*=\s*"([^"]+)"', args) or re.match(r'\s*"([^"]+)"', args)
            if m2:
                name = resolve_placeholders(m2.group(1), lookup)
            m3 = re.search(r'\burl\s*=\s*"([^"]+)"', args)
            if m3:
                u = resolve_placeholders(m3.group(1), lookup)
                mu = URL_RE.search(u)
                if mu:
                    t, how = app.resolve_host(mu.group(2), mu.group(3), None)
                    self.add(callers, r, no, 'feign_url', args.strip(), t, how, 'explicit', src)
                    continue
            if name:
                t, how = app.resolve_host(name, None, None)
                self.add(callers, r, no, 'feign_name', args.strip(), t, how, 'explicit', src)

    def binder_role(self, mid):
        for f in self.app.files:
            r = rel(f, self.app.base)
            if os.path.basename(r) in ('pom.xml', 'build.gradle', 'build.gradle.kts') and self.app.owner_module(r) == mid:
                for no, c in dep_lines(f):
                    if 'kafka' in c and 'stream' in c:
                        return 'kafka'
                    if 'rabbit' in c and 'stream' in c:
                        return 'rabbit'
        return None

    # ---- E3 dependencies
    def deps_file(self, callers, f, r, src):
        for no, coord in dep_lines(f):
            for sub, role in RULES['consumer_deps']:
                if sub in coord:
                    if role:
                        t, how = self.app.resolve_role(role)
                        self.add(callers, r, no, 'dependency:' + sub, coord, t, how, 'marker', src)
                    break

    # ---- E4 compose
    def compose_file(self, f, r):
        app = self.app
        lookup = lambda k: None
        for svc, k, v, no in app._compose_items(f):
            callers = app._svc_nodes(svc)
            kl = k.lower()
            if kl in ('links', 'external_links'):
                tgt = v.split(':')[0]
                t = app._svc_nodes(tgt)
                how = 'R0_compose_service'
                if not t:
                    t, how = app.resolve_host(tgt, None, None)
                self.add(callers, r, no, 'compose_links', v, t, how, 'compose', 'app')
            elif kl == 'depends_on' or (kl.startswith('depends_on.') and kl.count('.') == 2 and kl.endswith('.condition')):
                tgt = v if kl == 'depends_on' else k.split('.')[1]
                t = app._svc_nodes(tgt)
                how = 'R0_compose_service'
                if not t:
                    t, how = app.resolve_host(tgt, None, None)
                self.add(callers, r, no, 'compose_depends_on', tgt, t, how, 'compose', 'app')
            elif kl.startswith('environment'):
                if kl == 'environment' and '=' in v:
                    ek, ev = v.split('=', 1)
                elif kl.startswith('environment.'):
                    ek, ev = k.split('.', 1)[1], v
                else:
                    continue
                dotted = ek.lower().replace('__', '-').replace('_', '.')
                self.config_pairs(callers, r, [(no, 0, dotted, strip_quotes(ev))], 'compose', 'app', lookup, 'compose_env:')
            elif kl.startswith('logging.options.') and kl.endswith('-address'):
                mm = URL_RE.search(v)
                if mm:
                    t, how = app.resolve_host(mm.group(2), mm.group(3), 'logstash')
                    self.add(callers, r, no, 'compose_logging_driver', v, t, how, 'compose', 'app')

    # ---- E5 other text config (nginx/apache/logstash/logback)
    def misc_file(self, callers, f, r, src):
        app = self.app
        fn = os.path.basename(r)
        for no, l in enumerate(read_lines(f), 1):
            s = l.strip()
            if s.startswith('#') or s.startswith('<!--'):
                continue
            if fn.endswith('.conf') or fn.endswith('.config'):
                m = re.search(r'(proxy_pass|ProxyPass(?:Reverse)?|BalancerMember)\s+(\S+\s+)?(\S+)', s)
                if m:
                    for mm in URL_RE.finditer(s):
                        if mm.group(1).lower() in ('http', 'https', 'ajp', 'ws'):
                            t, how = app.resolve_host(mm.group(2), mm.group(3), None)
                            self.add(callers, r, no, 'proxy_conf', s, t, how, 'explicit', src)
                m = re.search(r'hosts\s*=>\s*\[?\s*"([^"]+)"', s)
                if m:
                    hp = m.group(1)
                    mu = URL_RE.search(hp)
                    host, port = (mu.group(2), mu.group(3)) if mu else (HOSTPORT_RE.match(hp).groups() if HOSTPORT_RE.match(hp) else (None, None))
                    if host:
                        t, how = app.resolve_host(host, port, 'elasticsearch')
                        self.add(callers, r, no, 'logstash_output', s, t, how, 'explicit', src)
            elif fn.endswith('.xml'):
                for tag in ('destination', 'remoteHost', 'host'):
                    m = re.search(r'<' + tag + r'>\s*([^<\s]+)\s*</' + tag + '>', s)
                    if m:
                        v = resolve_placeholders(m.group(1), lambda k: None)
                        mm = HOSTPORT_RE.match(v) or None
                        mu = URL_RE.search(v)
                        host, port = (mu.group(2), mu.group(3)) if mu else (mm.groups() if mm else (None, None))
                        if host:
                            t, how = app.resolve_host(host, port, 'logstash')
                            self.add(callers, r, no, 'logback_appender', s, t, how, 'explicit', src)

    # ---- run over app files
    def run_app(self):
        app = self.app
        for f in app.files:
            r = rel(f, app.base)
            fn = os.path.basename(r)
            ext = os.path.splitext(fn)[1]
            if is_compose(fn):
                self.compose_file(f, r)
                continue
            mid = app.owner_module(r)
            # file trong thư mục native search-location của config server -> chủ theo tên file
            callers = None
            native = False
            if mid is not None and 'config' in app.modules[mid]['roles'] and is_spring_config(r, fn):
                callers = self.native_owner(mid, r)
                native = callers is not None
            if callers is None:
                callers = set(app.mod2nodes.get(mid, set())) if mid is not None else set()
            if ext in RULES['code_ext']:
                self.code_file(callers, f, r, mid, 'app')
            elif fn in ('pom.xml', 'build.gradle', 'build.gradle.kts'):
                self.deps_file(callers, f, r, 'app')
            elif is_spring_config(r, fn) or re.match(r'^prometheus.*\.ya?ml$', fn):
                n0 = len(self.hits)
                self.config_pairs(callers, r, app.cfg(f), 'explicit', 'app', self.lookup_fn(mid))
                if native and is_shared_name(fn):
                    for h in self.hits[n0:]:
                        h['shared'] = True
            elif fn.endswith('.conf') or fn.endswith('.config') or (fn.endswith('.xml') and fn.startswith('logback')):
                self.misc_file(callers, f, r, 'app')

    def native_owner(self, mid, r):
        """E6: file cấu hình nằm trong search-location native của config server (classpath:/shared, file:...)."""
        app = self.app
        locs = []
        for f in app.files:
            rr = rel(f, app.base)
            if app.owner_module(rr) == mid and is_spring_config(rr, os.path.basename(rr)):
                for no, doc, k, v in app.cfg(f):
                    if re.search(r'search[-_]?locations', k, re.I):
                        for part in v.split(','):
                            part = part.strip()
                            m = re.match(r'^classpath:/?(.*?)/?$', part)
                            if m:
                                locs.append((app.modules[mid]['dir'] + '/src/main/resources/' + m.group(1)).rstrip('/'))
        for loc in locs:
            if r.startswith(loc + '/'):
                return self.owner_by_filename(os.path.basename(r))
        return None

    def owner_by_filename(self, fn):
        app = self.app
        stem = re.sub(r'\.(ya?ml|properties)$', '', fn)
        if stem in ('application', 'bootstrap'):
            return set(self.config_clients)
        parts = stem.split('-')
        for i in range(len(parts), 0, -1):
            cand = '-'.join(parts[:i])
            for key in (norm(cand), squash(cand)):
                if key in app.alias and len(app.alias[key]) == 1:
                    return set(app.alias[key])
            for a, nodes in sorted(app.alias.items()):
                if squash(a) == squash(cand) and len(nodes) == 1:
                    return set(nodes)
        return set()

    def compute_config_clients(self):
        """Node là config client: có spring.cloud.config.uri hoặc dependency config client."""
        app = self.app
        cl = set()
        for f in app.files:
            r = rel(f, app.base)
            fn = os.path.basename(r)
            mid = app.owner_module(r)
            if mid not in app.mod2nodes:
                continue
            if is_spring_config(r, fn):
                if any(k.lower().startswith('spring.cloud.config.uri') or k.lower() == 'spring.cloud.config.discovery.enabled'
                       for _, _, k, _ in app.cfg(f)):
                    cl |= app.mod2nodes[mid]
            elif fn in ('pom.xml', 'build.gradle', 'build.gradle.kts'):
                if any(('starter-config' in c or 'config-client' in c) for _, c in dep_lines(f)):
                    cl |= app.mod2nodes[mid]
        cfgsrv = app.role_nodes('config')
        self.config_clients = sorted(cl - cfgsrv)

    def run_config_repo(self, repo_dir, label, search_paths=()):
        # CR4: chỉ file ở gốc repo và trong search-paths
        for f in walk_files(repo_dir):
            r = rel(f, repo_dir)
            fn = os.path.basename(r)
            d = os.path.dirname(r)
            if d and d not in [sp.strip('/') for sp in search_paths]:
                continue
            if not (fn.endswith('.yml') or fn.endswith('.yaml') or fn.endswith('.properties')):
                continue
            callers = self.owner_by_filename(fn)
            n0 = len(self.hits)
            self.config_pairs(callers, label + ':' + r, flatten_config(f), 'explicit', 'config_repo', lambda k: None)
            if is_shared_name(fn):
                for h in self.hits[n0:]:
                    h['shared'] = True


def is_shared_name(fn):
    return re.sub(r'\.(ya?ml|properties)$', '', fn) in ('application', 'bootstrap')


def filter_shared(hits):
    """S-shared (thêm sau khi xem dev callista): hit từ file cấu hình dùng chung (application.yml của config repo /
    native search-location) gán cho mọi config client; chỉ giữ nếu cùng cặp (caller,target) có hit tier marker
    (dependency/annotation) xác nhận client thật sự dùng kênh đó."""
    marker_pairs = {(h['caller'], h['target']) for h in hits if h['tier'] == 'marker'}
    return [h for h in hits if not h.get('shared') or (h['caller'], h['target']) in marker_pairs]


# ----------------------------------------------------------------- topic edges (E7)

def topic_hits(app, ex):
    """Topic Kafka/Rabbit dùng chung: producer (send("t")) và consumer (@KafkaListener(topics="t")) -> cạnh producer->consumer (tier marker, kind topic_shared)."""
    prod, cons = {}, {}
    for f in app.files:
        r = rel(f, app.base)
        if os.path.splitext(r)[1] not in RULES['code_ext']:
            continue
        mid = app.owner_module(r)
        nodes = app.mod2nodes.get(mid, set())
        for no, l in enumerate(strip_code_comments(read_lines(f)), 1):
            for m in re.finditer(r'@(?:KafkaListener|RabbitListener)\s*\([^)]*?(?:topics|queues)\s*=\s*\{?\s*"([^"]+)"', l):
                for n in nodes:
                    cons.setdefault(m.group(1), []).append((n, r, no))
            for m in re.finditer(r'(?:kafkaTemplate|KafkaTemplate|rabbitTemplate|amqpTemplate)\s*\.\s*(?:send|convertAndSend)\s*\(\s*"([^"]+)"', l):
                for n in nodes:
                    prod.setdefault(m.group(1), []).append((n, r, no))
    for t in sorted(set(prod) & set(cons)):
        for (pn, pr, pno) in sorted(prod[t]):
            for (cn, cr, cno) in sorted(cons[t]):
                ex.add({pn}, pr, pno, 'topic_shared', 'topic=%s consumer=%s:%d' % (t, cr, cno), {cn}, 'R6_topic', 'marker', 'app')


# ----------------------------------------------------------------- scoring

def gt_file_for(app_dir):
    for fn in sorted(os.listdir(GT_DIR)):
        if fn.lower() == (app_dir + '.json').lower():
            return os.path.join(GT_DIR, fn)
    return None


def config_repo_dirs(app_dir):
    man = os.path.join(CFG_REPOS_DIR, 'manifest.json')
    if not os.path.exists(man):
        return []
    m = json.load(open(man))
    out = []
    for e in m.get('repos', []):
        if e['app'] == app_dir and e.get('status') == 'ok':
            out.append((os.path.join(CFG_REPOS_DIR, e['dir']), e['repo'] + '@' + e['sha'][:7], tuple(e.get('search_paths', []))))
    return sorted(out)


def verify_app(app_dir, use_cfg):
    gtf = gt_file_for(app_dir)
    gt = json.load(open(gtf))
    app = App(app_dir, use_cfg)
    app.build_modules()
    app.build_roles()
    app.map_nodes(list(gt['nodes'].keys()))
    ex = Extractor(app)
    ex.compute_config_clients()
    ex.run_app()
    topic_hits(app, ex)
    cfg_used = []
    if use_cfg:
        for d, label, sps in config_repo_dirs(app_dir):
            ex.run_config_repo(d, label, sps)
            cfg_used.append(label)
    n_shared_dropped = len(ex.hits) - len(filter_shared(ex.hits))
    hits = sorted(filter_shared(ex.hits), key=lambda h: (h['caller'], h['target'], h['tier'], h['file'], h['line'], h['kind'], h['raw']))
    # dedupe
    seen, uniq = set(), []
    for h in hits:
        k = (h['caller'], h['target'], h['file'], h['line'], h['kind'])
        if k not in seen:
            seen.add(k)
            uniq.append(h)
    hits = uniq
    by = {}
    for h in hits:
        by.setdefault((h['caller'], h['target']), []).append(h)
    mapped = set(app.node2mods) | set(app.pseudo)
    strong = lambda hs: [h for h in hs if h['tier'] in ('explicit', 'marker')]
    edges = []
    gt_pairs = set()
    for e in gt['edges']:
        a, b = e['edge'].split('->')
        gt_pairs.add(frozenset((a, b)))
        fwd = by.get((a, b), [])
        rev = by.get((b, a), [])
        if a not in mapped or b not in mapped:
            st = 'unmapped_node'
        elif strong(fwd):
            st = 'verified'
        elif strong(rev):
            st = 'reverse_only'
        elif fwd or rev:
            st = 'weak_only'
        else:
            st = 'no_evidence'
        sub = ''
        if st == 'verified':
            sub = 'explicit' if any(h['tier'] == 'explicit' for h in fwd) else 'marker_only'
            if all(h['src'] == 'config_repo' for h in strong(fwd)):
                sub += '+config_repo_only'
        elif st == 'weak_only':
            sub = 'fwd' if fwd else 'rev'
            kinds = {h['kind'] for h in (fwd or rev)}
            sub += ':addr' if any(not k.startswith('compose_links') and not k.startswith('compose_depends_on') for k in kinds) else ':links'
        edges.append({'edge': e['edge'], 'gt_rule': e['rule'], 'status': st, 'detail': sub,
                      'unmapped': sorted(x for x in (a, b) if x not in mapped),
                      'hits_fwd': strong(fwd)[:6] + [h for h in fwd if h['tier'] == 'compose'][:3],
                      'hits_rev': strong(rev)[:6] + [h for h in rev if h['tier'] == 'compose'][:3]})
    edges.sort(key=lambda x: x['edge'])
    extra = []
    for (c, t), hs in sorted(by.items()):
        if frozenset((c, t)) in gt_pairs or not strong(hs):
            continue
        if c in gt['nodes'] and t in gt['nodes']:
            extra.append({'edge': c + '->' + t, 'kinds': sorted({h['kind'] for h in strong(hs)}),
                          'example': strong(hs)[0]['file'] + ':' + str(strong(hs)[0]['line'])})
    mapping = {n: {'level': app.node_level.get(n), 'modules': app.node2mods.get(n, []),
                   'names': sorted({x for mid in app.node2mods.get(n, []) for x in app.modules[mid]['names']}),
                   'roles': sorted({x for mid in app.node2mods.get(n, []) for x in app.modules[mid]['roles']})}
               for n in sorted(gt['nodes'])}
    return {'app': app_dir, 'use_config_repo': use_cfg, 'config_repos_used': cfg_used,
            'node_mapping': mapping, 'notes': sorted(app.notes), 'config_clients': ex.config_clients,
            'edges': edges, 'extra_code_edges': extra, 'n_hits': len(hits), 'n_shared_dropped': n_shared_dropped, 'unowned_hits': ex.unowned,
            'unresolved_sample': sorted(ex.unresolved, key=lambda u: (u['file'], u['line'], u['kind']))[:40],
            'n_unresolved': len(ex.unresolved), 'hits': hits}


def summarize(results, label, fn_records):
    lines = []
    tot = {}
    amb = {'total': 0, 'resolved_fwd': 0, 'resolved_rev': 0}
    lines.append('== %s' % label)
    lines.append('%-52s %4s %4s %4s %4s %4s %4s | %s' % ('app', 'GT', 'ver', 'rev', 'weak', 'none', 'unm', 'extra'))
    for r in results:
        c = {}
        for e in r['edges']:
            c[e['status']] = c.get(e['status'], 0) + 1
            if e['gt_rule'] == 'ambiguous':
                amb['total'] += 1
                if e['status'] == 'verified' and not [h for h in e['hits_rev'] if h['tier'] != 'compose']:
                    amb['resolved_fwd'] += 1
                elif e['status'] == 'reverse_only':
                    amb['resolved_rev'] += 1
                elif e['status'] == 'weak_only':
                    amb['weak_' + e['detail'].split(':')[0]] = amb.get('weak_' + e['detail'].split(':')[0], 0) + 1
        for k, v in c.items():
            tot[k] = tot.get(k, 0) + v
        tot['GT'] = tot.get('GT', 0) + len(r['edges'])
        tot['extra'] = tot.get('extra', 0) + len(r['extra_code_edges'])
        lines.append('%-52s %4d %4d %4d %4d %4d %4d | %d' % (r['app'], len(r['edges']), c.get('verified', 0), c.get('reverse_only', 0),
                     c.get('weak_only', 0), c.get('no_evidence', 0), c.get('unmapped_node', 0), len(r['extra_code_edges'])))
    lines.append('%-52s %4d %4d %4d %4d %4d %4d | %d' % ('TOTAL', tot.get('GT', 0), tot.get('verified', 0), tot.get('reverse_only', 0),
                 tot.get('weak_only', 0), tot.get('no_evidence', 0), tot.get('unmapped_node', 0), tot.get('extra', 0)))
    lines.append('ambiguous GT pairs: %d; code (explicit/marker) chọn chiều GT: %d; chỉ thấy chiều ngược: %d; chỉ compose cùng chiều GT: %d; chỉ compose chiều ngược: %d'
                 % (amb['total'], amb['resolved_fwd'], amb['resolved_rev'], amb.get('weak_fwd', 0), amb.get('weak_rev', 0)))
    det = {}
    for r in results:
        for e in r['edges']:
            if e['detail']:
                det[(e['status'], e['detail'])] = det.get((e['status'], e['detail']), 0) + 1
    lines.append('detail: ' + ', '.join('%s/%s=%d' % (k[0], k[1], v) for k, v in sorted(det.items())))
    # Code2DFD FN C1/C6
    if fn_records is not None:
        apps = {r['app'].lower(): r for r in results}
        cnt = {}
        for rec in fn_records:
            if rec.get('ver') != 'current':
                continue
            cause = rec['cause']
            grp = 'C1' if cause.startswith('C1') else ('C6' if cause.startswith('C6') else None)
            if grp is None:
                continue
            r = apps.get(rec['app'].lower())
            if r is None:
                continue
            a, b = rec['edge'].split('->')
            found = 'no'
            for e in r['edges']:
                x, y = e['edge'].split('->')
                if {x, y} == {a, b}:
                    found = e['status']
            key = (cause, found)
            cnt[key] = cnt.get(key, 0) + 1
        lines.append('Code2DFD FN (current) theo nhóm -> status của cặp tương ứng trong GT sạch:')
        for k, v in sorted(cnt.items()):
            lines.append('   %-32s %-14s %d' % (k[0], k[1], v))
    return lines, tot


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--apps', default='dev')
    ap.add_argument('--no-config-repo', action='store_true')
    ap.add_argument('--tag', default=None)
    a = ap.parse_args()
    all_apps = sorted(d for d in os.listdir(APPS_DIR) if os.path.isdir(os.path.join(APPS_DIR, d)))
    if a.apps == 'dev':
        apps = DEV_APPS
    elif a.apps == 'test':
        apps = [x for x in all_apps if x not in DEV_APPS]
    else:
        apps = a.apps.split(',')
    use_cfg = not a.no_config_repo
    tag = a.tag or ('%s_%s' % (a.apps if a.apps in ('dev', 'test') else 'custom', 'cfg' if use_cfg else 'nocfg'))
    od = os.path.join(OUT_DIR, tag)
    os.makedirs(od, exist_ok=True)
    results = []
    for app_dir in sorted(apps):
        res = verify_app(app_dir, use_cfg)
        results.append(res)
        with open(os.path.join(od, app_dir + '.json'), 'w') as f:
            json.dump(res, f, indent=1, ensure_ascii=False, sort_keys=True)
    fn_records = json.load(open(FN_FILE)) if os.path.exists(FN_FILE) else None
    lines, tot = summarize(results, tag, fn_records)
    with open(os.path.join(od, 'summary.txt'), 'w') as f:
        f.write('\n'.join(lines) + '\n')
    print('\n'.join(lines))


if __name__ == '__main__':
    main()
