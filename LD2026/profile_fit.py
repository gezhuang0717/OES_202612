"""Descriptive free-p fit of each full table. Never used to score 2020 forecasts."""
from pathlib import Path
import numpy as np,pandas as pd
from scipy.optimize import minimize_scalar
# Reuse precisely the readers and basis functions in fit.py without running the CV stage.
from basis import D,design,solve,rms,save,models
steps=[];rows=[]
for src,d in D.items():
    for m in models:
        def cost(p):
            x,names=design(d,m,p);b=solve(x,d.B.values)
            s=rms(x@b-d.B.values)
            steps.append(dict(source=src,model=m,p=p,rms=s,**dict(zip(names,b))))
            return s
        start=len(steps)
        for p in np.linspace(0,1,21):cost(p)
        opt=minimize_scalar(cost,bounds=(0,1),method='bounded',options={'xatol':1e-8})
        assert opt.success
        rows.append(min(steps[start:],key=lambda r:r['rms']))
save(steps,'profile_iterations');save(rows,'free_p')
