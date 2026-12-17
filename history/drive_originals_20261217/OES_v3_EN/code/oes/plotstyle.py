"""
oes.plotstyle -- one publication style for every figure, and a chart-of-nuclides map.

use_style()          set rcParams (vector-friendly fonts, sizes for a 7-inch two-panel width)
chart_map(ax, pts, ...)  draw values on an exact N-Z pixel grid (one square per nuclide)
save(fig, stem)      write <stem>.pdf (vector) and <stem>.png (300 dpi)

Why a pixel grid (pcolormesh) and not scatter: each nuclide is exactly one unit square,
so the map does not change with marker size or dpi, and adjacent squares never overlap.
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import colors

MAGIC = (8, 20, 28, 50, 82, 126)
WIDTH_FULL = 6.4      # inches = text width of the paper (A4, 2.3 cm margins) -> fonts print at their nominal size
WIDTH_HALF = 3.4      # inches, one column

# Okabe-Ito colour-blind-safe palette for categorical series
OKABE = {"black": "#000000", "orange": "#E69F00", "sky": "#56B4E9", "green": "#009E73",
         "yellow": "#F0E442", "blue": "#0072B2", "red": "#D55E00", "purple": "#CC79A7",
         "grey": "#7F7F7F"}
MODEL_COLORS = {"WS4": OKABE["blue"], "HFB-27": OKABE["red"], "FRDM-2012": OKABE["green"],
                "BSkG4": OKABE["purple"], "Experiment": "#000000"}


def use_style():
    plt.rcParams.update({
        "font.family": "DejaVu Sans", "font.size": 8, "axes.labelsize": 8.5,
        "axes.titlesize": 8.5, "legend.fontsize": 7, "xtick.labelsize": 7.5,
        "ytick.labelsize": 7.5, "axes.linewidth": 0.6, "xtick.major.width": 0.6,
        "ytick.major.width": 0.6, "xtick.direction": "in", "ytick.direction": "in",
        "xtick.top": True, "ytick.right": True, "lines.linewidth": 1.0,
        "lines.markersize": 3.5, "errorbar.capsize": 1.5, "legend.frameon": False,
        "savefig.dpi": 300, "figure.dpi": 150, "pdf.fonttype": 42, "ps.fonttype": 42,
        "mathtext.fontset": "dejavusans", "axes.titlepad": 4,
    })


def chart_map(ax, pts, vlim, cmap="RdBu_r", background=None, magic=True, label_magic=True):
    """pts: iterable of (N, Z, value) at integer or half-integer N.  Half-integer N
    (filters defined at N+1/2) are drawn on a half-shifted grid.  Returns the mesh."""
    pts = list(pts)
    Ns = np.array([p[0] for p in pts], float); Zf = np.array([p[1] for p in pts], float)
    offz = 0.5 if np.any(np.abs(Zf - np.round(Zf)) > 0.25) else 0.0
    Zs = np.round(Zf - offz).astype(int)
    vals = np.array([p[2] for p in pts], float)
    off = 0.5 if np.any(np.abs(Ns - np.round(Ns)) > 0.25) else 0.0
    nmin, nmax = int(np.floor(Ns.min())) - 1, int(np.ceil(Ns.max())) + 2
    zmin, zmax = Zs.min() - 1, Zs.max() + 2
    if background is not None:
        bg = np.full((zmax - zmin, nmax - nmin), np.nan)
        for (n, z) in background:
            if nmin <= n < nmax and zmin <= z < zmax:
                bg[z - zmin, n - nmin] = 1
        ax.pcolormesh(np.arange(nmin, nmax + 1) - 0.5, np.arange(zmin, zmax + 1) - 0.5, bg,
                      cmap=colors.ListedColormap(["#E6E6E6"]), shading="flat", rasterized=True)
    grid = np.full((zmax - zmin, nmax - nmin), np.nan)
    for n, z, v in zip(Ns, Zs, vals):
        grid[z - zmin, int(round(n - off)) - nmin] = v
    norm = colors.Normalize(vmin=-vlim, vmax=vlim)
    mesh = ax.pcolormesh(np.arange(nmin, nmax + 1) - 0.5 + off, np.arange(zmin, zmax + 1) - 0.5 + offz,
                         np.ma.masked_invalid(grid), cmap=cmap, norm=norm, shading="flat",
                         rasterized=True)
    if magic:
        for m in MAGIC:
            ax.axvline(m + 0.5, color="0.35", lw=0.35, ls=(0, (2, 2)), zorder=3)
            ax.axhline(m + 0.5, color="0.35", lw=0.35, ls=(0, (2, 2)), zorder=3)
    if label_magic:
        sec = ax.secondary_xaxis("top"); sec.set_xticks([m for m in MAGIC if m >= max(nmin, 28)])
        sec.tick_params(labelsize=6, length=0, pad=1)
        sec2 = ax.secondary_yaxis("right"); sec2.set_yticks([m for m in MAGIC if m >= max(zmin, 28)])
        sec2.tick_params(labelsize=6, length=0, pad=1)
    ax.set_aspect("equal")
    ax.set_xlabel("Neutron number $N$"); ax.set_ylabel("Proton number $Z$")
    return mesh


def panel_label(ax, text, x=0.015, y=0.97):
    ax.text(x, y, text, transform=ax.transAxes, fontsize=9, fontweight="bold", va="top", ha="left")


def save(fig, stem, check=True):
    """Write <stem>.pdf and <stem>.png; first run the layout audit (oes.layoutcheck) and
    merge its findings into layout_report.json next to the figure (empty list = clean)."""
    if check:
        import json, os
        from .layoutcheck import audit
        issues = audit(fig)
        rep = os.path.join(os.path.dirname(stem) or ".", "layout_report.json")
        try:
            with open(rep) as f:
                allrep = json.load(f)
        except (OSError, ValueError):
            allrep = {}
        allrep[os.path.basename(stem)] = issues
        with open(rep, "w") as f:
            json.dump(allrep, f, indent=1, ensure_ascii=False)
    fig.savefig(stem + ".pdf", bbox_inches="tight", pad_inches=0.02)
    fig.savefig(stem + ".png", dpi=300, bbox_inches="tight", pad_inches=0.02)
    plt.close(fig)


# element symbols by Z (index = Z) for short nuclide labels such as "$^{66}$Fe"
ELEMENTS = ("n H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr "
            "Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba La Ce Pr Nd Pm Sm Eu Gd Tb Dy Ho Er Tm Yb Lu "
            "Hf Ta W Re Os Ir Pt Au Hg Tl Pb Bi Po At Rn Fr Ra Ac Th Pa U Np Pu Am Cm Bk Cf Es Fm Md No Lr Rf Db Sg "
            "Bh Hs Mt Ds Rg Cn Nh Fl Mc Lv Ts Og").split()

# filter names in the code -> symbols used in the paper
FILTER_SYMBOL = {"Roes": "R^{\\rm OES}", "Abar": "\\bar A", "G": "G_{\\rm OES}", "C": "C", "K": "K",
                 "CD": "C_\\Delta", "D3": "\\Delta^{(3)}", "R": "R"}


def nuclide_label(Z, N, filt=None, axis=None):
    """'$^{66}$Fe $\\bar A_n$' -- mass number, element, optional filter symbol with n/p subscript."""
    s = f"$^{{{int(Z) + int(N)}}}${ELEMENTS[int(Z)]}"
    if filt:
        sym = FILTER_SYMBOL.get(filt, filt)
        if axis:
            if "_{" in sym:                       # G_{\rm OES} -> G_{{\rm OES},p}
                head, tail = sym.split("_{", 1)
                sym = head + "_{" + tail[:-1].replace("\\rm OES", "{\\rm OES}") + "," + axis + "}"
            elif "_\\" in sym:                   # C_\Delta -> C_{\Delta,p}
                head, tail = sym.split("_", 1)
                sym = head + "_{" + tail + "," + axis + "}"
            else:
                sym = sym + "_" + axis
        s += f" ${sym}$"
    return s


def place_labels(ax, items, fontsize=6.2, radii=(4, 8, 13, 19, 27), color="0.15", dist_weight=0.15):
    """Collision-aware labelling of chosen points.

    items: list of (x, y, text) in data coordinates.  Every label gets candidate
    positions on rings of radius `radii` (points) in 8 directions.  A candidate costs
      10 per data marker and 0.3 per data-line pixel under the text box,
      1000 if the box leaves the axes, 500 if it hits the legend or another text,
      dist_weight * radius (prefer labels close to their point).
    For up to ~2e5 combinations the joint optimum (including label-label overlaps,
    500 each) is found by exhaustive search; otherwise labels are placed greedily.
    A thin leader line is drawn when the label sits more than 5 pt away.
    Call after tight_layout (costs are measured in display pixels)."""
    import itertools as _it
    from .layoutcheck import _data_marks, _inside
    import matplotlib.text as mtext
    fig = ax.figure
    fig.canvas.draw()
    r = fig.canvas.get_renderer()
    Pm, Sm = _data_marks(ax, r)
    # thin reference lines (magic numbers, zero lines, grids): crossing them costs a little
    ref = []
    for ln in ax.get_lines():
        xy = ln.get_xydata()
        if xy is None or len(xy) < 2:
            continue
        d = ln.get_transform().transform(np.asarray(xy, float))
        for a, b in zip(d[:-1], d[1:]):
            if np.all(np.isfinite(a)) and np.all(np.isfinite(b)):
                n = max(2, min(600, int(np.hypot(*(b - a)))))
                ref.append(a + (b - a) * np.linspace(0, 1, n)[:, None])
    Rm = np.vstack(ref) if ref else np.zeros((0, 2))
    axbb = ax.get_window_extent(r)
    taken = []
    lg = ax.get_legend()
    if lg is not None:
        taken.append(lg.get_window_extent(r))
    for t in ax.texts:
        taken.append(mtext.Text.get_window_extent(t, r))
    dirs = ((1, 0, "left", "center"), (-1, 0, "right", "center"), (0, 1, "center", "bottom"),
            (0, -1, "center", "top"), (0.75, 0.75, "left", "bottom"), (0.75, -0.75, "left", "top"),
            (-0.75, 0.75, "right", "bottom"), (-0.75, -0.75, "right", "top"))
    cands = []
    for x, y, text in items:
        cl = []
        for rad in radii:
            for dx, dy, ha, va in dirs:
                ann = ax.annotate(text, (x, y), xytext=(dx * rad, dy * rad), textcoords="offset points",
                                  ha=ha, va=va, fontsize=fontsize, color=color, multialignment="center")
                ann.update_positions(r)                  # offsets are resolved only at draw time
                bb = mtext.Text.get_window_extent(ann, r)
                ann.remove()
                cost = (10.0 * _inside(bb, Pm, 0.0) + 0.3 * _inside(bb, Sm, 0.0) + 0.08 * _inside(bb, Rm, 0.0)
                        + dist_weight * rad)
                if bb.x0 < axbb.x0 + 1 or bb.x1 > axbb.x1 - 1 or bb.y0 < axbb.y0 + 1 or bb.y1 > axbb.y1 - 1:
                    cost += 1000.0
                cost += 500.0 * sum(bb.overlaps(tb) for tb in taken)
                cl.append((cost, dx * rad, dy * rad, ha, va, rad, bb))
        cl.sort(key=lambda c: c[0])
        cands.append(cl[:24])                              # keep the 24 cheapest per label
    n = len(cands)
    total = 1
    for cl in cands:
        total *= len(cl)
    if total <= 2e5:
        best, best_c = None, None
        for combo in _it.product(*[range(len(cl)) for cl in cands]):
            c = sum(cands[i][k][0] for i, k in enumerate(combo))
            if best_c is not None and c >= best_c:
                continue
            for i, j in _it.combinations(range(n), 2):
                if cands[i][combo[i]][6].overlaps(cands[j][combo[j]][6]):
                    c += 500.0
            if best_c is None or c < best_c:
                best, best_c = combo, c
        choice = [cands[i][k] for i, k in enumerate(best)]
    else:                                                   # greedy fallback
        choice, boxes = [], []
        for cl in cands:
            pick = min(cl, key=lambda c: c[0] + 500.0 * sum(c[6].overlaps(b) for b in boxes))
            choice.append(pick); boxes.append(pick[6])
    out = []
    for (x, y, text), (cost, ox, oy, ha, va, rad, bb) in zip(items, choice):
        ap = dict(arrowstyle="-", lw=0.45, color="0.3", shrinkA=0.5, shrinkB=2.0) if rad > 3 else None
        ann = ax.annotate(text, (x, y), xytext=(ox, oy), textcoords="offset points", ha=ha, va=va,
                          fontsize=fontsize, color=color, arrowprops=ap, multialignment="center")
        out.append((ann, cost))
    return out
