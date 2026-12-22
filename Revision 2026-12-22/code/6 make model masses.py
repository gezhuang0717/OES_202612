"""Collect the mass excesses (keV) of the four mass models into inputs/model_masses.csv.
The raw tables are in downloads/research/OES_Models.zip (analysis/data/raw). Reader taken from the repository's fact check.
Run:  python "6 make model masses.py" FOLDER_WITH_RAW_TABLES"""
import os,re,sys
from types import SimpleNamespace
from pathlib import Path
import pandas as pd
a=SimpleNamespace(raw=sys.argv[1])
def read_model(fn):
    """model-mass column located from the header text (RIPL-4: under the 'Mth' label; BSkG4: the 'Mth[MeV]' token)"""
    lines = open(os.path.join(a.raw, fn), "rb").read().decode("latin-1").replace("\r", "\n").split("\n")
    hdr = next(l for l in lines if "Mth" in l)
    t = {}
    if " s fl " in hdr:
        lo, hi = hdr.index("Mth"), hdr.index("Mth") + 3
        for l in lines:
            if l.startswith("#") or not l.strip():
                continue
            toks = [(m.start(), m.end(), m.group()) for m in re.finditer(r"\S+", l)]
            hit = [tk for (s0, s1, tk) in toks if s0 < hi and s1 > lo]
            if hit:
                z, aa = int(toks[0][2]), int(toks[1][2]); t[(z, aa - z)] = float(hit[0]) * 1000
    else:
        col = hdr.replace("#", " ").split().index("Mth[MeV]")
        for l in lines:
            p = l.split()
            if l.startswith("#") or len(p) <= col:
                continue
            try:
                t[(int(p[0]), int(p[1]))] = float(p[col]) * 1000
            except ValueError:
                pass
    return t



F={'WS4':'2014-WS4-RIPL4.dat','HFB-27':'2013-HFB27-RIPL4.dat','FRDM-2012':'2012-FRDM-RIPL4.dat','BSkG4':'2025-BSkG4.txt'}
d=pd.DataFrame({k:pd.Series(read_model(v)) for k,v in F.items()});d.index.names=['Z','N']
d[d.index.get_level_values(0)<=110].round(3).to_csv(Path(__file__).resolve().parents[1]/'inputs/model_masses.csv');print(d.count().to_dict(),d.loc[(50,82)].to_dict())
