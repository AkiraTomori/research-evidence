"""Chấm runs-lap/ so với nhãn Spoon của F5 (tap-test/f5/labels.json = quan hệ trực tiếp có trong code).
Trước lọc: quan hệ agent đề xuất không có trong nhãn. Sau lọc: quan hệ TRỰC TIẾP được giữ mà không có trong nhãn.
Bỏ nhầm: quan hệ có trong nhãn nhưng bị bỏ. Gián tiếp: đếm riêng, không tính là sai."""
import json, glob, os, collections
H = os.path.dirname(os.path.abspath(__file__))
L = {k: set(v) for k, v in json.load(open(os.path.join(H, '../tap-test/f5/labels.json'))).items()}
tot = collections.defaultdict(lambda: collections.Counter())
for p in sorted(glob.glob(os.path.join(H, 'runs-lap/*/result.json'))):
    name = os.path.basename(os.path.dirname(p)); k = name.rsplit('-r', 1)[0]; R = json.load(open(p)); E = R['edges']
    keep = [x for x in E if x['verdict'] in ('supported', 'conditional')]
    d = [x for x in keep if x.get('kind') != 'gián tiếp']; ind = [x for x in keep if x.get('kind') == 'gián tiếp']
    c = collections.Counter(de_xuat=len(E), bia_truoc=sum(x['edge'] not in L[k] for x in E), giu_truc_tiep=len(d),
                            ngoai_nhan_sau=sum(x['edge'] not in L[k] for x in d), gian_tiep=len(ind),
                            bo=len(E) - len(keep), bo_nham=sum(x['edge'] in L[k] for x in E if x not in keep),
                            goi_agent=int(any(n.startswith('kiểm') for n, _, _ in R['log'])))
    cost = sum(cst for _, cst, _ in R['log'])
    print(f"{name:12} đề xuất {c['de_xuat']:3} | ngoài nhãn trước lọc {c['bia_truoc']:2} | giữ trực tiếp {c['giu_truc_tiep']:3} "
          f"(ngoài nhãn {c['ngoai_nhan_sau']}) | gián tiếp {c['gian_tiep']:2} | bỏ {c['bo']:2} (bỏ nhầm {c['bo_nham']}) | ${cost:.2f}")
    for x in d:
        if x['edge'] not in L[k]: print('    ngoài nhãn, giữ:', x['edge'], '|', x['by'], '|', x.get('evidence', [])[:1])
    tot[k] += c; tot[k]['cost_milli'] += round(cost * 1000); tot['TỔNG'] += c; tot['TỔNG']['cost_milli'] += round(cost * 1000)
for k, c in tot.items():
    print(f"{k:8} đề xuất {c['de_xuat']} | ngoài nhãn trước lọc {c['bia_truoc']} -> sau lọc {c['ngoai_nhan_sau']} (trực tiếp) | "
          f"gián tiếp {c['gian_tiep']} | bỏ {c['bo']}, bỏ nhầm {c['bo_nham']} | lượt gọi agent kiểm {c['goi_agent']} | ${c['cost_milli']/1000:.2f}")
