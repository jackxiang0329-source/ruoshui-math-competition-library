"""Deterministic structural and transparent keyword statistics of the 42 TeX papers.
The topic match counts are non-exclusive presence indicators, NOT manually validated problem counts.
"""
from pathlib import Path
import re,csv,json,collections
root=Path(__file__).resolve().parents[1]
(root / 'stats').mkdir(exist_ok=True)
papers=[]
for i in range(1,18):
    bundle = root / ('rounds-01-08.tex' if i <= 8 else 'rounds-09-17.tex')
    raw = bundle.read_text(encoding='utf-8')
    part = f'chapters/round{i:02}.tex'
    matches = re.findall(r'^% SOURCE-PART ' + re.escape(part) + r' [0-9a-f]{40}\n(.*?)^% END-SOURCE-PART\n', raw, flags=re.M | re.S)
    assert len(matches) == 1, part
    txt = matches[0]
    for sec in re.split(r'(?=\\section\{)',txt):
        m=re.match(r'\\section\{([^}]*)\}',sec)
        if not m: continue
        name=m.group(1)
        kind='决赛' if '决赛' in name else ('补赛' if '补赛' in name else '初赛')
        ab='A' if re.search(r'(?:A ?类|A ?卷)',name) else ('B' if re.search(r'(?:B ?类|B ?卷)',name) else '不分AB')
        period=('01—05' if i<=5 else '06—10' if i<=10 else '11—15' if i<=15 else '16—17')
        papers.append(dict(round=i,title=name,stage=kind,AB=ab,period=period,body=sec))
assert len(papers)==42,len(papers)
# Keyword hits are based on raw TeX (some matches may be ancillary text or examples).
patterns={
 '极限与连续':r'极限|间断点|连续|\\lim',
 '导数与微分':r'导数|微分|偏导|\\partial|f\x27|y\x27',
 '定积分与广义积分':r'积分|\\(?:int|iint|iiint|oint)',
 '多元微积分':r'二元|多元|偏导|\\partial|二重积分|三重积分|\\iint|\\iiint',
 '曲线曲面积分':r'曲线积分|曲面积分|\\oint|\\int_\{?L|\\iint_\{?S|\\iint_\{?\\Sigma',
 '常微分方程':r'微分方程|常微分方程',
 '无穷级数':r'级数|敛散|收敛|\\sum|\\prod|Fourier',
 '线性代数':r'矩阵|行列式|\\det|特征值|正定|二次型|向量组|线性方程组',
 '空间解析几何':r'空间|曲面|球面|椭球|圆锥|圆柱|平面|切平面|直线|\\Sigma',
 '极值与最优化':r'极值|最大值|最小值|最值|拉格朗日|Lagrange',
 '递推与数列':r'数列|递推|a_\{n\+1\}|\\prod',
 '傅里叶与幂级数':r'Fourier|傅里叶|幂级数|Maclaurin|Taylor|泰勒',
}
for p in papers:
    p['hits']={name:bool(re.search(rx,p['body'])) for name,rx in patterns.items()}

def summary(group):
    records=list(group)
    return {k:sum(p['hits'][k] for p in records) for k in patterns}
prelim=[p for p in papers if p['stage'] != '决赛']
final=[p for p in papers if p['stage']=='决赛']
by_period={x:[p for p in papers if p['period']==x] for x in ('01—05','06—10','11—15','16—17')}
by_year=[]
for i in range(1,18):
    px=[p for p in papers if p['round']==i]
    by_year.append({'round':i,'prelim':sum(p['stage']=='初赛' for p in px),'makeup':sum(p['stage']=='补赛' for p in px),'finals':sum(p['stage']=='决赛' for p in px),'A':sum(p['AB']=='A' for p in px),'B':sum(p['AB']=='B' for p in px),'total':len(px)})
assert sum(x['prelim'] for x in by_year)==20
assert sum(x['makeup'] for x in by_year)==3
assert sum(x['finals'] for x in by_year)==19
summary_data={
 'scope':'17 rounds, 42 paper sections, source TeX in rounds-01-08.tex / rounds-09-17.tex',
 'total':42,'preliminary':20,'makeup':3,'finals':19,'AB_A':5,'AB_B':5,
 'standard_unclassified':32,'base_1_15':34,'added_16_17':8,
 'by_year':by_year,
 'periods':{k:{'papers':len(v),'prelim_and_makeup':sum(p['stage']!='决赛' for p in v),'finals':sum(p['stage']=='决赛' for p in v),'topics':summary(v)} for k,v in by_period.items()},
 'topics':{'all':summary(papers),'prelim_and_makeup':summary(prelim),'finals':summary(final)},
 'method':{'basis':'raw TeX strings, case sensitive regex, count binary hit by paper; multi-label results; not official difficulty or points','patterns':patterns},
}
(root/'stats/detailed.json').write_text(json.dumps(summary_data,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
with (root/'stats/by-paper.csv').open('w',encoding='utf-8-sig',newline='') as f:
    w=csv.writer(f);w.writerow(['届次','试卷','阶段','卷别','阶段区间',*patterns.keys()]);
    for p in papers:w.writerow([p['round'],p['title'],p['stage'],p['AB'],p['period'],*(int(p['hits'][k]) for k in patterns)])
with (root/'stats/by-round.csv').open('w',encoding='utf-8-sig',newline='') as f:
    w=csv.DictWriter(f,fieldnames=['round','prelim','makeup','finals','A','B','total']);w.writeheader();w.writerows(by_year)
# pre-made TeX tables for reproducibility
rows=['\\begin{tabular}{c|rrrr|r}','\\hline','届次 & 初赛 & 补赛 & 决赛 & A/B标记卷 & 合计\\\\','\\hline']
for r in by_year:
    rows.append(f"{r['round']} & {r['prelim']} & {r['makeup']} & {r['finals']} & {r['A']+r['B']} & {r['total']}\\\\")
rows.extend(['\\hline','合计 & 20 & 3 & 19 & 10 & 42\\\\','\\hline','\\end{tabular}'])
(root/'ANALYSIS_COUNTS_TABLE.tex').write_text('\n'.join(rows)+'\n',encoding='utf8')
# topic tables compact
rows=['\\begin{tabular}{lrrr}','\\hline','主题关键词 & 初赛及补赛（23） & 决赛（19） & 全部（42）\\\\','\\hline']
for k in patterns:
    rows.append(f"{k} & {summary(prelim)[k]} & {summary(final)[k]} & {summary(papers)[k]}\\\\")
rows.extend(['\\hline','\\end{tabular}'])
(root/'ANALYSIS_TOPIC_TABLE.tex').write_text('\n'.join(rows)+'\n',encoding='utf8')
print('completed',len(papers),summary_data['topics'])
