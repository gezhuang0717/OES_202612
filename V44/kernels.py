"""
oes.filters -- exact linear mass kernels and their evaluation.

Every filter F used here is a fixed linear combination of atomic mass excesses,
    F(Z, N) = sum_k w_k * ME(Z + dz_k, N + dn_k)   (+ constant for S2 only),
so it is fully described by a *kernel*: a dict {(dz, dn): weight}.  This gives
  * the value on any mass table (experiment or model) with one function;
  * the exact uncertainty  sigma^2 = w^T C w  (diagonal C if no covariance given);
  * the exact list of masses used, hence a clean "measured-only" flag.

Axis convention
  axis = 'n': the filter runs along an isotopic chain (shifts in N, Z fixed)
  axis = 'p': the filter runs along an isotonic chain (shifts in Z, N fixed)
  'parity' p = N for axis 'n', Z for axis 'p';  s = (-1)^p.

Definitions (written for axis 'n'; 'p' identical with N <-> Z):
  D2(N)    = ME(N+1) - 2 ME(N) + ME(N-1)
  D3(N)    = s/2 * D2(N)                              three-point OES indicator
  R(N)     = S2(N) - [S2(N-1)+S2(N+1)]/2
           = 1/2 [ME(N+1) - 2ME(N) + 2ME(N-2) - ME(N-3)]   (ME(N-1) drops out)
  Roes(N)  = s * R(N) = D3(N) - D3(N-2)               (exact identity)
  K(N+1/2) = R(N) + R(N+1)                            shell-gap difference (not free of OES leakage; see paper Sec. II)
  Abar(N+1/2) = [Roes(N) + Roes(N+1)]/2               OES increment (not free of curvature leakage)
  G(N0)    = [Roes(N0+2)+Roes(N0+3) - Roes(N0) - Roes(N0+1)]/2   curvature of D3
  CD(Z,N)  = D3(Z,N) - [D3(Z-1,N) + D3(Z+1,N)]/2    odd-nucleon quenching of D3
  C(Z,N)   = Roes(Z,N) - [Roes(Z-1,N) + Roes(Z+1,N)]/2  (axis 'n'; perpendicular
             three-point contrast: effect of the odd proton on the neutron gradient)

How to add a filter: write a function returning a kernel dict and register it in
FILTERS.  Nothing else needs to change.
"""
import math

R1D = {+1: 0.5, 0: -1.0, -2: 1.0, -3: -0.5}   # R kernel along the axis
D21D = {+1: 1.0, 0: -2.0, -1: 1.0}             # second difference


def parity(Z, N, axis):
    return N if axis == "n" else Z


def _to2d(k1d, axis, shift=0, perp=0, scale=1.0, into=None):
    """Place a 1-D kernel on the (dz, dn) grid, shifted by `shift` along the axis
    and `perp` across it, multiplied by `scale`; accumulate into `into`."""
    out = {} if into is None else into
    for j, w in k1d.items():
        key = (j + shift, perp) if axis == "p" else (perp, j + shift)
        out[key] = out.get(key, 0.0) + scale * w
    return out


def _clean(k):
    return {key: w for key, w in k.items() if abs(w) > 1e-14}


# ---------------------------------------------------------------- kernels
def k_D3(Z, N, axis):
    s = (-1) ** parity(Z, N, axis)
    return _clean(_to2d(D21D, axis, scale=0.5 * s))


def k_R(Z, N, axis):
    return _clean(_to2d(R1D, axis))


def k_Roes(Z, N, axis):
    s = (-1) ** parity(Z, N, axis)
    return _clean(_to2d(R1D, axis, scale=s))


def k_K(Z, N, axis):
    k = _to2d(R1D, axis)
    _to2d(R1D, axis, shift=1, into=k)
    return _clean(k)


def k_Abar(Z, N, axis):
    s = (-1) ** parity(Z, N, axis)
    k = _to2d(R1D, axis, scale=0.5 * s)
    _to2d(R1D, axis, shift=1, scale=-0.5 * s, into=k)   # Roes(N+1) = -s R(N+1)
    return _clean(k)


def k_G(Z, N, axis):
    p = parity(Z, N, axis)
    k = {}
    for m, c in ((0, -0.5), (1, -0.5), (2, 0.5), (3, 0.5)):
        _to2d(R1D, axis, shift=m, scale=c * (-1) ** (p + m), into=k)
    return _clean(k)


def k_C(Z, N, axis):
    """Perpendicular contrast of Roes.  Neighbours across the axis share the sign s."""
    s = (-1) ** parity(Z, N, axis)
    k = _to2d(R1D, axis, scale=s)
    _to2d(R1D, axis, perp=-1, scale=-0.5 * s, into=k)
    _to2d(R1D, axis, perp=+1, scale=-0.5 * s, into=k)
    return _clean(k)


def k_CD(Z, N, axis):
    """Odd-nucleon contrast of D3 across the axis: D3(x) - [D3(x-1) + D3(x+1)]/2 at fixed parity sign.
    C = CD(N) - CD(N-2) exactly.  9 masses."""
    s = (-1) ** parity(Z, N, axis)
    k = _to2d(D21D, axis, scale=0.5 * s)
    _to2d(D21D, axis, perp=-1, scale=-0.25 * s, into=k)
    _to2d(D21D, axis, perp=+1, scale=-0.25 * s, into=k)
    return _clean(k)


FILTERS = {"D3": k_D3, "CD": k_CD, "R": k_R, "Roes": k_Roes, "K": k_K, "Abar": k_Abar, "G": k_G, "C": k_C}


# ---------------------------------------------------------------- evaluation
def evaluate(table, Z, N, kernel, cov=None):
    """Apply `kernel` at (Z, N) on `table`.

    Returns (value, sigma, measured) or None if a mass is missing.
      measured = True when no mass in the kernel is extrapolated ('#').
      cov: optional callable cov((Z1,N1),(Z2,N2)) -> covariance in keV^2; if None the
           diagonal (uncorrelated) approximation sigma^2 = sum (w sigma)^2 is used.
    """
    keys, ws, val, meas = [], [], 0.0, True
    for (dz, dn), w in kernel.items():
        key = (Z + dz, N + dn)
        e = table.get(key)
        if e is None:
            return None
        val += w * e.me
        meas = meas and not e.extrapolated
        keys.append(key)
        ws.append(w)
    if cov is None:
        var = sum((w * table[k].sigma) ** 2 for k, w in zip(keys, ws))
    else:
        var = sum(wi * wj * cov(ki, kj) for ki, wi in zip(keys, ws) for kj, wj in zip(keys, ws))
    return val, math.sqrt(var), meas


def s2(table, Z, N, axis, me_nucleon):
    """Two-nucleon separation energy S2n (axis 'n') or S2p (axis 'p')."""
    a = table.get((Z, N))
    b = table.get((Z, N - 2) if axis == "n" else (Z - 2, N))
    if a is None or b is None:
        return None
    return b.me + 2.0 * me_nucleon - a.me


def kernel_norm2(kernel):
    """sum w^2 : the factor such that sigma = sqrt(sum w^2) * sigma_m for equal errors."""
    return sum(w * w for w in kernel.values())


def frequency_response(kernel_1d, k):
    """|H(k)| = |sum_j w_j exp(i k j)| of a 1-D kernel {offset: weight} (k in rad/nucleon)."""
    re = sum(w * math.cos(k * j) for j, w in kernel_1d.items())
    im = sum(w * math.sin(k * j) for j, w in kernel_1d.items())
    return math.hypot(re, im)
