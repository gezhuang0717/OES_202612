"""Reproduce the external mass-table controls, offline. Python 3.10+ and h5py."""
from pathlib import Path
from decimal import Decimal
import csv, hashlib, json, math, sys
import h5py

ROOT = Path(__file__).resolve().parent
if not __debug__:
    raise RuntimeError("Run without -O so validation is active.")


def file_checks():
    files = json.loads((ROOT / "table_sources.json").read_text())
    assert len(files) == len({f["file"] for f in files}) == 19
    for f in files:
        b = (ROOT / f["file"]).read_bytes()
        assert len(b) == f["bytes"] and hashlib.sha256(b).hexdigest() == f["sha256"], f["file"]
        if f["git_blob"]:
            assert hashlib.sha1(b"blob " + str(len(b)).encode() + b"\0" + b).hexdigest() == f["git_blob"]


def kev(x):
    v = Decimal(str(x)) * 1000
    assert v.is_finite() and v == int(v) and abs(v) < 1_000_000
    return int(v)


def add(d, p, m):
    assert p not in d and min(p) >= 8
    d[p] = kev(m)


def hist_ame(year):
    data = {}
    file = ROOT / ("mass.mas03" if year == 2003 else "mass.mas12")
    for line in file.read_text(encoding="ascii").splitlines()[39:]:
        n, z, a = int(line[4:9]), int(line[9:14]), int(line[14:19])
        m = line[28:41]
        assert a == n+z
        if min(z, n) < 8 or "#" in m or "*" in m:
            continue
        assert (z,n) not in data
        data[z,n] = float(m)        # AME table already gives keV
    assert len(data) == {2003:2149,2012:2353}[year]
    return data


def hdf(v):
    path = ROOT / f"hfb{v}.o2"
    with h5py.File(path) as src:
        t = src[path.name][:]
        assert len(t) == int(src["nrecords"][0]) == {17:8389,24:8388,27:9482}[v]
        assert bytes(src["orig_file"][:]).decode() == {17:"hfb17-plain",24:"hfb24-dat",27:"hfb27-dat"}[v]
    d, beta, missing, keys = {}, {}, [], set()
    for r in t:
        p = z, n = int(r["Proton number"]), int(r["Neutron number"])
        assert z+n == int(r["Atomic number"]) and p not in keys
        keys.add(p)
        m = float(r["Calculated mass excess"])
        if m == 1e99:
            missing.append(p)
            continue
        add(d,p,m)
        beta[p] = float(r["Beta 2 deformation"])
        assert d[p] % 10 == 0 and math.isfinite(beta[p]) and abs(beta[p]) < 1
    assert missing == {17:[(105,150)],24:[],27:[]}[v] and len(d) == (9482 if v==27 else 8388)
    energies = {}
    for label, dz, dn, sign, off in [
            ("Neutron separation energy",0,-1,1,8071.31714),
            ("Proton separation energy",-1,0,1,7288.97059),
            ("Beta-decay energy",1,-1,-1,0)]:
        check = []
        for r in t:
            p = z,n = int(r["Proton number"]),int(r["Neutron number"])
            q = z+dz,n+dn
            if p in d and q in d and float(r[label]) != 1e99:
                check.append(abs(sign*(d[q]-d[p])+off-kev(r[label])))
        assert len(check) > 8000 and max(check) <= 15.001
        energies[label] = {"n":len(check),"max_abs_keV":round(max(check),5)}
    return d,beta,energies


def lise(v=17):
    d, missing, excluded = {}, [], 0
    for line in (ROOT / f"hfb{v}.lme").read_text().splitlines():
        cols = line.split()
        z,n = divmod(int(cols[0]),1000)
        if min(z,n) < 8:
            excluded += 1
            continue
        if len(cols) == 1:
            missing.append((z,n))
            continue
        add(d,(z,n),cols[1])
    assert missing == {17:[(105,150)],27:[]}[v] and excluded == 84
    return d


