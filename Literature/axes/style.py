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
        ax.pcolormesh(np.arange(nmin, nmax + 1) - 0.5 + off, np.arange(zmin, zmax + 1) - 0.5 + offz, bg,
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
            ax.axvline(m, color="0.35", lw=0.35, ls=(0, (2, 2)), zorder=3)
            ax.axhline(m, color="0.35", lw=0.35, ls=(0, (2, 2)), zorder=3)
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



def save(fig,stem):
    fig.savefig(stem+'.pdf',bbox_inches='tight',pad_inches=(.02 if str(stem).endswith("figE6_parity") and "EN" in str(stem) else .05))
    fig.savefig(stem+'.png',dpi=300,bbox_inches='tight',pad_inches=(.02 if str(stem).endswith("figE6_parity") and "EN" in str(stem) else .05))
    plt.close(fig)
