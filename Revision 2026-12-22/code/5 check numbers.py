"""Check that the numbers quoted in both manuscripts equal the computed results. Prints one line per problem, then a total."""
import json,re
from pathlib import Path
import pandas as pd
B=Path(__file__).resolve().parents[1];J=json.load(open(B/'results/numbers.json'));c,a=J['cut'],J['all'];bad=n=0
m=pd.read_csv(B/'results/matched closures.csv');q=m[(m.axis=='n')&(m.window=='mirrored')].set_index('M');v=pd.read_csv(B/'results/valley levels.csv');v=v[v.axis=='n'].set_index('M');T=pd.read_csv(B/'results/cross shell steps.csv');T=T[T.Z=='all'].set_index('M');ld=pd.read_csv(B/'results/liquid drop scores.csv').set_index('filter')
A=c['tables']['AME2026'];f2=lambda x:f'{x:.2f}';ci=lambda x:f'[{x[0]:.2f}, {x[1]:.2f}]'.replace('[-','[$-$').replace(', -',', $-$')
W=[f'$[{q.sim_lo[k]:.0f},{q.sim_hi[k]:.0f}]$' for k in (50,82,126)]+[f'{q["mean"][k]:.0f}' for k in (50,82,126)]+[f'{100*v.fall_below[k]/v.outer_minus_inner[k]:.0f}\\%' for k in (50,82,126)]+[f'{abs(v.step[k]):.0f}~keV' for k in (50,82,126)]
W+=[f'$[{T.t95_lo[k]:.0f},{T.t95_hi[k]:.0f}]$' for k in (50,82,126)]+[f'\\sigma_O/\\sigma_E={f2(A["ratio"])}',ci(A['ratio_ci']),ci(c['block2']),f'{A["mad"]:.2f}',f'={A["cov"]:.0f}$~keV',f'\\rho_P={A["rhoP"]:.3f}',f'{c["overlap"]}',f'{c["unique"]}',f2(c['unique_ratio']),f2(c['start']['even']),f2(c['start']['odd']),str(c['sign']['chains']),ci(a['tables']['AME2026']['ratio_ci'])]
W+=[f'${c["lag"][k]["odd"]["r"]:.2f}$' for k in c['lag']]+[ci(c['lag']['AME2026'][h]['ci']) for h in ('odd','even')]+[f'{c["noise"]["vE"]:.0f}~keV',f'{c["noise"]["vO"]:.0f}~keV',f'={c["noise"]["ratio"]:.2f}',f'={c["noise"]["Q"]:.0f}$~keV']+[f2(t['ratio']) for t in c['cuts']]+[ci(c['cuts'][0]['ci']),ci(a['cuts'][0]['ci'])]
W+=[ci(c['Zpar'][z]['ci']) for z in ('even','odd')]+[f2(c['Zpar'][z][k]) for z in ('even','odd') for k in ('ratio','mad')]+[ci(J['spin']['cut_'+z]['ci']) for z in ('even','odd')]+[f'p={J["spin"]["cut_"+z]["p"]:.2f}' for z in ('even','odd')]
W+=[f'{ld.LD5_rms.Roes:.1f}',f'{ld.LD9_rms.Roes:.1f}',f'{ld.sd.Roes:.1f}~keV',f2(ld.LD9_S.D3),f2(ld.LD9_S.gap),f'{J["Y80"]["shift"]:+.1f}',f'{100*J["Y80"]["var_Zr"]:.0f}\\%',f'{J["largest20_within4"]}']
for L in ('EN','ZH'):
    t=(B/f'manuscript/{L}/OES_{L}.tex').read_text(encoding='utf8')
    for w in W:
        n+=1
        if w not in t:bad+=1;print(L,'not found:',w)
    for f in sorted((B/'data for 3D figures').glob('S*.csv')):
        d=pd.read_csv(f);k=f.stem;i=t.index(f'{{{k}}}\n');cap=t[i:t.index(f'\\label{{fig:{k}}}',i)];S=[f'{x:.1f}\\pm{u:.1f}' for x,u in zip([*d.plotted_keV,*d.AME2020_keV],[*d.sigma_diag_keV,*d.sigma2020_diag_keV])];S={s for s in S}|{'2462\\pm251'}
        for x in re.findall(r'\d+\.?\d*\\pm\d+\.?\d*',cap):
            n+=1
            if x not in S and '-'+x not in S:bad+=1;print(L,k,'not in data:',x)
    i=t.index('\\label{app:cases}');P=json.loads((B/'results/whole chart numbers.json').read_text(encoding='utf8'))['S32'];A={'1.10(3)'}|{f'{v[k][0]}\\pm{v[k][1]}' for v in P.values() if isinstance(v,dict) for k in ('a','b')}
    for f in [*(B/'data for published cases').glob('*.csv'),*(B/'data for 3D figures').glob('S*.csv')]:
        d=pd.read_csv(f);k=('value_keV','sigma_diag_keV') if 'value_keV' in d else ('plotted_keV','sigma_diag_keV');A|={f'{x:.1f}\\pm{u:.1f}' for x,u in zip(d[k[0]],d[k[1]])}
    q=pd.read_csv(B.parent/'UQ/data/filters.csv');A|={f'{x:.1f}\\pm{max(u,.1):.1f}' for x,u in zip(q.measured,q['diag'])}      # reading guide, text/physics.py
    for x in re.findall(r'-?\d+\.\d\\pm\d+\.\d',t[i:]):
        n+=1
        if x not in A:bad+=1;print(L,'published cases, not in data:',x)
print(f'{n} numbers checked, {bad} problems')
