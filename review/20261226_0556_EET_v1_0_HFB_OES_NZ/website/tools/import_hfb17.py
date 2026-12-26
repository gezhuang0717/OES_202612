"""Rebuild BSk17 from separately pinned numerical distributions, with no network access."""
from pathlib import Path
import argparse
import hashlib
import json
import math

O2_URL = "https://raw.githubusercontent.com/awsteiner/o2scl/d68532ff31e59dac65844c3d387e1388cb71a770/data/o2scl/nucmass/hfb17.o2"
LISE_URL = "https://raw.githubusercontent.com/Kaloyano/LISE-Linux-Examples/79d09d10d03a2374618ccc981f7ef842e1bf2347/lisecfg/LME/hfb17.lme"
O2_HASH = "24ae96856317da1b7f8edc56bea682fc011672e33b13d8a7bf486dd20790c43f"
LISE_HASH = "40fea7a58bb5916595b88d7e0ebc2c50c8b7fd335c8053d9ddc47a0dbfec785e"
DOI = "10.1103/PhysRevLett.102.152503"
META = dict(name="HFB-17 (BSk17)", ref="S. Goriely, N. Chamel, J. M. Pearson, Phys. Rev. Lett. 102, 152503 (2009)",
            url="https://doi.org/"+DOI)

def require(condition, message):
    if not condition:
        raise ValueError(message)

def recover(o2, lise):
    import h5py
    for p, expected in [(o2, O2_HASH), (lise, LISE_HASH)]:
        require(hashlib.sha256(p.read_bytes()).hexdigest() == expected, "Unexpected input bytes "+p.name)
    with h5py.File(o2) as f:
        t = f["hfb17.o2"][:]
        require(len(t) == int(f["nrecords"][0]) == 8389 and bytes(f["orig_file"][:]) == b"hfb17-plain", "Unexpected HDF identity")
    rows, skipped, seen = {}, [], set()
    for r in t:
        z,n,a = (int(r[field]) for field in ("Proton number","Neutron number","Atomic number"))
        m,b = (float(r[field]) for field in ("Calculated mass excess","Beta 2 deformation"))
        require((z,n) not in seen and z+n == a and 8 <= z <= 110 and 8 <= n <= 300, "Invalid (Z,N,A)")
        seen.add((z,n))
        if m == 1e99:
            skipped.append([z,n])
            continue
        require(abs(m) < 1000 and abs(b) < 2 and all(round(v,2)==v for v in (m,b)), "Invalid scale or precision")
        rows[z,n] = m,b
    require(skipped == [[105,150]] and len(rows)==8388, "Unexpected missing mass")
    check = {}
    for line in lise.read_text(encoding="ascii").splitlines():
        p = line.split()
        z,n = divmod(int(p[0]),1000)
        if min(z,n) < 8:
            continue
        if len(p)==1 and (z,n)==(105,150):
            continue
        require((z,n) not in check and len(p)==2, "Unexpected LME record")
        check[z,n] = float(p[1])
    require(check == {k:v[0] for k,v in rows.items()}, "LME identity or mass disagreement")
    stats = {}
    for axis, field, dz, dn, free in [('Sn','Neutron separation energy',0,1,8.07131807),
                                       ('Sp','Proton separation energy',1,0,7.288971083)]:
        errors = []
        for r in t:
            z,n = int(r['Proton number']),int(r['Neutron number'])
            if (z,n) in rows and (z-dz,n-dn) in rows and r[field]!=1e99:
                errors.append(abs(rows[z-dz,n-dn][0]+free-rows[z,n][0]-float(r[field])))
        require(len(errors)=={'Sn':8284,'Sp':8140}[axis] and max(errors)<0.016, "Separation energy mismatch")
        stats[axis+'_checks'] = len(errors)
        stats[axis+'_maximum_difference_MeV'] = round(max(errors),10)
    norm = "# HFB-17 (BSk17) from hfb17-plain via O2scl. Z A Mcal(MeV) beta2\n"
    norm += ''.join(f"{z} {z+n} {m:.2f} {b:.2f}\n" for (z,n),(m,b) in sorted(rows.items()))
    source = dict(**META,doi=DOI,table_url=O2_URL,raw_sha256=O2_HASH,original_file="hfb17-plain",
                  normalized_sha256=hashlib.sha256(norm.encode()).hexdigest(),rows=len(rows),
                  mass_precision_keV=10,beta2_precision=0.01,uncertainty=None,missing_ZN=skipped,
                  validation=dict(**stats, tolerance_MeV=0.016, mass_crosscheck=LISE_URL,
                                  mass_crosscheck_sha256=LISE_HASH,exact_mass_matches=len(check)),
                  note="Only finite tabulated masses. 255Db is blank in both sources. Beta2 from O2scl. Ignore stale HDF reference. The error column is a residual. Earlier 9985-row website exports under this key must be recomputed.")
    return norm.encode(), (json.dumps(source,indent=2,ensure_ascii=False)+'\n').encode()

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("o2", type=Path)
    p.add_argument("lise", type=Path)
    p.add_argument("--out",type=Path,required=True,help="Use a new empty directory for independent readback.")
    args=p.parse_args()
    norm,meta=recover(args.o2,args.lise)
    args.out.mkdir(parents=True,exist_ok=True)
    for name,data in [("hfb17.txt",norm),("hfb17-source.json",meta)]:
        with (args.out/name).open("xb") as file:
            file.write(data)
