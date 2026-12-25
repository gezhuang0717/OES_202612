"""Figure atlas (English and Chinese), file list and the ZIPs for submission. Run last: python "6 atlas file list and ZIPs.py"
The captions are taken from the finished papers, so the atlas always agrees with them. Needs pandoc."""
import csv,re,subprocess,zipfile
from pathlib import Path
from urllib.parse import quote
P=Path(__file__).resolve().parents[1]
T={'1':('Weights and response of the eight filters','八个滤波器的权重与响应','none; the weights are defined in code/masses.py'),'2':('Three gaps at N = Z','N = Z 处的三种能隙','gaps along N=Z.csv'),'3':('Alpha gap: map, walls and chains','α 能隙：分布图、墙图与核链','alpha gap map.csv; gaps along N=Z.csv'),
 '4':('Is a double closure the sum of two?','双闭壳是否等于两部分之和','additivity.csv'),'5':('Wigner coefficient up to 96Cd','直到 96Cd 的 Wigner 系数','Wigner coefficient.csv; proton-neutron double difference.csv'),'6':('Proton-neutron pairs and isospin ladder','质子-中子对与同位旋阶梯','isospin rungs.csv; pair staggering at constant N-Z.csv; isospin parameter x.csv'),
 '7':('Isospin symmetry, predicted masses, half-lives','同位旋对称性、预言质量与半衰期','triplet curvature.csv; odd-odd N=Z masses.csv'),'8':('Strength from a mass and a half-life','由质量和半衰期得到的强度','beta strength in half-lives.csv; masses from half-lives.csv'),
 '9':('Mass of 100Sn and what is measured near N = Z','100Sn 的质量与 N = Z 附近的测量现状','tin-100.csv; proton-rich masses from mirror nuclei.csv; odd-odd N=Z masses.csv'),'10':('Gamow-Teller decay near 100Sn','100Sn 附近的 Gamow-Teller 衰变','Gamow-Teller energies.csv; tin-100.csv; hindrance at N=50.csv'),
 '11':('Decay energies in AME2026: used and rejected','AME2026 中的衰变能：采用与舍弃','decay energies against masses.csv; decay energies not used by AME2026.csv; trend values against pairs.csv; what depends on 100Sn.csv'),
 '12':('Gamow-Teller strength in the shell model','壳模型中的 Gamow-Teller 强度','../shell model/results/theory with uncertainties.csv; ../shell model/results/Tz=-1 effective strength.csv; ../shell model/results/ratio of tin-100 to cadmium-98.csv; ../shell model/results/strength functions.csv; tin-100.csv'),
 'S1':('The same nuclei seen with and without the cusp','含尖点与不含尖点时的同一批核','proton-neutron double difference.csv; alpha gap map.csv'),'S2':('Coulomb slope and nuclei with N < Z','库仑斜率与 N < Z 的核','mirror slopes.csv; proton-rich masses from mirror nuclei.csv'),'S3':('Proton capture and alpha separation energy','质子俘获与 α 分离能','capture energies.csv'),
 'S4':('Alpha gap: models minus AME2026, 3D','α 能隙：模型减 AME2026，三维','alpha gap map.csv'),'S5':('Odd-odd staggering in 3D; alpha gap in the models','奇-奇核能量三维图；各模型的 α 能隙','pair staggering at constant N-Z.csv; gaps along N=Z.csv'),'S6':('Fermi strengths, lower limit of B(GT), N = 50 gap','Fermi 强度、B(GT) 下限与 N = 50 能隙','strengths of 62Ge and 70Kr.csv; smallest Gamow-Teller strength.csv; gap above N=50.csv'),'S7':('Shape of the Wigner cusp; 14 mass models','Wigner 尖点的形状；14 种质量模型','shape of the cusp.csv; all mass models.csv'),
 'S8':('Calculated strength functions, T_z = -1','计算的强度函数，T_z = -1','../shell model/results/strength functions.csv'),'S9':('Shell model: uncertainties','壳模型：不确定度','../shell model/results/theory with uncertainties.csv; ../shell model/results/Tz=-1 effective strength.csv; ../shell model/results/N=50 strengths.csv')}
SM=('12','S8','S9')                                               # drawn by shell model/code/3 analyze and draw.py
ln=lambda t,p:f'[{t}]({quote(p)})'
def captions(L):
    s=(P/f'manuscript/{L}/NZ_{L}.tex').read_text(encoding='utf8');lab={}
    for i,m in enumerate(re.findall(r'\\begin\{figure\*?\}.*?\\end\{figure\*?\}',s,re.S)):
        n=re.search(r'\{Fig_(\w+)\}',m)[1];a=m.index('\\caption{')+9;d=1;j=a
        while d:d+={'{':1,'}':-1}.get(m[j],0)*(m[j-1]!='\\');j+=1
        lab[n]=m[a:j-1]
    eq=re.findall(r'\\label\{(eq:\w+)\}',s);ref={f'fig:{k}':v for k,v in zip(re.findall(r'\\label\{fig:(\w+)\}',s),lab)}
    aux={e:str(e_) for e,e_ in zip(eq,NUM[L])}
    o={}
    for n,c in lab.items():
        c=re.sub(r'\\ref\{([^}]+)\}',lambda m:aux.get(m[1]) or ref.get(m[1]) or {'tab:masses':'I','sec:isospin':'VI','sec:pairs':'V','sec:beta':'VII','sec:sn':'VIII','sec:eval':'IX','sec:shell':'X','app:shell':'A','tab:sources':'III','tab:rejected':'II','app:der':'A'}.get(m[1],'?'),c);c=re.sub(r'Refs?\.~\\cite\{(\w+)\}',lambda m:m[1],c);c=re.sub(r'~?\\cite\{([^}]+)\}',lambda m:' ['+m[1]+']',c);assert '?' not in c.replace('??','') or L=='ZH',c
        o[n]=subprocess.run(['pandoc','-f','latex','-t','gfm','--wrap=none'],input=c,capture_output=True,text=True).stdout.strip()
    return o
