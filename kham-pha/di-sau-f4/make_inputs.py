"""F4 bước 3: dựng sơ đồ class để đo V0 có ghi 'conditional' cho quan hệ có điều kiện không.
Nhãn (chốt trước khi chạy agent), theo định nghĩa ở README (bất kể mặc định):
  C : A bị khóa mức class bởi @Profile/@ConditionalOnProperty/@ConditionalOnExpression (quet_dieu_kien.json), B trong depends_on_internal(A).
  T : quan hệ Spoon có thật, A và B đều KHÔNG nằm trong file nào có điều kiện (cả mức class lẫn method) -> không có điều kiện.
  F : cặp class trong sơ đồ không có quan hệ theo cả hai chiều.
Mỗi sơ đồ: toàn bộ C; T cùng số lượng với C; F = nửa số C. Seed 20261224. Chỉ class tên đơn duy nhất, có file trong src/main/java.
Dùng: python3 -I make_inputs.py"""
import os, json, random, collections
H = os.path.dirname(os.path.abspath(__file__)); Q = json.load(open(f'{H}/quet_dieu_kien.json'))
S2 = '/private/tmp/claude-501/s/204832710770/scratchpad'; T_ = '/private/tmp/claude-501/s/789748765980/scratchpad'
SPOON = {'apollo': f'{S2}/spoon_out/sa-output/apollo.json', 'sba': f'{T_}/spoon_test/sa-output/sba.json'}
rng = random.Random(20261224); inputs = {}
for k in ('apollo', 'sba'):
    root = Q[k]['root']; cls = json.load(open(SPOON[k]))['classes']; cnt = collections.Counter(c['name'] for c in cls)
    S = {c['name']: c for c in cls if cnt[c['name']] == 1}
    where = {}
    for dp, _, fs in os.walk(root):
        if '/src/main/java/' not in dp + '/': continue
        for f in fs:
            n = f[:-5]
            if f.endswith('.java') and n in S and dp.replace(os.sep, '.').endswith(S[n]['package']): where.setdefault(n, os.path.relpath(os.path.join(dp, f), root))
    dep = {n: {t for t in S[n]['depends_on_internal'] if t in where and t != n} for n in where}
    gated_cls = {g['class'] for g in Q[k]['gated'] if g['level'] == 'class'}
    gated_files = {g['file'] for g in Q[k]['gated']}
    C = sorted(f'{a}->{b}' for a in gated_cls if a in dep for b in dep[a])
    clean = lambda n: where[n] not in gated_files and n not in gated_cls
    allT = sorted(f'{a}->{b}' for a in dep for b in dep[a] if clean(a) and clean(b))
    T = sorted(rng.sample(allT, len(C)))
    nodes = sorted({x for e in C + T for x in e.split('->')}); F = set()
    while len(F) < len(C) // 2:
        a, b = rng.choice(nodes), rng.choice(nodes)
        if a != b and b not in dep.get(a, ()) and a not in dep.get(b, ()): F.add(f'{a}->{b}')
    lab = {e: 'C' for e in C} | {e: 'T' for e in T} | {e: 'F' for e in F}
    ann = {}
    for g in Q[k]['gated']:
        if g['level'] == 'class': ann[g['class']] = g['ann']
    edges = sorted(lab); random.Random(k).shuffle(edges)
    comps = sorted({x for e in edges for x in e.split('->')})
    inputs[k] = {'repo': root, 'components': {c: {'file': where[c]} for c in comps}, 'edges': edges, 'labels': lab,
                 'condition': {e: ann[e.split('->')[0]] for e in C}}
    print(k, len(edges), 'quan hệ |', collections.Counter(lab.values()), '| class bị khóa có quan hệ:', len({e.split('->')[0] for e in C}))
json.dump(inputs, open(f'{H}/inputs.json', 'w'), indent=1, ensure_ascii=False)
json.dump({k: {'components': v['components'], 'edges': v['edges']} for k, v in inputs.items()}, open(f'{H}/diagrams.json', 'w'), indent=1)
