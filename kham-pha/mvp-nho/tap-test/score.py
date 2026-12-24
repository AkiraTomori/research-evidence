"""Chấm tập test MVP theo PREREG.md. Nhãn = quan hệ trực tiếp Spoon (labels.json).
M1 bỏ nhầm   = quan hệ trong nhãn bị bỏ / quan hệ trong nhãn được đề xuất. Ngưỡng <= 2%.
M2 không dấu vết = quan hệ ở nhóm TRỰC TIẾP mà không dòng bằng chứng nào (±3) nhắc tên đích (kiểm lại độc lập bằng evidence_ok). Ngưỡng = 0.
M3 (chỉ báo cáo) = quan hệ trực tiếp được giữ mà không có trong nhãn; in ra để đọc tay.
Lượt hỏng (không có result.json) đếm riêng."""
import json, glob, os, importlib.util, collections
H = os.path.dirname(os.path.abspath(__file__))
sp = importlib.util.spec_from_file_location('a', os.path.join(H, '..', 'archcheck.py')); a = importlib.util.module_from_spec(sp); sp.loader.exec_module(a)
L = {k: set(v) for k, v in json.load(open(os.path.join(H, 'labels.json'))).items()}; I = json.load(open(os.path.join(H, 'inputs.json')))
T = collections.Counter(); fail = []; m3 = []
for k in I:
    for r in range(1, 6):
        name = f'{k}-r{r}'; p = os.path.join(H, 'runs', name, 'result.json')
        if not os.path.exists(p): fail.append(name); continue
        R = json.load(open(p)); E = R['edges']; C = R['classes']; repo = I[k]['repo_dir']
        keep = [x for x in E if x['verdict'] in ('supported', 'conditional')]
        d = [x for x in keep if x.get('kind') != 'gián tiếp']; ind = [x for x in keep if x.get('kind') == 'gián tiếp']
        inL = [x for x in E if x['edge'] in L[k]]; bo_nham = [x for x in inL if x not in keep]
        no_trace = [x for x in d if not a.evidence_ok(repo, C, x.get('evidence', []), x['edge'].split('->')[1])]
        out = [x for x in d if x['edge'] not in L[k]]
        cost = sum(c for _, c, _ in R['log'])
        c = collections.Counter(de_xuat=len(E), ngoai_nhan_truoc=len(E) - len(inL), trong_nhan=len(inL), bo_nham=len(bo_nham),
                                bo=len(E) - len(keep), truc_tiep=len(d), gian_tiep=len(ind), khong_dau_vet=len(no_trace), ngoai_nhan_truc_tiep=len(out))
        T += c; T['cost_milli'] += round(cost * 1000)
        print(f"{name:12} đề xuất {len(E):3} | ngoài nhãn trước lọc {c['ngoai_nhan_truoc']:2} | bỏ {c['bo']:2} (bỏ nhầm {len(bo_nham)}) | "
              f"trực tiếp {len(d):3} (không dấu vết {len(no_trace)}, ngoài nhãn {len(out)}) | gián tiếp/cần xem {len(ind):2} | ${cost:.2f}")
        for x in bo_nham: print('    BỎ NHẦM:', x['edge'], '|', x.get('reason', '')[:120])
        for x in no_trace: print('    KHÔNG DẤU VẾT:', x['edge'], x.get('evidence'))
        m3 += [(name, x['edge'], x.get('by'), (x.get('evidence') or [''])[0]) for x in out]
m1 = T['bo_nham'] / max(T['trong_nhan'], 1)
print(f"\nLượt hỏng: {len(fail)} {fail}")
print(f"Đề xuất {T['de_xuat']} | ngoài nhãn trước lọc {T['ngoai_nhan_truoc']} | bỏ {T['bo']} | trực tiếp {T['truc_tiep']} | gián tiếp/cần xem {T['gian_tiep']} | ${T['cost_milli']/1000:.2f}")
print(f"M1 bỏ nhầm: {T['bo_nham']}/{T['trong_nhan']} = {100*m1:.2f}% (ngưỡng <= 2%) -> {'ĐẠT' if m1 <= 0.02 else 'KHÔNG ĐẠT'}")
print(f"M2 không dấu vết: {T['khong_dau_vet']} (ngưỡng 0) -> {'ĐẠT' if T['khong_dau_vet'] == 0 else 'KHÔNG ĐẠT'}")
print(f"KẾT LUẬN: {'ĐẠT' if m1 <= 0.02 and T['khong_dau_vet'] == 0 and len(fail) <= 2 else 'KHÔNG ĐẠT'}")
print(f"\nM3 (chỉ báo cáo) ngoài nhãn ở nhóm trực tiếp: {T['ngoai_nhan_truc_tiep']} lượt-quan hệ; khác nhau:")
for e in sorted({(x[1], x[2], x[3]) for x in m3}): print('   ', e, '×', sum(1 for y in m3 if y[1] == e[0]))