def text_table(file, kind):
    d = {}
    for line in (ROOT / file).read_text(encoding="utf-8").splitlines():
        if line.strip() and not line.startswith("#"):
            x,y,m,*_ = line.split()
            z,k = int(x),int(y)
            n = k if kind=="ZN" else k-z
            add(d,(z,n),m)
    return d


def stats(a,b,mask=None):
    k = a.keys() & b.keys()
    if mask is not None:
        k &= set(mask)
    d = [a[p]-b[p] for p in sorted(k)]
    return dict(n=len(k),exact=sum(x==0 for x in d),le5=sum(abs(x)<=5 for x in d),
                le15=sum(abs(x)<=15 for x in d),mean_keV=round(math.fsum(d)/len(d),6),
                rms_keV=round(math.sqrt(math.fsum(x*x for x in d)/len(d)),6),
                max_abs_keV=round(max(map(abs,d)),6))


def write_csv(path,columns,rows):
    with path.open("w",encoding="ascii",newline="") as out:
        w=csv.writer(out,lineterminator="\n")
        w.writerow(columns)
        w.writerows(rows)


def site_beta(v):
    out = {}
    for line in (ROOT / f"legacy_site{v}.txt").read_text(encoding="utf-8").splitlines():
        if line.strip() and not line.startswith("#"):
            z,a,m,b = line.split()
            p = int(z),int(a)-int(z)
            assert p not in out
            out[p] = int(Decimal(b)*1000)
    return out


def ripl():
    d,beta = {},{}
    for l in (ROOT/"mass-hfb27.dat").read_text().splitlines():
        # (2i4,1x,a2,1x,i1,3f10.3,3f8.3). Skip missing Mth.
        if l.startswith("#") or not l[33:43].strip():
            continue
        p = int(l[:4]), int(l[4:8])-int(l[:4])
        add(d,p,l[33:43])
        b = l[43:51].strip()
        beta[p] = None if b == "-99.999" else int(Decimal(b)*1000)
    rows = json.loads((ROOT/"legacy_site_ripl4-hfb27.json").read_text())["rows"]
    assert len(rows)==len(d)==10175 and list(map(list,sorted([z,n,d[z,n],beta[z,n]] for z,n in d)))==sorted(rows)
    assert sum(v is None for v in beta.values())==196
    return d,beta


