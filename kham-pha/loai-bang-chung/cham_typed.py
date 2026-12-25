"""Chấm lượt mới (runs/) và lượt cũ (../so-do-deepwiki/runs) trên 101 nhãn nháp, cùng quy ước với ../nhan-tay-deepwiki/cham.py. Dùng: python3 -I cham_typed.py"""
import csv, json, os, collections
H = os.path.dirname(os.path.abspath(__file__))
L = {r['canh']: r['nhan'] for r in csv.DictReader(open(os.path.join(H, '..', 'nhan-tay-deepwiki', 'nhan.csv')))}
POS, NEG = {'D', 'I', 'K', 'M'}, {'G', 'L', 'N', 'W'}
def load(d):
    keep, typ = collections.defaultdict(list), collections.defaultdict(list)
    for key in ['apollo', 'sba', 'mall']:
        for r in range(1, 6):
            for x in json.load(open(os.path.join(d, f'{key}-r{r}', 'result.json')))['edges']:
                k = f"{key}|{x['edge']}"
                if k in L: keep[k].append(x['outcome'] != 'bỏ'); typ[k].append(x.get('type', '-'))
    return keep, typ
for name, d in [('CŨ (agent tự phán)', os.path.join(H, '..', 'so-do-deepwiki', 'runs')), ('MỚI (agent phân loại, luật quyết định)', os.path.join(H, 'runs'))]:
    keep, typ = load(d); print(f'\n## {name}')
    tp = sum(sum(keep[k]) for k in L if L[k] in POS); np_ = sum(len(keep[k]) for k in L if L[k] in POS)
    fp = sum(sum(keep[k]) for k in L if L[k] in NEG); nn = sum(len(keep[k]) for k in L if L[k] in NEG)
    print(f'giữ đúng {tp}/{np_} ({100*tp/np_:.0f}%) | giữ sai {fp}/{nn} | độ đúng {100*(tp+nn-fp)/(np_+nn):.1f}%')
    flips = {lab: sum(len(set(keep[k])) > 1 for k in L if L[k] == lab) for lab in ['I', 'K', 'M', 'I2', 'D', 'G', 'L', 'N', 'W']}
    tot = {lab: sum(L[k] == lab for k in L) for lab in flips}
    for lab in flips: print(f'  {lab}: giữ {sum(sum(keep[k]) for k in L if L[k]==lab)}/{sum(len(keep[k]) for k in L if L[k]==lab)} lượt, đổi kết luận {flips[lab]}/{tot[lab]}')
    kmi = flips['K'] + flips['M'] + flips['I2']; print(f'  K+M+I2 đổi kết luận: {kmi}/24')
    if name.startswith('MỚI'):
        print(f"\n## Luật chốt trước: (1) K+M+I2 đổi ≤ 9/24: {kmi}/24 {'ĐẠT' if kmi <= 9 else 'KHÔNG'} | (2) giữ sai ≤ 3/310: {fp}/{nn} {'ĐẠT' if fp <= 3 else 'KHÔNG'} | (3) giữ đúng ≥ 69%: {100*tp/np_:.0f}% {'ĐẠT' if tp/np_ >= 0.69 else 'KHÔNG'}")
        print('\n## Loại agent trả về, theo nhãn (gộp 5 lượt)')
        for lab in ['D', 'I', 'K', 'M', 'I2', 'G', 'L', 'N', 'W']:
            print(f'  {lab}:', dict(collections.Counter(t for k in L if L[k] == lab for t in typ[k]).most_common()))
        print('\n## Mũi tên không đúng mà bị giữ / mũi tên đúng vẫn đổi kết luận')
        for k in sorted(L):
            if (L[k] in NEG and any(keep[k])) or (L[k] in POS | {'I2'} and len(set(keep[k])) > 1): print(f'  {L[k]} {k}: {typ[k]}')
cost = sum(c for key in ['apollo','sba','mall'] for r in range(1,6) for _, c, _ in json.load(open(os.path.join(H,'runs',f'{key}-r{r}','result.json')))['log'])
print(f'\nChi phí lượt mới: ${cost:.2f}')
