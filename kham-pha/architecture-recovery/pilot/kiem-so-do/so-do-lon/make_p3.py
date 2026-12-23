"""Phần 3: hai cách sửa chỗ gãy "sơ đồ lớn", trên 4 sơ đồ lớn (maven_union 263 quan hệ; apollo, mall, jabref 250 quan hệ).
Cách A (quét trước): quan hệ build_gt xác nhận (verified) được giữ là supported, không hỏi agent; các quan hệ còn lại gom
  thành một sơ đồ nhỏ hơn đưa cho V0 (prompt gốc). Kết quả cuối = verified của build_gt ∪ kết luận V0 cho phần còn lại.
Cách B (chia nhỏ): sắp quan hệ theo class nguồn rồi cắt thành phần ≤ 50 quan hệ (cỡ mà V0 không sót ở thí nghiệm trước);
  mỗi phần là một lượt V0 riêng (prompt gốc), chạy song song; gộp kết quả.
Dùng: python3 -I make_p3.py"""
import os, json
H = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(H, '..', 'bon-cho-ho')
D = dict(json.load(open(os.path.join(B, 'diagrams_tn3.json')))); D.update(json.load(open(os.path.join(H, 'diagrams_p2.json'))))
T = dict(json.load(open(os.path.join(B, 'det_tn3.json')))); T.update(json.load(open(os.path.join(H, 'det_p2.json'))))
A, Bc = {}, {}
for k, d in D.items():
    rest = sorted(e for e in d['edges'] if T[k][e] != 'supported')
    cs = sorted({x for e in rest for x in e.split('->')})
    A[f'{k}__A'] = {'project': d['project'], 'components': {c: d['components'][c] for c in cs}, 'edges': rest}
    es = sorted(d['edges'], key=lambda e: (e.split('->')[0], e))
    chunks = [es[i:i + 50] for i in range(0, len(es), 50)]
    for j, ch in enumerate(chunks):
        cs = sorted({x for e in ch for x in e.split('->')})
        Bc[f'{k}__B{j}'] = {'project': d['project'], 'components': {c: d['components'][c] for c in cs}, 'edges': sorted(ch)}
    print(k, len(d['edges']), '| A: gửi agent', len(rest), '| B:', len(chunks), 'phần')
json.dump(A, open(os.path.join(H, 'diagrams_p3A.json'), 'w'), indent=1)
json.dump(Bc, open(os.path.join(H, 'diagrams_p3B.json'), 'w'), indent=1)
