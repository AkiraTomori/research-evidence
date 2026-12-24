"""Chấm công cụ và baseline script trên nhãn tay 101 mũi tên U. Dùng: python3 -I cham.py"""
import csv, json, os, collections
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, '..', 'so-do-deepwiki')
L = {r['canh']: r['nhan'] for r in csv.DictReader(open(os.path.join(H, 'nhan.csv')))}
P = json.load(open(os.path.join(D, 'phan_tich_U.json')))
POS, NEG = {'D', 'I', 'K', 'M'}, {'G', 'L', 'N', 'W'}
keep = collections.defaultdict(list)
for key in ['apollo', 'sba', 'mall']:
    for r in range(1, 6):
        for x in json.load(open(os.path.join(D, 'runs', f'{key}-r{r}', 'result.json')))['edges']:
            k = f"{key}|{x['edge']}"
            if k in L: keep[k].append(x['outcome'])
print('## Nhãn'); c = collections.Counter(L.values()); print(dict(c))
print(f"đúng khi chạy (D,I,K,M): {sum(c[x] for x in POS)} | I2: {c['I2']} | không đúng ở mức class (G,L,N,W): {sum(c[x] for x in NEG)}")
print('\n## Công cụ theo nhãn (lượt giữ / tổng lượt; giữ = trực tiếp hoặc gián tiếp)')
for lab in ['D', 'I', 'I2', 'K', 'M', 'G', 'L', 'N', 'W']:
    o = [v for k in L if L[k] == lab for v in keep[k]]
    if o: print(f"  {lab}: giữ {sum(v != 'bỏ' for v in o)}/{len(o)} (trực tiếp {sum(v == 'giữ trực tiếp' for v in o)})")
def score(name, pred):  # pred(k) -> giữ? (True/False), tính theo mũi tên-lượt cho công cụ, theo mũi tên cho script
    tp = fp = fn = tn = 0
    for k, lab in L.items():
        if lab == 'I2': continue
        for g in pred(k):
            if lab in POS: tp += g; fn += not g
            else: fp += g; tn += not g
    acc = (tp + tn) / (tp + tn + fp + fn); rec = tp / (tp + fn); spec = tn / (tn + fp)
    print(f"  {name}: giữ đúng {tp}/{tp+fn} ({100*rec:.0f}%), bỏ đúng {tn}/{tn+fp} ({100*spec:.0f}%), độ đúng {100*acc:.1f}%")
print('\n## So sánh theo quy ước runtime (bỏ I2)')
score('Script tìm tên (quét trước + kế thừa)', lambda k: [False])
script2 = {'qua interface/lớp cha của B (DI, đa hình)', 'A là interface/abstract, bản cài đặt của A dùng B'}
score('Script nâng cao (đường qua interface trong Spoon)', lambda k: [P[k] in script2])
score('Công cụ (5 lượt)', lambda k: [v != 'bỏ' for v in keep[k]])
score('Công cụ, chỉ tính nhóm trực tiếp', lambda k: [v == 'giữ trực tiếp' for v in keep[k]])
print('\n## Ổn định của công cụ: số mũi tên đổi kết luận giữ/bỏ giữa 5 lượt')
for lab in ['I', 'I2', 'K', 'M', 'G', 'L', 'N', 'W', 'D']:
    ks = [k for k in L if L[k] == lab]
    print(f"  {lab}: {sum(len(set(v != 'bỏ' for v in keep[k])) > 1 for k in ks)}/{len(ks)}")
print('\n## Script nâng cao nhầm ở đâu')
for k, lab in sorted(L.items()):
    s = P[k] in script2
    if (s and lab in NEG) or (not s and lab in POS): print(f'  {k}: nhãn {lab}, script {"giữ" if s else "bỏ"} ({P[k]})')
