"""Build the offline HTML from the two audit CSVs using only the Python standard library."""
from pathlib import Path
import csv, json, hashlib, math
here = Path(__file__).resolve().parent
inputs = here.parent / "results"

def read(name):
    with (inputs / name).open(encoding="utf-8",newline="") as stream:
        return [{k:(v if k=="quantity" else float(v) if v else None) for k,v in row.items()} for row in csv.DictReader(stream)]

rows, overview = read("examples.csv"), read("impact.csv")
assert len(rows) == len({(r["A"],r["quantity"]) for r in rows}) == 435
assert len(overview) == len({r["quantity"] for r in overview}) == 29
for r in rows:
    assert r["Z"]+r["N"]==r["A"]
    if r["old"] is None or r["HFB17"] is None:
        assert r["HFB17_minus_old"] is None
    else:
        assert math.isclose(r["HFB17"]-r["old"],r["HFB17_minus_old"],abs_tol=1e-8)
payload = dict(rows=rows, impact=overview, hashes={name:hashlib.sha256((inputs/name).read_bytes()).hexdigest() for name in ("examples.csv","impact.csv")})
src = (here/"template.html.in").read_text(encoding="utf-8")
html = src.replace("@@DATA@@",json.dumps(payload,separators=(',',':'),allow_nan=False).replace("<",r"\u003c"))
(here/"HFB_check.html").write_text(html,encoding="utf-8")
