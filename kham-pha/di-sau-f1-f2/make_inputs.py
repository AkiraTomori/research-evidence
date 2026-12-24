"""Đi sâu F1 (đi tắt ở sơ đồ lớn) và F2 (sót quan hệ cùng package). Gom 4 sơ đồ lớn đã có vào một file.
- maven_union (263 quan hệ, nhãn Spoon nhóm Dokovic) từ bon-cho-ho; apollo, mall, jabref (250 quan hệ cài lỗi, nhãn Spoon
  nhóm tự chạy) từ so-do-lon. Không sửa sơ đồ hay nhãn.
- 'det': kết luận build_gt.py (supported = có tham chiếu trực tiếp trong code).
- 'pkg': package Java của mỗi class, suy từ đường dẫn file (phần sau src/main/java/).
Dùng: python3 -I make_inputs.py <Research root> <maven_src> <p2_repos_dir>"""
import sys, os, json
R, MSRC, PREP = sys.argv[1:4]; H = os.path.dirname(os.path.abspath(__file__))
K = os.path.join(R, 'luu-tru/architecture-recovery/pilot/kiem-so-do')
J = lambda *p: json.load(open(os.path.join(K, *p)))
src = [('maven_union', J('bon-cho-ho/diagrams_tn3.json'), J('bon-cho-ho/labels_tn3.json'), J('bon-cho-ho/det_tn3.json'), MSRC)]
D2, L2, T2 = J('so-do-lon/diagrams_p2.json'), J('so-do-lon/labels_p2.json'), J('so-do-lon/det_p2.json')
for k in ('apollo', 'mall', 'jabref'):
    src.append((k, D2, {k: L2[k]['labels']}, T2, os.path.join(PREP, k)))
out = {}
for k, D, L, T, repo in src:
    d = D[k]
    pkg = {c: os.path.dirname(v['file'].split('src/main/java/')[-1]).replace('/', '.') for c, v in d['components'].items()}
    out[k] = {'repo': repo, 'components': d['components'], 'edges': d['edges'], 'labels': L[k], 'det': T[k], 'pkg': pkg}
    T_ = [e for e in d['edges'] if L[k][e] == 'T']
    same = sum(pkg[e.split('->')[0]] == pkg[e.split('->')[1]] for e in T_)
    print(k, len(d['edges']), 'T', len(T_), 'T cùng package', same, 'T build_gt xác nhận', sum(T[k][e] == 'supported' for e in T_))
json.dump(out, open(os.path.join(H, 'inputs.json'), 'w'), indent=1)
json.dump({k: {'components': v['components'], 'edges': v['edges']} for k, v in out.items()}, open(os.path.join(H, 'diagrams.json'), 'w'), indent=1)
