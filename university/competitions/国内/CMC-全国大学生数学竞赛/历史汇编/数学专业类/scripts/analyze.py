from pathlib import Path
import re,csv,collections,sys
src=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1] / 'main.tex'
w=src.parent
s=src.read_text(encoding='utf-8')
body=s[s.index('\\mainmatter'):]
chs=re.split(r'(?=\\chapter\{)',body)
papers=[]
for year,c in enumerate([x for x in chs if x.startswith('\\chapter{')],1):
 for h in re.split(r'(?=\\section\{)',c)[1:]:
  m=re.match(r'\\section\{([^}]*)\}',h)
  if not m: continue
  label=m.group(1)
  typ='决赛' if '决赛' in label else '补赛' if '补赛' in label else '初赛'
  count=h.count('\\begin{problem}')
  group='初赛补赛' if typ!='决赛' else '决赛'
  level='高年级' if '高年级' in label else '低年级' if '低年级' in label else '未分组'
  ab='A' if 'A卷' in label or 'A 类' in label else 'B' if 'B卷' in label or 'B 类' in label else '无'
  papers.append({'year':year,'paper_title':label,'type':typ,'group':group,'level':level,'ab':ab,'questions':count,'text':h})
assert (len(papers),sum(x['questions'] for x in papers)) ==(60,428)
assert [sum(p['type']==k for p in papers) for k in ['初赛','补赛','决赛']] == [24,6,30]

cats=collections.OrderedDict([
 ('极限、连续',r'极限|连续|一致收敛|一致连续|\\lim|\\liminf|\\limsup'),
 ('导数、微分',r'偏导|导数|可导|求导|微分|切线|梯度|\\partial|f\x27|\\prime'),
 ('积分',r'积分|\\int|\\iint|\\iiint|\\oint'),
 ('级数与函数列',r'级数|Fourier|Fourie[r]?|收敛半径|幂级数|级数|函数列|\\sum_\{[a-z]+=[0-9]+\}\^\{?\\infty'),
 ('矩阵、行列式',r'矩阵|行列式|特征值|特征向量|线性变换|二次型|\\det|\\rank|\\begin\{pmatrix\}|\\begin\{bmatrix\}'),
 ('解析几何',r'球面|椭球|曲面|椭圆|平面|圆锥|柱面|直线|曲率|空间直角坐标'),
 ('常微分方程',r'微分方程|常微分|初值问题|特征方程|Bernoulli|周期解'),
 ('群、环、域',r'同态|同构|有限群|子群|交换群|群作用|环的|理想|域扩张|Galois|Gal\(|\\mathbb\{F\}_'),
 ('复变分析',r'解析函数|全纯|留数|围道|共形|复变|单位圆盘|单叶|复平面|圆盘内解析'),
 ('测度、实变',r'Lebesgue|测度|可测|几乎处处|实变函数'),
 ('概率、随机变量',r'随机变量|概率|分布|期望|密度|随机过程|\\mathbb\{P\}|\\operatorname\{P\}|独立同分布|熵'),
 ('数值方法',r'数值分析|迭代法|Jacobi|Richardson|Gauss积分|有限元|插值|误差估计|数值积分'),
 ('数列、递推',r'递推|数列|a_\{n\+1\}|x_\{n\+1\}|\\lim_\{n\\to'),
 ('极值、最优化',r'极值|最值|最大值|最小值|最优|\\max|\\min|\\sup|\\inf'),
])
for p in papers:
  # only the paper section, excludes other sections; do not match section title
  content=p['text'][p['text'].find('}')+1:]
  p['themes']={k:int(bool(re.search(pattern,content))) for k,pattern in cats.items()}

(w / 'stats').mkdir(exist_ok=True)
with (w/'stats/round-topics.csv').open('w',newline='',encoding='utf-8-sig') as f:
 fields=['year','paper_title','type','group','level','ab','questions']+list(cats)
 wr=csv.writer(f);wr.writerow(['届次','卷别','类型','阶段','决赛组别','AB','大题数量']+list(cats))
 for p in papers:wr.writerow([p[k] for k in fields[:7]]+[p['themes'][c] for c in cats])

# analyze periods using reference of non-math group (1–5, 6–10, 11–15, 16–17)
periods=[('第1—5届',1,5),('第6—10届',6,10),('第11—15届',11,15),('第16—17届',16,17)]
def filt(a,b): return [p for p in papers if a<=p['year']<=b]
def sums(ps): return (sum(x['type']=='初赛' for x in ps),sum(x['type']=='补赛' for x in ps),sum(x['type']=='决赛' for x in ps),len(ps),sum(x['questions'] for x in ps))
assert sums(papers)==(24,6,30,60,428)
assert [sums(filt(a,b)) for _,a,b in periods] == [(5,0,6,11,79),(5,0,10,15,111),(10,6,10,26,180),(4,0,4,8,58)], [(v,sums(filt(a,b))) for v,a,b in periods]

# Commands/data formatting
r=lambda x:str(x)
years=[]
for y in range(1,18):
 ps=filt(y,y);ni,nb,nf,total,q=sums(ps)
 nlow=sum(p['level']=='低年级' for p in ps)
 nhigh=sum(p['level']=='高年级' for p in ps)
 years.append({'year':y,'initial':ni,'extra':nb,'final':nf,'total':total,'q':q,'low':nlow,'high':nhigh})
period_rows='\n'.join(f' {name} & {a:b} & {c} & {d} & {e} & {f} \\' for name,a,b,c,d,e,f in [])

def tabline(*vals):return ' & '.join(map(str,vals))+r' \\'+'\n'


print(f"完成统计：{len(papers)}套试卷，{sum(p['questions'] for p in papers)}道大题；输出：{w / 'stats/round-topics.csv'}")
