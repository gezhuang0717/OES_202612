"""All shell-model runs of the paper. Run:  export KSHELL_DIR=~/kshell; python3 "2 run KSHELL.py" [names]
Without names every run that has no result yet is made (about 1 hour on 2 processors); with names only these, e.g. "42Ti" "100Sn A0.25 A1.25 t2".
Input files, partitions and KSHELL output go to ../runs, one result file per run to ../results/runs/<name>.json. Nothing has to be typed by hand."""
import json
from shell_model import *
OUT=RES/'runs';OUT.mkdir(parents=True,exist_ok=True)
P=[2,3,4,6,7,8]                        # kb3g: p3/2 f5/2 p1/2 of protons and neutrons, everything above f7/2
G=[4,8]                                # jun45: g9/2 of protons and neutrons
S=[2,3,4,5,7,8,9,10]                   # surface delta interaction: everything above g9/2
R={}                                   # name: arguments of gamow_teller
kb=dict(inter='kb3g.snt',core=(20,20));ju=dict(inter='jun45.snt',core=(28,28))
R['42Ti']=dict(kb,Z=22,N=20);R['46Cr']=dict(kb,Z=24,N=22)
R['62Ge']=dict(ju,Z=32,N=30)
R['58Zn t3']=dict(kb,Z=30,N=28,trunc=(P,0,3),trunc_d=(P,0,4));R['54Ni t2']=dict(kb,Z=28,N=26,trunc=(P,0,2),trunc_d=(P,0,3))
R['50Fe t2']=dict(kb,Z=26,N=24,trunc=(P,0,2),trunc_d=(P,0,3))
R['66Se g2']=dict(ju,Z=34,N=32,trunc=(G,0,2))
SETS=[(.25,.25),(.35,.35),(.25,.40),(.40,.25)]           # A0, A1 in MeV
def sd(a,b):return f'SDI A0 {a:.2f} A1 {b:.2f}.snt'
for a,b in SETS:
    for t in (0,2):
        for n,Z in (('100Sn',50),('98Cd',48)):R[f'{n} A0 {a:.2f} A1 {b:.2f} t{t}']=dict(inter=sd(a,b),core=(40,40),Z=Z,N=50,trunc=(S,0,t),trunc_d=(S,0,t+1),iterations=60)
for n,Z in (('96Pd',46),('94Ru',44)):R[f'{n} A0 0.25 A1 0.25 t0']=dict(inter=sd(.25,.25),core=(40,40),Z=Z,N=50,trunc=(S,0,0),trunc_d=(S,0,1),iterations=80)
# smaller spaces, to see how the result depends on the truncation (Fig. S9)
R['54Ni t1']=dict(kb,Z=28,N=26,trunc=(P,0,1),trunc_d=(P,0,2));R['50Fe t1']=dict(kb,Z=26,N=24,trunc=(P,0,1),trunc_d=(P,0,2));R['58Zn t2']=dict(kb,Z=30,N=28,trunc=(P,0,2),trunc_d=(P,0,3))
# larger spaces, not part of the paper: about 1 to 3 hours each on 2 processors. Give the name to run one, e.g. python3 "2 run KSHELL.py" "58Zn t4"
BIG={}
BIG['58Zn t4']=dict(kb,Z=30,N=28,trunc=(P,0,4),trunc_d=(P,0,5),iterations=60);BIG['54Ni t3']=dict(kb,Z=28,N=26,trunc=(P,0,3),trunc_d=(P,0,4),iterations=60);BIG['50Fe t3']=dict(kb,Z=26,N=24,trunc=(P,0,3),trunc_d=(P,0,4),iterations=60)
BIG['70Kr g2']=dict(ju,Z=36,N=34,trunc=(G,0,2),iterations=60);BIG['100Sn A0 0.25 A1 0.25 t3']=dict(inter=sd(.25,.25),core=(40,40),Z=50,N=50,trunc=(S,0,3),trunc_d=(S,0,4),iterations=50)
def analog(n,k):
    """Energy of the analog state (lowest J = 0 state) in the daughter, in the same truncated space as the 1+ states. Needed for truncated spaces:
    the daughter has room for one more excited particle than the parent, so the energy of the parent itself is too high."""
    z,m=k['core'];partition(n+' analog.ptn',k['inter'],k['Z']-1-z,k['N']+1-m,'+',k.get('trunc_d') or k.get('trunc'));s,t=kshell(n+' analog',fn_int=k['inter'],fn_ptn=n+' analog.ptn')
    e=levels(s)[0];return dict(analog=e[0],analog_T=e[2],analog_seconds=round(t))
