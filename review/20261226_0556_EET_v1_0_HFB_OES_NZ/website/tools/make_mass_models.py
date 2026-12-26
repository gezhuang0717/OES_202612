#!/usr/bin/env python3
"""Build static/data/massmodels.json for the chart of nuclides (theory masses, drip lines, process paths).

Inputs (all in tools/data/):
  massmodels/<key>.txt   one nucleus per line: Z A ME(MeV) beta2   ('#' = comment; '-' = unavailable beta2)
                         HFB-17 comes from import_hfb17.py. HFB-24 uses the 8392-row ULB snapshot.
                         frdm1995 and hfbd1m were extracted from TALYS-1.95 structure/masses/{moller,hfbd1m}
                         (copy on the PSSD: /Volumes/PSSD/codex/talys/TALYS-1.95-macos-arm64-v2/).
  paths/r-process-etfsi.csv  N,Z   r-process path digitised from ApJ 815, 82 (2015), Fig. 2 (doi:10.1088/0004-637X/815/2/82)
  paths/rp-process.txt       N Z   illustrative approximate rp-process path

Add another model (e.g. FRDM2012, WS4): put <key>.txt in the same format into massmodels/ and add an entry to MODELS.
Run:  python3 tools/make_mass_models.py
"""
import json, pathlib, hashlib, math
if __package__:
    from .import_hfb17 import META as HFB17
    from .import_bruslib import META as BRUSLIB
    from .import_ktuy import META as KTUY
    from .import_ws4 import META as WS4
else:
    from import_hfb17 import META as HFB17
    from import_bruslib import META as BRUSLIB
    from import_ktuy import META as KTUY
    from import_ws4 import META as WS4
ROOT = pathlib.Path(__file__).resolve().parents[1]
D = ROOT / "tools/data"
MODELS = {
    "frdm1995": {"name": "FRDM1992 (published 1995)", "ref": "P. Möller, J.R. Nix, W.D. Myers, W.J. Swiatecki, At. Data Nucl. Data Tables 59, 185 (1995)", "url": "https://doi.org/10.1006/adnd.1995.1002"},
    "frdm2012": {"name": "FRDM2012 (published 2016)", "ref": "P. Möller, A.J. Sierk, T. Ichikawa, H. Sagawa, At. Data Nucl. Data Tables 109–110, 1–204 (2016)", "url": "https://doi.org/10.1016/j.adt.2015.10.002"},
    "hfb17": HFB17,
    "hfbd1m": {"name": "HFB-D1M (Gogny)", "ref": "S. Goriely, S. Hilaire, M. Girod, S. Péru, Phys. Rev. Lett. 102, 242501 (2009)", "url": "https://doi.org/10.1103/PhysRevLett.102.242501"},
}
MODELS.update({k:{f:v[f] for f in ('name','ref','url')} for k,v in BRUSLIB.items()})
MODELS['ktuy05'] = {f:KTUY[f] for f in ('name','ref','url')}
MODELS.update(WS4)

def read_model(path):
    rows = []
    for line in path.read_text().splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        Z, A, me, b2 = line.split()[:4]
        Z, A = int(Z), int(A)
        me = float(me)
        b2 = None if b2 == '-' else float(b2)
        if not (0 < Z <= A and math.isfinite(me) and (b2 is None or math.isfinite(b2))):
            raise ValueError(f'Invalid normalized row: {line}')
        rows.append([Z, A - Z, me * 1000, None if b2 is None else b2 * 1000])   # keV, beta2 × 1000; retain source precision
    if len({tuple(r[:2]) for r in rows}) != len(rows):
        raise ValueError(f'Duplicate normalized identity: {path.name}')
    return rows

def read_path(path, sep=None):
    pts = []
    for line in path.read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#") or line[0].isalpha():
            continue
        n, z = [int(float(x)) for x in line.replace(",", " ").split()[:2]]
        pts.append([z, n])
    return pts

def write_changed(path, text):
    if not path.is_file() or path.read_text() != text:
        path.write_text(text)

