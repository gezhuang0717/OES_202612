"""Small Python layer around KSHELL: writes interactions, partitions and inputs, runs KSHELL, reads the results.
Set KSHELL_DIR to the folder made by "1 install KSHELL.sh". All generated files go to ../runs, so that every run can be repeated by hand.
    from shell_model import *
    write_sdi('SDI.snt', A0=.25, A1=.25)                                     # interaction file in ../runs
    r = gamow_teller('46Cr', 'kb3g.snt', core=(20, 20), Z=24, N=22)           # energy and strength function"""
import os,re,subprocess,sys,time,math,shutil,pathlib
from functools import lru_cache
HERE=pathlib.Path(__file__).resolve().parent.parent;RUNS=HERE/'runs';RES=HERE/'results';SNT=HERE/'interactions'
KS=pathlib.Path(os.environ.get('KSHELL_DIR',pathlib.Path.home()/'kshell'))
ENV=dict(os.environ,OMP_NUM_THREADS=os.environ.get('OMP_NUM_THREADS',str(os.cpu_count())),OMP_STACKSIZE='512m')
# ------------------------------------------------------------- interaction file made here: surface delta interaction
ORB=[('g9/2',0,4,9),('d5/2',1,2,5),('g7/2',0,4,7),('d3/2',1,2,3),('s1/2',2,0,1)]       # name, n, l, 2j; same order for p and n
@lru_cache(None)
def cg(a,al,b,be,J,M):
    """Clebsch-Gordan coefficient <a/2 al/2 b/2 be/2|J M> (Racah's formula); a, al, b, be are twice the angular momenta."""
    if al+be!=2*M or abs(M)>J or not abs(a-b)<=2*J<=a+b:return 0.
    F=math.factorial;c=2*J;h=lambda x:F(x//2)
    n=math.sqrt((c+1)*h(a+b-c)*h(a-b+c)*h(-a+b+c)/h(a+b+c+2)*h(c+2*M)*h(c-2*M)*h(a-al)*h(a+al)*h(b-be)*h(b+be));s=0.
    for k in range((a+b-c)//2+1):
        d=(k,(a+b-c)//2-k,(a-al)//2-k,(b+be)//2-k,(c-b+al)//2+k,(c-a-be)//2+k)
        if min(d)>=0:s+=(-1)**k/math.prod(map(F,d))
    return n*s
def sdi(a,b,c,d,J,T,A):
    """<ab;JT|V|cd;JT> of the surface delta interaction, normalized states, isospin formalism (Brussaard and Glaudemans). a..d: index in ORB."""
    la,lb,lc,ld=[ORB[i][2] for i in (a,b,c,d)];ja,jb,jc,jd=[ORB[i][3] for i in (a,b,c,d)];f=(-1)**sum(ORB[i][1] for i in (a,b,c,d))*A/2/(2*J+1)*math.sqrt((ja+1)*(jb+1)*(jc+1)*(jd+1)/((1+(a==b))*(1+(c==d))))
    x=(-1)**(la+lc+(jb+jd)//2)*cg(jb,-1,ja,1,J,0)*cg(jd,-1,jc,1,J,0)*(1-(-1)**(la+lb+J+T))
    return f*(x-cg(jb,1,ja,1,J,1)*cg(jd,1,jc,1,J,1)*(1+(-1)**T))
def like(a,b,c,d,J,A):return sdi(a,b,c,d,J,1,A)
def unlike(a,b,c,d,J,A0,A1):
    """Proton in a, neutron in b. Wave functions with interchanged orbits carry the phase (-1)^(ja+jb+J+T)."""
    s=0.
    for T,A in ((0,A0),(1,A1)):
        if (a==b and (J+T)%2==0) or (c==d and (J+T)%2==0):continue
        g=1.
        (p,q),(r,t)=(a,b),(c,d)
        if p>q:g*=(-1)**((ORB[p][3]+ORB[q][3])//2+J+T);p,q=q,p
        if r>t:g*=(-1)**((ORB[r][3]+ORB[t][3])//2+J+T);r,t=t,r
        s+=g*sdi(p,q,r,t,J,T,A)
    return .5*math.sqrt((1+(a==b))*(1+(c==d)))*s
def write_sdi(name,A0,A1,esp=(-6.5,0.,.17,2.2,1.6),folder=SNT):
    """Interaction file for the shell g9/2 d5/2 g7/2 d3/2 s1/2 above 80Zr. esp: single-particle energies of 100Sn+1 (hole energy for g9/2) in MeV;
    the energies for the core 80Zr follow by subtracting the monopole interaction with the 20 nucleons in g9/2. A0, A1 in MeV (attractive for V = -A)."""
    n=len(ORB);Js=lambda a,b:range(abs(ORB[a][3]-ORB[b][3])//2,(ORB[a][3]+ORB[b][3])//2+1);L=[]
    par=lambda *i:sum(ORB[k][2] for k in i)%2==0
    for off in (0,n):
        for i in range(n):
            for j in range(i,n):
                for k in range(n):
                    for l in range(k,n):
                        if (k,l)<(i,j) or not par(i,j,k,l):continue
                        for J in sorted(set(Js(i,j))&set(Js(k,l))):
                            if (i==j or k==l) and J%2:continue
                            v=like(i,j,k,l,J,A1)
                            if abs(v)>1e-9:L.append((i+1+off,j+1+off,k+1+off,l+1+off,J,v))
    for i in range(n):
        for j in range(n):
            for k in range(n):
                for l in range(n):
                    if (k,l)<(i,j) or not par(i,j,k,l):continue
                    for J in sorted(set(Js(i,j))&set(Js(k,l))):
                        v=unlike(i,j,k,l,J,A0,A1)
                        if abs(v)>1e-9:L.append((i+1,j+1+n,k+1,l+1+n,J,v))
    V={(x[0],x[1],x[4]):x[5] for x in L if x[:2]==x[2:4]};E=[]
    for i in range(n):                                                               # sum over the filled g9/2 shells of protons and neutrons
        ji=ORB[i][3];m=sum((2*J+1)*V.get((1,i+1,J),0)*(1+(i==0)) for J in Js(0,i))/(ji+1)+sum((2*J+1)*V.get((1,i+1+n,J),0) for J in Js(0,i))/(ji+1);E.append(esp[i]-m)
    o=[f'! surface delta interaction, core 80Zr, A0 = {A0} MeV (T=0), A1 = {A1} MeV (T=1), single-particle energies of 100Sn: '+', '.join(f'{q[0]} {e}' for q,e in zip(ORB,esp)),f' {n} {n}  40 40']
    o+=[f' {i+1+off} {q[1]} {q[2]} {q[3]} {t}   ! {"p" if t<0 else "n"} {q[0]}' for off,t in ((0,-1),(n,1)) for i,q in enumerate(ORB)]
    o+=[f' {2*n} 0']+[f' {i+1+off} {i+1+off} {E[i]:12.6f}' for off in (0,n) for i in range(n)]+[f' {len(L)} 0 0']+[' %d %d %d %d %d %12.6f'%x for x in L]
    pathlib.Path(folder,name).write_text('\n'.join(o)+'\n');return E
# ------------------------------------------------------------- KSHELL
def snt(name):
    """Interaction from ../interactions or, for the published ones (kb3g.snt, gxpf1a.snt, jun45.snt ...), from the KSHELL folder; a link is placed in ../runs."""
    f=SNT/name if (SNT/name).exists() else KS/'snt'/name
    if not (RUNS/name).exists():shutil.copy(f,RUNS/name)
    return name
def partition(name,inter,zp,zn,parity='+',trunc=None):
    """Which orbits may be filled. trunc=(orbit numbers, min, max): total number of particles in these orbits; None: no truncation."""
    p=RUNS/name;p.unlink(missing_ok=True);txt='0\n' if trunc is None else '1\n'+' '.join(map(str,trunc[0]))+f'\n{trunc[1]} {trunc[2]}\n\n'
    r=subprocess.run([sys.executable,str(KS/'bin/gen_partition.py'),snt(inter),name,str(zp),str(zn),parity],cwd=RUNS,input=txt,text=True,capture_output=True)
    if not p.exists():raise RuntimeError(r.stdout[-500:]+r.stderr[-500:])
def kshell(tag,**k):
    """Write tag.input, run kshell.exe, keep the output as tag.log."""
    q=dict(beta_cm=0.,eff_charge='1.5, 0.5',gl='1.0, 0.0',gs='5.585, -3.826',hw_type=2,max_lanc_vec=200,maxiter=300,mode_lv_hdd=0,n_block=0,n_restart_vec=15,is_double_j='.true.',mtot=0,n_eigen=1)|k
    f=lambda n,v:f'"{v}"' if n.startswith('fn_') or n=='op_type_init' else v
    (RUNS/(tag+'.input')).write_text('&input\n'+''.join(f'  {n} = {f(n,v)}\n' for n,v in q.items())+'&end\n');t=time.time()
    with open(RUNS/(tag+'.log'),'w') as o:c=subprocess.run([str(KS/'bin/kshell.exe'),tag+'.input'],cwd=RUNS,stdout=o,stderr=subprocess.STDOUT,env=ENV).returncode
    s=(RUNS/(tag+'.log')).read_text()
    n=re.search(r'Norm :\s*([\d.E+-]+)',s)
    if n and float(n[1])<1e-6:return s,time.time()-t                                 # no strength at all: KSHELL stops, the result is zero
    if c or '<H>' not in s and 'strength function' not in s and 'sum rule' not in s:raise RuntimeError(f'{tag}: KSHELL stopped, see runs/{tag}.log\n'+s[-600:])
    return s,time.time()-t
def levels(s):
    """(energy, 2J, 2T, occupation numbers of p and n orbits) of each state in a log."""
    r=[]
    for b in re.split(r'\n-{20,}',s):
        m=re.search(r'<H>:\s*(-?[\d.]+)\s+<JJ>:.*?J:\s*(\d+)/2',b);t=re.search(r'T:\s*(\d+)/2',b)
        if m:r.append((float(m[1]),int(m[2]),int(t[1]) if t else None,[[float(x) for x in y.split()] for y in re.findall(r'<[pn] Nj>(.*)',b)]))
    return r
dim=lambda s:int(re.search(r'total m-scheme dimension\s+(\d+)',s)[1])
def gamow_teller(tag,inter,core,Z,N,trunc=None,trunc_d=None,parity='+',iterations=150,energies=True):
    """Ground state of the even-even nucleus (Z,N), then its Gamow-Teller strength to the 1+ states of (Z-1,N+1) (beta+ or electron capture).
    B(GT) = |<sigma tau>|^2 without quenching. Energies of the 1+ states are relative to the ground state of the parent, that is to its analog state
    if the interaction conserves isospin."""
    partition(tag+' parent.ptn',inter,Z-core[0],N-core[1],parity,trunc);partition(tag+' daughter.ptn',inter,Z-1-core[0],N+1-core[1],parity,trunc_d or trunc)
    a,t1=kshell(tag+' parent',fn_int=inter,fn_ptn=tag+' parent.ptn',fn_save_wave=tag+' parent.wav');g=levels(a)[0]
    b,t2=kshell(tag+' GT',fn_int=inter,fn_ptn=tag+' daughter.ptn',fn_ptn_init=tag+' parent.ptn',fn_load_wave=tag+' parent.wav',op_type_init='GT',mtot=2,n_eigen=min(10,iterations),maxiter=1,max_lanc_vec=iterations)
    w=re.search(r'sum rule Sum_k B\(GT.*?=\s*([\d.NaN]+)',b);S=re.findall(r'strength function\s+(\d+)\s+(\d+)\s+(-?[\d.]+)\s+([\d.E+-]+)',b);last=max(int(x[0]) for x in S) if S else 0
    st=[(float(x[2])-g[0],float(x[3])) for x in S if int(x[0])==last];tot=float(w[1]) if w and 'N' not in w[1] else 0.
    if not st and tot and (e:=re.findall(r'^\s*\d+\s+(-?\d+\.\d+)\s*$',b,re.M) or [str(x[0]) for x in levels(b)]):st=[(float(e[0])-g[0],tot)]   # all strength in one state
    (RUNS/(tag+' parent.wav')).unlink(missing_ok=True)
    return dict(tag=tag,E=g[0],J=g[1],T=g[2],occ=g[3],total=tot,states=st,iterations=last,dims=(dim(a),dim(b)),seconds=(round(t1),round(t2)))
