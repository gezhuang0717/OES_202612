#!/usr/bin/env python3
"""
tests/test_identities.py -- deterministic checks of the filter algebra and readers.

Run:  python3 -I tests/test_identities.py      (exit code 0 = all pass; prints a table)

Checks
  1. R kernel equals the S2-based definition on random synthetic mass surfaces.
  2. Roes(N) = D3(N) - D3(N-2) exactly.
  3. R annihilates quadratic backgrounds and constant-amplitude staggering.
  4. R responds to a cubic with d^3ME/dN^3 (moments 0,1,2 vanish, third = 6).
  5. K and Abar kernels are orthogonal (no noise-induced K-Abar correlation).
  6. G equals the same-parity second differences of D3 (sum over both parities, /2).
  7. Kernel norms sum w^2 match the paper's table.
  8. mass_1 reader slices a synthetic AME-format line correctly (format logic only).
"""
import os, sys, math, random, tempfile
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from oes import filters as F, data as D   # noqa: E402

results = []
def check(name, ok, detail=""):
    results.append((name, ok, detail))

def surface(fn):
    return {(50, n): D.Entry(fn(n), 1.0, False) for n in range(40, 120)}

rng = random.Random(1)
noise = {n: rng.uniform(-3000, 3000) for n in range(40, 120)}
tab = surface(lambda n: noise[n])

# 1 + 2
dev1 = dev2 = 0.0
for n in range(50, 100):
    r = F.evaluate(tab, 50, n, F.k_R(50, n, "n"))[0]
    s = lambda m: F.s2(tab, 50, m, "n", D.ME_NEUTRON)
    dev1 = max(dev1, abs(r - (s(n) - 0.5 * (s(n - 1) + s(n + 1)))))
    ro = F.evaluate(tab, 50, n, F.k_Roes(50, n, "n"))[0]
    d0 = F.evaluate(tab, 50, n, F.k_D3(50, n, "n"))[0]
    d2 = F.evaluate(tab, 50, n - 2, F.k_D3(50, n - 2, "n"))[0]
    dev2 = max(dev2, abs(ro - (d0 - d2)))
check("R kernel == S2 definition", dev1 < 1e-8, f"max dev {dev1:.1e} keV")
check("Roes == D3(N) - D3(N-2)", dev2 < 1e-8, f"max dev {dev2:.1e} keV")

# 3
q = surface(lambda n: 3.0 * n * n - 700 * n + 5 + 400 * (-1) ** n)
dev3 = max(abs(F.evaluate(q, 50, n, F.k_R(50, n, "n"))[0]) for n in range(50, 100))
check("R kills quadratic + constant OES", dev3 < 1e-8, f"max |R| {dev3:.1e}")

# 4
c = surface(lambda n: 2.0 * n ** 3)
v = F.evaluate(c, 50, 70, F.k_R(50, 70, "n"))[0]
check("R of 2N^3 equals 12 (= d3ME/dN3)", abs(v - 12.0) < 1e-6, f"value {v}")

# 5
dot = max(abs(sum(w * F.k_Abar(50, n, "n").get(k, 0) for k, w in F.k_K(50, n, "n").items())) for n in (60, 61))
check("K . Abar kernels orthogonal", dot < 1e-12, f"dot {dot}")

# 6
dev6 = 0.0
for n in range(55, 95):
    g = F.evaluate(tab, 50, n, F.k_G(50, n, "n"))[0]
    d3 = lambda m: F.evaluate(tab, 50, m, F.k_D3(50, m, "n"))[0]
    rhs = 0.5 * ((d3(n + 2) - 2 * d3(n) + d3(n - 2)) + (d3(n + 3) - 2 * d3(n + 1) + d3(n - 1)))
    dev6 = max(dev6, abs(g - rhs))
check("G == 1/2 sum of same-parity d2(D3)", dev6 < 1e-8, f"max dev {dev6:.1e} keV")

# 7
expect = {"CD": 2.25, "D3": 1.5, "R": 2.5, "K": 3.0, "Abar": 1.75, "G": 4.5, "C": 3.75}
ok7 = all(abs(F.kernel_norm2(F.FILTERS[k](50, 85, "n")) - v) < 1e-12 for k, v in expect.items())
check("kernel norms", ok7, str(expect))

# 8  synthetic AME mass_1 line (format logic only, not a real AME2026 record)
line = "0" + "%3d%5d%5d%5d %-3s%-4s %14s%12s" % (32, 82, 50, 132, "Sn", "x", "-76546.600", "2.000") + "\n"
with tempfile.NamedTemporaryFile("w", suffix="mass_1.mas26", delete=False) as fh:
    fh.write("header line that should be ignored\n" + line)
t = D.read_ame_mass1(fh.name)
check("mass_1 reader (synthetic line)", t.get((50, 82)) == D.Entry(-76546.6, 2.0, False), str(t))

