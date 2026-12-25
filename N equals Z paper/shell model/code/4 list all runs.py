"""Table of every shell-model run with links to its inputs and results. Run:  python3 "4 list all runs.py"
Reads ../results/runs/*.json and ../runs. Writes ../results/all runs.csv, ../All runs EN.md and ../All runs ZH.md. KSHELL is not needed.
To change a column: edit the list `rows` below; the texts of the two pages are in the dictionary T."""
import json,re,pathlib,csv
from urllib.parse import quote
H=pathlib.Path(__file__).resolve().parent.parent
NAME={'kb3g.snt':'KB3G','gxpf1a.snt':'GXPF1A','jun45.snt':'JUN45'}
def space(i):
    t=i.get('trunc')
    if not t:return 'complete','完整'
    n=int(re.findall(r'(\d+)\)$',t)[0]);o={'kb3g.snt':'f7/2','gxpf1a.snt':'f7/2','jun45.snt':'below g9/2'}.get(i['inter'],'g9/2')
    if i['inter']=='jun45.snt':return f'at most {n} particles in g9/2',f'g9/2 中最多 {n} 个粒子'
    return f'at most {n} particles above {o}',f'{o} 以上最多 {n} 个粒子'
rows=[]
for f in sorted(H.glob('results/runs/*.json'),key=lambda p:(int(re.match(r'\d+',p.stem)[0]) if p.stem[0].isdigit() else 999,p.stem)):
    if f.stem=='checks':continue
    r=json.loads(f.read_text());i=r['input'];s=space(i);files=sorted(p.name for p in (H/'runs').glob(f.stem+' *') if re.fullmatch(re.escape(f.stem)+r' (parent|daughter|GT|analog)\.(input|ptn|log)',p.name))
    rows.append(dict(run=f.stem,nucleus=re.match(r'\d+[A-Z][a-z]?',f.stem)[0],interaction=NAME.get(i['inter'],i['inter'][:-4]),space=s[0],space_zh=s[1],dim_parent=r['dims'][0],dim_daughter=r['dims'][1],seconds=sum(r['seconds'])+r.get('analog_seconds',0),total=r['total'],energy=r['E'],files=files))
with open(H/'results/all runs.csv','w',newline='',encoding='utf-8-sig') as o:
    w=csv.writer(o);w.writerow(['run','nucleus','interaction','model space','states of the parent','states of the daughter','computing time (s, 2 processors)','total B(GT), not quenched','energy of the parent (MeV)','result file','files in runs'])
    for r in rows:w.writerow([r['run'],r['nucleus'],r['interaction'],r['space'],r['dim_parent'],r['dim_daughter'],r['seconds'],f"{r['total']:.3f}",f"{r['energy']:.3f}",f"results/runs/{r['run']}.json",'; '.join(r['files'])])
T={'EN':('# All shell-model runs','[Front page](README.md) · [中文](All%20runs%20ZH.md) · [Manual](Manual%20EN.md) · [table as CSV](results/all%20runs.csv)','One line per run. "Input" is what KSHELL read, "partition" the list of allowed configurations, "output" the shortened KSHELL output, "result" the file that the analysis reads. To repeat one run: `python3 "2 run KSHELL.py" "<run>"` in the folder `code`. This page is written by [4 list all runs.py](code/4%20list%20all%20runs.py).',['Run','Interaction','Model space','States parent / daughter','Time (s)','Total B(GT)','Input','Partition','Output','Result']),
   'ZH':('# 全部壳模型计算','[首页](README%20ZH.md) · [English](All%20runs%20EN.md) · [手册](Manual%20ZH.md) · [CSV 表格](results/all%20runs.csv)','每行一次计算。“输入”是 KSHELL 读入的文件，“分区”是允许的组态列表，“输出”是缩短后的 KSHELL 输出，“结果”是分析程序读取的文件。重复某一次计算：在 `code` 文件夹中运行 `python3 "2 run KSHELL.py" "<名称>"`。本页由 [4 list all runs.py](code/4%20list%20all%20runs.py) 生成。',['名称','相互作用','模型空间','母核 / 子核的态数','时间（秒）','总 B(GT)','输入','分区','输出','结果'])}
for L,(h,nav,txt,cols) in T.items():
    o=[h,'',nav,'',txt,'','|'+'|'.join(cols)+'|','|'+'---|'*len(cols)]
    for r in rows:
        ln=lambda e:' · '.join(f"[{p.split(' ')[-1].split('.')[0]}](runs/{quote(p)})" for p in r['files'] if p.endswith(e))
        o.append(f"|{r['run']}|{r['interaction']}|{r['space'] if L=='EN' else r['space_zh']}|{r['dim_parent']:,} / {r['dim_daughter']:,}|{r['seconds']}|{r['total']:.2f}|{ln('.input')}|{ln('.ptn')}|{ln('.log')}|[json](results/runs/{quote(r['run'])}.json)|")
    (H/f'All runs {L}.md').write_text('\n'.join(o)+'\n',encoding='utf8')
print(len(rows),'runs listed')