def eqnum(L):
    """Equation numbers in the order of the labels, read from a short LaTeX run is not needed: count the environments."""
    s=(P/f'manuscript/{L}/NZ_{L}.tex').read_text(encoding='utf8');r=[];n=0
    for m in re.finditer(r'\\begin\{(equation|align)\}(.*?)\\end\{\1\}',s,re.S):
        rows=1 if m[1]=='equation' else len([x for x in m[2].split('\\\\') if '\\nonumber' not in x]);n+=rows
        r+=[n]*len(re.findall(r'\\label\{eq:',m[2]))
    return r
NUM={L:eqnum(L) for L in ('EN','ZH')}
def atlas(L):
    zh=L=='ZH';C=captions(L);o=['# '+('图集：沿 N = Z 的原子核质量' if zh else 'Figure atlas: nuclear masses along N = Z'),'',ln('首页' if zh else 'Front page','README ZH.md' if zh else 'README.md')+' · '+ln('English' if zh else '中文',f"Figure atlas {'EN' if zh else 'ZH'}.md"),'',('每幅图都由 ' if zh else 'Every figure is drawn by ')+ln('code/2 draw figures.py','code/2 draw figures.py')+('；命令 `python "2 draw figures.py" 5` 只重画图 5。' if zh else '; `python "2 draw figures.py" 5` redraws only Fig. 5.'),'']
    for n,(e,c,d) in T.items():
        o+=[f"## {'图' if zh else 'Fig.'} {n}: {c if zh else e}",'',f"![{'图' if zh else 'Figure'} {n}]({quote(f'figures/Fig {n}.png')})",'',C[n],'',('数据：' if zh else 'Data: ')+(('无；权重在 code/masses.py 中定义' if zh else d) if d.startswith('none') else ', '.join(ln(x.split('/')[-1],x[3:] if x.startswith('../') else 'data/'+x) for x in d.split('; ')))+' · '+ln('PDF',f'figures/Fig {n}.pdf')+(' · '+ln('program' if not zh else '程序','shell model/code/3 analyze and draw.py') if n in SM else f" · {'函数' if zh else 'function'} `f{n}()`" if n[0]!='S' else f" · {'函数' if zh else 'function'} `s{n[1]}()`"),'']
    (P/f'Figure atlas {L}.md').write_text('\n'.join(o),encoding='utf8')
D=[('manuscript/','Paper'),('text/','Source text of the paper with placeholders for numbers'),('figures/','Figure'),('data/','Table behind a figure or an idea'),('inputs/mass models','Fourteen mass models: mass excess in keV, sources'),('inputs/','Decay energies taken from Table I of AME2026 Part I'),('shell model/code/','Program for the shell-model calculations'),('shell model/interactions/','Interaction made in this work, KSHELL format'),('shell model/runs/','Input, partition or shortened output of one KSHELL run'),('shell model/results/runs/','Result of one KSHELL run (JSON)'),('shell model/results/','Table from the shell-model runs'),('shell model/','Manual or front page of the shell-model part'),('results/','Numbers quoted in the text; result of the check'),('code/','Program'),('README','Front page'),('Manual','Step-by-step manual'),('Figure atlas','All figures with captions, data and programs'),('Further ideas','More physics near N = Z that can be done next'),('Literature','Papers searched and read for the paper')]
if __name__=='__main__':
    for L in ('EN','ZH'):
        atlas(L)
        for q in ('','_parentheses'):
            b=P/'manuscript'/L;n=f'NZ_{L}{q}'
            with zipfile.ZipFile(b/f'{n}_submission.zip','w',zipfile.ZIP_DEFLATED) as z:
                z.write(b/f'{n}.tex',f'{n}.tex')
                for f in sorted((b/'figures').glob('*.pdf')):z.write(f,f'figures/{f.name}')
                if L=='ZH':
                    for f in sorted((b/'fonts').iterdir()):z.write(f,f'fonts/{f.name}')
    F=sorted(f for f in P.rglob('*') if f.is_file() and '__pycache__' not in f.parts and f.name!='File list.csv')
    with open(P/'File list.csv','w',newline='',encoding='utf-8-sig') as h:
        w=csv.writer(h);w.writerow(['File','What it is','Size (kB)','Link'])
        for f in F:
            r=f.relative_to(P).as_posix();m=re.fullmatch(r'(?:figures|manuscript/../figures)/Fig[ _](\w+)\.\w+',r);t=next(b for a,b in D if r.startswith(a))
            w.writerow([r,f'Figure {m[1]}: {T[m[1]][0]}' if m else t,round(f.stat().st_size/1024,1),'https://github.com/gezhuang0717/OES_202612/blob/claude/nz-paper-2026-12-25/'+quote('N equals Z paper/'+r)])
    bad=[(f.name,u) for f in [*P.glob('*.md'),*(P/'shell model').glob('*.md')] for u in re.findall(r'\]\(([^)#]+)\)',f.read_text(encoding='utf8')) if not u.startswith('http') and not (f.parent/re.sub('%20',' ',__import__('urllib.parse').parse.unquote(u))).exists()]
    print(len(F),'files listed; broken links:',bad)