def shorten():
    """Keep the useful lines of the KSHELL output: input, dimension, states, sum rule, last iteration of the strength function."""
    for f in RUNS.glob('*.log'):
        t=f.read_text().split('\n')
        if t and t[0].startswith('# shortened'):continue
        s=[l for l in t if l.lstrip().startswith('strength function')];last=s[-1].split()[2] if s else None
        k=[l for l in t if re.search(r'fn_|FN_|total m-scheme|<H>|<JJ>|<TT>|<[pn] Nj>|sum rule|Norm :|MTOT|N_EIGEN|MAX_LANC|MAXITER|OP_TYPE|TRUNC|elapsed|total =',l,re.I) or l in s and l.split()[2]==last]
        f.write_text('# shortened by "2 run KSHELL.py"\n'+'\n'.join(k)+'\n')
def checks():
    """Isospin and SU(4) tests of the interaction made here, and the Ikeda sum rule."""
    o={}
    write_sdi('test SU4.snt',.4,.4,esp=(0,0,0,0,0),folder=RUNS);r=gamow_teller('test SU4','test SU4.snt',(40,40),42,42,iterations=40);o['SU(4) limit, 2p 2n in degenerate orbits: total B(GT), expected 0']=r['total']
    q=[]
    for z,n,m in ((0,2,0),(1,1,0)):partition('test.ptn','test SU4.snt',z,n);q.append(sorted(l[0] for l in levels(kshell('test levels',fn_int='test SU4.snt',fn_ptn='test.ptn',mtot=m,n_eigen=5)[0])))
    o['lowest J=0 energy of 2n and of 1p1n (T=1), expected equal']=[q[0][0],q[1][0]]
    r=gamow_teller('test 42Ti','kb3g.snt',(20,20),22,20,iterations=40);o['42Ti in the full pf shell: total B(GT), expected 3(Z-N) = 6']=r['total'];return o
if __name__=='__main__':
    want=sys.argv[1:];R.update({n:k for n,k in BIG.items() if n in want});RUNS.mkdir(exist_ok=True)
    for a,b in SETS:write_sdi(sd(a,b),a,b)
    if not (OUT/'checks.json').exists():(OUT/'checks.json').write_text(json.dumps(checks(),indent=1))
    for n,k in R.items():
        f=OUT/(n+'.json')
        if want and n not in want or not want and f.exists():continue
        k=dict({'iterations':100},**k);r=gamow_teller(n,k.pop('inter'),k.pop('core'),k.pop('Z'),k.pop('N'),**k);r['input']={a:str(b) for a,b in R[n].items()};f.write_text(json.dumps(r,indent=1))
        print(n,'dimensions',r['dims'],'seconds',r['seconds'],'total B(GT)',round(r['total'],3),flush=True)
    for n,k in R.items():                                                            # second pass: analog states
        f=OUT/(n+'.json')
        if k['N']!=k['Z']-2 or not k.get('trunc_d') or not f.exists() or want and n not in want:continue
        r=json.loads(f.read_text())
        if 'analog' not in r:r.update(analog(n,k));f.write_text(json.dumps(r,indent=1));print(n,'analog state',r['analog']-r['E'],'MeV relative to the parent, T =',r['analog_T']/2,flush=True)
    shorten()