def manuscript(name):
    t = {}
    with (ROOT/name).open(encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r["HFB-27"].strip():
                p = int(r["Z"]),int(r["N"])
                m = Decimal(r["HFB-27"])
                assert p not in t and int(m)==m
                t[p] = int(m)
    return t


def check27(old,web):
    r,rb = ripl()
    a27 = text_table("legacy_site27.txt","ZA")
    assert a27 == lise(27)
    ab = site_beta(27)
    assert sum(ab[p]==rb[p] for p in a27) == len(a27) == stats(a27,r)["le5"] == 8386
    m27,_,_ = hdf(27)
    assert stats(m27,a27)["n"]==8385 and stats(m27,a27)["exact"]==3212
    campaigns = {}
    for name,zmax in [("oes_models.csv",110),("nz_models.csv",84)]:
        paper = manuscript(name)
        assert paper == {p:x for p,x in r.items() if p[0]<=zmax}
        campaigns[name] = dict(Zmax=zmax,RIPL4_exact=len(paper),vs_site27=stats(paper,a27))
    left = {p for p in old if p[0] < 110}
    right = old.keys()-left
    assert left == {p for p in web if p[0]<110}
    assert len(left)==8281 and len(right)==1704
    ob,wb = site_beta(17),site_beta(24)
    assert all(ob[p]==wb[p] and abs(old[p]-web[p])<=5 for p in left)
    assert all(ob[p]==rb[p] and abs(old[p]-r[p])<=5 for p in right)
    return (dict(RIPL4_vs_site_RIPL4=10175,sentinel_beta2_null=196,site27_exact_LISE=8386,
                 site27_minus_RIPL4=stats(a27,r),O2scl27_minus_site27=stats(m27,a27),
                 papers=campaigns,
                 legacy17_minus_site24_Z8to109=stats(old,web,left),
                 legacy17_minus_RIPL4_Z110to124=stats(old,r,right),
                 beta_accepted_pairs_Z8to109=len(left),beta_accepted_pairs_Z110to124=len(right)),
            [(z,n,z+n,old[z,n],("HFB24_8392" if z<110 else "HFB27_RIPL4"),
              (web if z<110 else r)[z,n],old[z,n]-(web if z<110 else r)[z,n],
              ob[z,n],(wb if z<110 else rb)[z,n]) for z,n in sorted(old)])


def run():
    file_checks()
    old = text_table("legacy_site17.txt","ZA")
    web = text_table("legacy_site24.txt","ZA")
    a,beta,qa = hdf(17)
    b,_,qb = hdf(24)
    assert a == lise()
    assert len(web) == 8392 and len(old) == 9985
    assert web == text_table("2013-HFB24.txt","ZN") == text_table("jitr_mass_HFB24.dat","ZA") == text_table("nseos_hfb24.data","ZN")
    assert a.keys()-b.keys() == {(81,191)} and b.keys()-a.keys() == {(105,150)}
    assert b.keys() <= web.keys() and web.keys()-b.keys() == {(28,n) for n in range(71,75)}
    assert stats(b,web)["exact"] == 2158 and stats(b,web)["max_abs_keV"] == 4090
    assert stats(old,web)["le15"] == 8281 and stats(old,a)["le15"] == 196
    ame = {year:hist_ame(year) for year in (2003,2012)}
    models = dict(legacy_site17=old,HFB17=a,HFB24_O2scl=b,HFB24_site=web)
    fit = {str(year):{label:stats(mass,model) for label,model in models.items()}
           for year,mass in ame.items()}
    for year,model,rms in [(2003,"HFB17",581),(2012,"HFB24_O2scl",549)]:
        assert abs(fit[str(year)][model]["rms_keV"]-rms) < .5
    comparisons = {}
    for left,right in [("legacy_site17","HFB17"),("legacy_site17","HFB24_site"),
                       ("HFB17","HFB24_O2scl"),("HFB24_O2scl","HFB24_site"),
                       ("HFB17","HFB24_site")]:
        comparisons[left+" minus "+right] = {
            label:stats(models[left],models[right],mask)
            for label,mask in [("all",None),("AME2003",ame[2003]),("AME2012",ame[2012])]}
    h27,legacy = check27(old,web)
    return dict(HFB27_controls=h27,checked_input_files=19,LISE_HFB17_exact=len(a),
                HFB24_site_exact_in_each_external_text_table=len(web),
                tabulated_energy_checks={"HFB17":qa,"HFB24_O2scl":qb},
                AME_minus_model=fit,model_comparisons=comparisons),a,beta,b,web,ame,legacy


if __name__ == "__main__":
    report,a,beta,b,web,ame,legacy = run()
    if len(sys.argv)>1:
        dest=Path(sys.argv[1])
        dest.mkdir(exist_ok=True,parents=True)
        (dest / "validation.json").write_text(json.dumps(report,indent=2)+"\n")
        write_csv(dest/"legacy_identification.csv",["Z","N","A","legacy_keV","matching_table","target_keV","legacy_minus_target_keV","legacy_beta2_x1000","target_beta2_x1000"],legacy)
        write_csv(dest/"hfb17.csv",["Z","N","A","ME_MeV","beta2"],
                  ((z,n,z+n,f"{m/1000:.2f}",f"{beta[z,n]:.2f}") for (z,n),m in sorted(a.items())))
        write_csv(dest/"hfb24_variants.csv",["Z","N","A","O2scl_keV","site_keV","O2scl_minus_site_keV",
                                             "AME2003_nonestimated","AME2012_nonestimated"],
                  ((z,n,z+n,b.get((z,n),""),m,b[z,n]-m if (z,n) in b else "",
                    int((z,n) in ame[2003]),int((z,n) in ame[2012])) for (z,n),m in sorted(web.items())))
    print(json.dumps(report,indent=2))