# Pin identity independently of file names and mutable sidecars. Do not mix HFB-24 distributions.
HFB_PINS = {
    "hfb17": (8388, "5f92c8dd857937cf44e971a741ae32abc91bd6bb2e53cd96845e4f77bcb75a1c",
              "24ae96856317da1b7f8edc56bea682fc011672e33b13d8a7bf486dd20790c43f",
              "10.1103/PhysRevLett.102.152503"),
    "hfb24": (8392, "d6f15b329e345e113025fa02511a6b266a1ab830eff6d44440c3c161a33a630e",
              "23ced4dcf37a9ba7a06130dce16f9148a17e4591118857c6779e3ff06a76f63e",
              "10.1103/PhysRevC.88.024308"),
}

def verify_hfb(key, file, rows, info):
    count, sha, raw, doi = HFB_PINS[key]
    if (hashlib.sha256(file.read_bytes()).hexdigest() != sha or
        info.get('normalized_sha256') != sha or info.get('raw_sha256') != raw or
        len(rows) != count or info.get('rows') != count or info.get('doi') != doi or
        info.get('url') != 'https://doi.org/'+doi or info.get('uncertainty', False) is not None or
        any(info.get(k) != v for k,v in MODELS[key].items())):
        raise ValueError(f"{key} provenance mismatch. Check model, edition, citation and hashes.")

def main():
    out = {"models": {}, "paths": {}}
    for key, meta in MODELS.items():
        f = D / "massmodels" / f"{key}.txt"
        if key in HFB_PINS and not f.is_file():
            raise ValueError(f"Missing pinned model {key}")
        if f.exists():
            provenance = D / "massmodels" / f"{key}-source.json"
            rows = read_model(f)
            source = json.loads(provenance.read_text()) if provenance.exists() else {"lineage":"legacy TALYS1.95 normalized extraction; see citation"}
            if key in HFB_PINS:
                verify_hfb(key, f, rows, source)
            out["models"][key] = {**meta, "rows": rows, "uncertainty": None, "source": source}
    out["paths"]["r"] = {"name": "r-process path (ETFSI masses)", "ref": "digitised from ApJ 815, 82 (2015), Fig. 2", "url": "https://doi.org/10.1088/0004-637X/815/2/82",
                         "pts": read_path(D / "paths/r-process-etfsi.csv")}
    out["paths"]["rp"] = {"name": "rp-process path (approximate)", "ref": "illustrative approximate path; not a calculated trajectory", "url": "", "pts": read_path(D / "paths/rp-process.txt")}
    # RIPL-4 tables are pinned numerical inputs. Preserve provider-specific units and missing values.
    for key in ('bskg3','d1m','frdm12','hfb27','ws4'):
        table = ROOT / 'static/data' / f'ripl4-{key}.json'
        out['models']['ripl4_'+key] = json.loads(table.read_text(encoding='utf-8'))
    dst = ROOT / "static/data/massmodels.json"
    write_changed(dst, json.dumps(out, separators=(",", ":"), ensure_ascii=False, allow_nan=False))
    print(f"Wrote {dst.relative_to(ROOT)}: " + ", ".join(f"{k} {len(v['rows'])}" for k, v in out["models"].items())
          + f"; paths r {len(out['paths']['r']['pts'])}, rp {len(out['paths']['rp']['pts'])}; {dst.stat().st_size // 1024} kB")
    # Lightweight index plus independent model payloads. Browser loads selected models only.
    parts=ROOT/'static/data/massmodels';parts.mkdir(exist_ok=True)
    index={'models':{},'paths':out['paths']}
    for key,m in out['models'].items():
        payload=json.dumps(m,separators=(',',':'),ensure_ascii=False,allow_nan=False)
        location = (ROOT/'static/data'/f"{key.replace('_','-')}.json") if key.startswith('ripl4_') else parts/f'{key}.json'
        write_changed(location,payload)
        index['models'][key]={k:v for k,v in m.items() if k!='rows'}
        index['models'][key].update(data_url=location.relative_to(ROOT/'static/data').as_posix(),row_count=len(m['rows']),payload_sha256=hashlib.sha256(payload.encode()).hexdigest())
    write_changed(ROOT/'static/data/massmodels-index.json',json.dumps(index,separators=(',',':'),ensure_ascii=False,allow_nan=False))

if __name__ == '__main__':
    main()