# 9  C(Z,N) = CD(N) - CD(N-2), CD = perpendicular three-point contrast of D3
tab2 = {(z, n): D.Entry(rng.uniform(-3000, 3000), 1.0, False) for z in range(48, 54) for n in range(40, 120)}
def cd(z, n):
    f = lambda zz, nn: F.evaluate(tab2, zz, nn, F.k_D3(zz, nn, "n"))[0]
    return f(z, n) - 0.5 * (f(z - 1, n) + f(z + 1, n))
dev9 = max(abs(F.evaluate(tab2, 51, n, F.k_C(51, n, "n"))[0] - (cd(51, n) - cd(51, n - 2))) for n in range(50, 100))
check("C == CD(N) - CD(N-2)", dev9 < 1e-8, f"max dev {dev9:.1e} keV")
dev10 = max(abs(F.evaluate(tab2, 51, n, F.k_CD(51, n, "n"))[0] - cd(51, n)) for n in range(50, 100))
check("k_CD kernel == CD definition", dev10 < 1e-8, f"max dev {dev10:.1e} keV")
# 11  K(N+1/2) = [delta2n(N) - delta2n(N-1)]/2  with CoN_PT shell gap delta2n(N) = S2n(N) - S2n(N+2)
s2 = lambda m: F.s2(tab, 50, m, "n", D.ME_NEUTRON)
dev11 = max(abs(F.evaluate(tab, 50, n, F.k_K(50, n, "n"))[0] - 0.5 * ((s2(n) - s2(n + 2)) - (s2(n - 1) - s2(n + 1)))) for n in range(50, 100))
check("K == [d2n(N) - d2n(N-1)]/2", dev11 < 1e-8, f"max dev {dev11:.1e} keV")
# 12  Delta5 (binding-energy convention) = [D3(N-1) + 2 D3(N) + D3(N+1)]/4
def d5(n):
    B = lambda m: -noise[m]                       # B = -ME + linear terms; linear terms cancel in a 4th difference
    return ((-1) ** n) / 8 * (B(n + 2) - 4 * B(n + 1) + 6 * B(n) - 4 * B(n - 1) + B(n - 2))
d3t = lambda m: F.evaluate(tab, 50, m, F.k_D3(50, m, "n"))[0]
dev12 = max(abs(d5(n) - 0.25 * (d3t(n - 1) + 2 * d3t(n) + d3t(n + 1))) for n in range(50, 100))
check("Delta5 == [D3(N-1)+2D3(N)+D3(N+1)]/4", dev12 < 1e-8, f"max dev {dev12:.1e} keV")

# 13  token-based NUBASE reader == fixed-column parse of NUBASE2020 (every ground state)
raw20 = os.path.join(os.path.dirname(__file__), "..", "data", "raw", "2020_nubase_4.mas20.txt")
if os.path.exists(raw20):
    tok = D.read_nubase(raw20); fixed = {}
    for l in open(raw20, encoding="latin-1"):
        if l.startswith("#") or len(l) < 42 or l[7] != "0": continue
        m_, d_ = l[18:31].strip(), l[31:42].strip()
        if m_: fixed[(int(l[4:7]), int(l[0:3]) - int(l[4:7]))] = (float(m_.replace("#", "")), float(d_.replace("#", "")), "#" in m_ or "#" in d_)
    same = all(tuple(tok[k]) == fixed[k] for k in fixed) and set(tok) == set(fixed)
    check("NUBASE token reader == fixed columns (2020)", same, f"{len(fixed)} nuclides")

# 14  C_Delta on the neutron and proton axes: C_Dn(Z,N) = (-1)^(N+Z) C_Dp(Z,N), and both equal
#     -(1/4)(-1)^N times the unit-step mixed fourth difference d2_N d2_Z ME (a 3x3 stencil)
import random
random.seed(7)
tab2 = {(z, n): D.Entry(random.uniform(-5e4, 5e4), 1.0, False) for z in range(20, 40) for n in range(20, 40)}
dev14, dev14b = 0.0, 0.0
for z in range(22, 38):
    for n in range(22, 38):
        cn = F.evaluate(tab2, z, n, F.k_CD(z, n, "n"))[0]
        cp = F.evaluate(tab2, z, n, F.k_CD(z, n, "p"))[0]
        dev14 = max(dev14, abs(cn - (-1) ** ((n + z) % 2) * cp))
        mixed = sum(a * b * tab2[(z + dz, n + dn)].me for dz, a in ((-1, 1), (0, -2), (1, 1)) for dn, b in ((-1, 1), (0, -2), (1, 1)))
        dev14b = max(dev14b, abs(cn - (-0.25) * (-1) ** (n % 2) * mixed))
check("C_Dn = (-1)^(N+Z) C_Dp  (random surface)", dev14 < 1e-6, f"max dev {dev14:.1e} keV")
check("C_Dn = -(1/4)(-1)^N d2_N d2_Z ME", dev14b < 1e-6, f"max dev {dev14b:.1e} keV")

w = max(len(r[0]) for r in results)
for name, ok, det in results:
    print(f"{'PASS' if ok else 'FAIL'}  {name:<{w}}  {det}")
sys.exit(0 if all(r[1] for r in results) else 1)
