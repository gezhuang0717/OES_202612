# Independent re-derivation (no oes package): parse NUBASE2020 directly, compute from S2n definitions.
import sys, json, statistics as st
path = sys.argv[1]; ME = {}; EXT = {}
for l in open(path, encoding='latin-1'):
    if l.startswith('#') or len(l) < 42 or l[7] != '0': continue
    A = int(l[0:3]); Z = int(l[4:7]); m = l[18:31].strip()
    if not m: continue
    ME[(Z, A - Z)] = float(m.replace('#', '')); EXT[(Z, A - Z)] = '#' in m or '#' in l[31:42]
MN = 8071.3181
def s2n(Z, N): return ME[(Z, N - 2)] + 2 * MN - ME[(Z, N)]
def roes(Z, N): return (-1) ** N * (s2n(Z, N) - 0.5 * (s2n(Z, N - 1) + s2n(Z, N + 1)))
def d3(Z, N): return 0.5 * (-1) ** N * (ME[(Z, N + 1)] - 2 * ME[(Z, N)] + ME[(Z, N - 1)])
out = {}
out['Roes_Bi129'] = roes(83, 129)
out['CD_Bi127'] = d3(83, 127) - 0.5 * (d3(82, 127) + d3(84, 127))
out['CD_Sb83'] = d3(51, 83) - 0.5 * (d3(50, 83) + d3(52, 83))
out['CD_Bi132'] = d3(83, 132) - 0.5 * (d3(82, 132) + d3(84, 132))
# post-closure N=82 mean over N=85..88, Z>=8, all masses of the 4-point kernel measured
vals = []
for (Z, N) in ME:
    if 85 <= N <= 88 and Z >= 8:
        need = [(Z, N + 1), (Z, N), (Z, N - 2), (Z, N - 3)]
        if all(k in ME and not EXT[k] for k in need): vals.append(roes(Z, N))
out['post82_mean'] = st.mean(vals); out['post82_n'] = len(vals)
# chart mean Roes_n A>=40 clean
allv = []
for (Z, N) in ME:
    if Z >= 8 and Z + N >= 40:
        need = [(Z, N + 1), (Z, N), (Z, N - 2), (Z, N - 3)]
        if all(k in ME and not EXT[k] for k in need): allv.append(roes(Z, N))
out['mean_Roes_n_A40'] = st.mean(allv); out['n_A40'] = len(allv)
print(json.dumps({k: round(v, 2) for k, v in out.items()}, indent=1))
