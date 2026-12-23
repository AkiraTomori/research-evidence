"""V2: bộ kiểm Spring của nhóm (../../spring-verifier/scripts/spring_verifier.py + rules.json), chạy NGUYÊN TRẠNG.
Luật đã đóng băng từ microSecEnD (prereg_sha256.txt bên spring-verifier); file này không sửa luật, chỉ:
- trỏ APPS_DIR / GT_DIR sang thư mục tạm chứa repo và sơ đồ đổi sang định dạng microSecEnD;
- đặt tên node theo bảng NODE (cố định trước khi chạy): service lấy đúng tên thư mục module,
  kho lấy tên chứa từ khoá vai trò mà rules.json đã có (mysql, redis, mongo, ...).
Không dùng repo cấu hình riêng (apollo, mall không có). Kết quả: verified / reverse_only / weak_only / no_evidence / unmapped_node.
Dùng: python3 -I v2_spring.py <diagrams.json> <repo_name> <repo_dir> <out.json> <tmp_dir>"""
import sys, os, json, importlib.util
dg, name, repo, outp, tmp = sys.argv[1:6]
HERE = os.path.dirname(os.path.abspath(__file__))
SV = os.path.normpath(os.path.join(HERE, '..', '..', 'spring-verifier', 'scripts', 'spring_verifier.py'))
NODE = {
    'apollo': {'Portal': 'apollo_portal', 'ConfigService': 'apollo_configservice', 'AdminService': 'apollo_adminservice',
               'PortalDB': 'mysql_portaldb', 'ConfigDB': 'mysql_configdb', 'Client': 'client'},
    'mall': {'MallAdmin': 'mall_admin', 'MallPortal': 'mall_portal', 'MallSearch': 'mall_search', 'MySQL': 'mysql',
             'Redis': 'redis', 'MongoDB': 'mongodb', 'Elasticsearch': 'elasticsearch', 'RabbitMQ': 'rabbitmq',
             'ObjectStorage': 'object_storage', 'Logstash': 'logstash'},
}[name]
D = json.load(open(dg))[name]
apps, gtd = os.path.join(tmp, 'apps'), os.path.join(tmp, 'gt')
os.makedirs(apps, exist_ok=True); os.makedirs(gtd, exist_ok=True)
link = os.path.join(apps, name)
if not os.path.exists(link): os.symlink(os.path.abspath(repo), link)
gt = {'app': name, 'nodes': {NODE[c]: {} for c in D['components']},
      'edges': [{'edge': '->'.join(NODE[x] for x in e.split('->')), 'rule': 'diagram'} for e in D['edges']]}
json.dump(gt, open(os.path.join(gtd, name + '.json'), 'w'))
spec = importlib.util.spec_from_file_location('spring_verifier', SV); sv = importlib.util.module_from_spec(spec); spec.loader.exec_module(sv)
sv.APPS_DIR, sv.GT_DIR, sv.CFG_REPOS_DIR = apps, gtd, os.path.join(tmp, 'no_config_repos')
r = sv.verify_app(name, False)
back = {v: k for k, v in NODE.items()}
out = []
for e in r['edges']:
    a, b = e['edge'].split('->')
    ev = [f"{h['file']}:{h['line']} ({h['kind']})" for h in e['hits_fwd']][:5]
    out.append({'edge': f'{back[a]}->{back[b]}', 'verdict': e['status'], 'detail': e['detail'], 'evidence': ev, 'unmapped': e['unmapped']})
json.dump({'checker': 'V2_spring_verifier_frozen', 'repo': name, 'edges': out, 'node_mapping': r.get('mapping'),
           'extra_edges_in_code': r.get('extra'), 'notes': r.get('notes')}, open(outp, 'w'), indent=1, ensure_ascii=False, default=str)
for x in out: print(f"{x['verdict']:<14} {x['edge']:<28} {x['evidence'][:1]}")
