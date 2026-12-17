"""
oes.layoutcheck -- automatic layout audit for a finished matplotlib figure.

Why: a figure can look fine at screen size and still have a label sitting on a tick
label, a legend covering error bars, or 5-pt text that disappears in print.  This
module measures every visible text box and every data mark in display (pixel)
coordinates after the figure is drawn and reports four kinds of problem:

  text_text     two text boxes intersect (titles, axis labels, tick labels,
                annotations, legend entries, colour-bar labels, secondary axes)
  text_data     a text box (annotation, in-axes note) covers data markers or
                crosses a data line / error bar of the same axes
  legend_data   a legend box covers data markers, data lines or error bars
  text_outside_box  text whose centre lies in a drawn box (flow charts, panels) but which crosses its border
  legend_partly_outside  an axes legend that straddles the axes frame
  text_crosses_axes  an annotation in data/axes coordinates that straddles the axes frame
  small_font    any visible text smaller than MIN_PT points at the saved size

Usage (oes.plotstyle.save calls this automatically):
    from oes.layoutcheck import audit
    issues = audit(fig)            # list of dicts, empty when the layout is clean

How to read/modify:
  * MIN_PT       -- smallest font size accepted (journal minimum is about 6 pt)
  * PAD_PX       -- boxes are shrunk by this many pixels before testing, so boxes
                    that only touch are not reported
  * DATA_LW_MIN  -- lines thinner than this (reference/grid lines) are not "data"
  * an artist can be exempted by setting artist.set_gid("layout-ok")
"""
import itertools
import numpy as np
import matplotlib.text as mtext
from matplotlib.collections import PathCollection, LineCollection
from matplotlib.lines import Line2D

MIN_PT = 6.0
PAD_PX = 0.6
DATA_LW_MIN = 0.75


def _poly(t, bb):
    """Corners of the text's true (possibly rotated) rectangle in display pixels.
    The axis-aligned box of rotated text is much larger than the text itself, so
    rotated labels are tested as rotated rectangles."""
    ang = float(t.get_rotation()) % 180.0
    if min(ang, 180 - ang) < 1e-3 or abs(ang - 90) < 1e-3:
        return np.array([[bb.x0, bb.y0], [bb.x1, bb.y0], [bb.x1, bb.y1], [bb.x0, bb.y1]])
    th = np.deg2rad(ang if ang <= 90 else ang - 90)
    c, s_ = np.cos(th), np.sin(th)
    W, H = bb.width, bb.height
    # solve W = w c + h s, H = w s + h c for the unrotated w, h
    det = c * c - s_ * s_
    if abs(det) < 1e-6:            # 45 degrees: use the text's font height for h
        h = t.get_fontsize() * t.figure.dpi / 72.0 * 1.2
        w = (W - h * s_) / c
    else:
        w = (W * c - H * s_) / det; h = (H * c - W * s_) / det
    x0, y0, x1, y1 = bb.x0, bb.y0, bb.x1, bb.y1
    return np.array([[x0 + h * s_, y0], [x1, y0 + w * s_], [x1 - h * s_, y1], [x0, y0 + h * c]])


def _clip_area(P, Q):
    """Area of the intersection of two convex polygons (Sutherland-Hodgman)."""
    def area(poly):
        if len(poly) < 3:
            return 0.0
        x, y = poly[:, 0], poly[:, 1]
        return 0.5 * abs(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1)))
    def ccw(poly):
        x, y = poly[:, 0], poly[:, 1]
        return poly if (np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1))) > 0 else poly[::-1]
    out = ccw(P).tolist(); Q = ccw(Q)
    for i in range(len(Q)):
        a, b = Q[i], Q[(i + 1) % len(Q)]
        inp, out = out, []
        if not inp:
            break
        def side(p):
            return (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])
        for j in range(len(inp)):
            p, q = np.array(inp[j]), np.array(inp[(j + 1) % len(inp)])
            sp, sq = side(p), side(q)
            if sp >= 0:
                out.append(p.tolist())
            if (sp >= 0) != (sq >= 0):
                tpar = sp / (sp - sq)
                out.append((p + tpar * (q - p)).tolist())
    return area(np.array(out)) if len(out) >= 3 else 0.0


def _visible_text(t):
    return (t is not None and t.get_visible() and t.get_text().strip() != ""
            and t.get_gid() != "layout-ok")


def _all_axes(fig):
    out = []
    for ax in fig.axes:
        out.append(ax)
        out.extend(getattr(ax, "child_axes", []))
    return out


def _texts(fig, renderer):
    """(name, kind, axes, Text, bbox) for every visible text in the figure."""
    items = []

    def add(t, kind, ax, name=None):
        if not _visible_text(t):
            return
        if isinstance(t, mtext.Annotation):
            bb = mtext.Text.get_window_extent(t, renderer)      # text only, not the arrow
        else:
            bb = t.get_window_extent(renderer)
        if bb.width <= 0 or bb.height <= 0:
            return
        items.append((name or t.get_text()[:40], kind, ax, t, bb))

    for t in fig.texts:
        add(t, "figtext", None)
    for lg in fig.legends:
        for t in lg.get_texts():
            add(t, "legend", None)
        add(lg.get_title(), "legend", None)
    for ax in _all_axes(fig):
        if not ax.get_visible():
            continue
        for t in (ax.title, getattr(ax, "_left_title", None), getattr(ax, "_right_title", None)):
            add(t, "title", ax)
        for axis, lims in ((ax.xaxis, ax.get_xlim()), (ax.yaxis, ax.get_ylim())):
            add(axis.label, "axlabel", ax)
            add(axis.offsetText, "offset", ax)
            lo, hi = min(lims), max(lims)
            for tk in axis.get_major_ticks():
                loc = tk.get_loc()
                if loc is None or loc < lo - 1e-9 * (hi - lo) or loc > hi + 1e-9 * (hi - lo):
                    continue
                for lab in (tk.label1, tk.label2):
                    if lab.get_visible():
                        add(lab, "tick", ax)
        for t in ax.texts:
            add(t, "text", ax)
        lg = ax.get_legend()
        if lg is not None and lg.get_visible():
            for t in lg.get_texts():
                add(t, "legend", ax)
            add(lg.get_title(), "legend", ax)
    return items


def _data_marks(ax, renderer):
    """Display coordinates of data markers, and sampled points along data lines/error bars."""
    pts, segs = [], []
    for ln in ax.get_lines():
        if not ln.get_visible() or ln.get_gid() == "layout-ok":
            continue
        xy = ln.get_xydata()
        if xy is None or len(xy) == 0:
            continue
        disp = ln.get_transform().transform(np.asarray(xy, float))
        disp = disp[np.all(np.isfinite(disp), axis=1)]
        mk = ln.get_marker()
        if mk not in (None, "None", "", " ") and len(disp):
            pts.append(disp)
        if ln.get_linestyle() not in ("None", "", " ") and ln.get_linewidth() >= DATA_LW_MIN and len(disp) > 1:
            segs.append(disp)
    for c in ax.collections:
        if not c.get_visible() or c.get_gid() == "layout-ok":
            continue
        if isinstance(c, PathCollection):
            off = c.get_offsets()
            if len(off):
                disp = c.get_offset_transform().transform(np.asarray(off, float))
                pts.append(disp[np.all(np.isfinite(disp), axis=1)])
        elif isinstance(c, LineCollection):
            lw = np.atleast_1d(c.get_linewidths())
            if lw.size and float(np.max(lw)) < DATA_LW_MIN * 0.99:
                continue
            tr = c.get_transform()
            for s in c.get_segments():
                if len(s) > 1:
                    segs.append(tr.transform(np.asarray(s, float)))
    P = np.vstack(pts) if pts else np.zeros((0, 2))
    S = []
    for s in segs:                       # sample every segment at ~1 px spacing
        for a, b in zip(s[:-1], s[1:]):
            L = float(np.hypot(*(b - a)))
            n = max(2, min(400, int(L)))
            S.append(a + (b - a) * np.linspace(0, 1, n)[:, None])
    S = np.vstack(S) if S else np.zeros((0, 2))
    return P, S


def _inside(bb, xy, pad):
    if len(xy) == 0:
        return 0
    x0, y0, x1, y1 = bb.x0 + pad, bb.y0 + pad, bb.x1 - pad, bb.y1 - pad
    m = (xy[:, 0] > x0) & (xy[:, 0] < x1) & (xy[:, 1] > y0) & (xy[:, 1] < y1)
    return int(m.sum())


def audit(fig):
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    dpi = fig.dpi
    issues = []
    items = _texts(fig, renderer)

    # 1. text-text intersections
    polys = {id(t): _poly(t, bb) for _, _, _, t, bb in items}
    for (n1, k1, a1, t1, b1), (n2, k2, a2, t2, b2) in itertools.combinations(items, 2):
        if t1 is t2:
            continue
        w = min(b1.x1, b2.x1) - max(b1.x0, b2.x0) - 2 * PAD_PX
        h = min(b1.y1, b2.y1) - max(b1.y0, b2.y0) - 2 * PAD_PX
        if w > 0 and h > 0:
            P1, P2 = polys[id(t1)], polys[id(t2)]
            a = _clip_area(P1, P2)
            a1_ = _clip_area(P1, P1); a2_ = _clip_area(P2, P2)
            frac = a / max(1e-9, min(a1_, a2_))
            if a > (2 * PAD_PX) ** 2 and frac > 0.01:
                issues.append({"type": "text_text", "a": f"{k1}:{n1}", "b": f"{k2}:{n2}",
                               "overlap_frac": round(frac, 3)})

    # 2./3. text or legend over data of the same axes
    cache = {}
    for ax in _all_axes(fig):
        if ax.get_visible():
            cache[id(ax)] = _data_marks(ax, renderer)
    for name, kind, ax, t, bb in items:
        if kind != "text" or ax is None or id(ax) not in cache:
            continue
        P, S = cache[id(ax)]
        npnt, nseg = _inside(bb, P, PAD_PX), _inside(bb, S, PAD_PX)
        if npnt or nseg:
            issues.append({"type": "text_data", "a": f"text:{name}", "markers": npnt, "line_px": nseg})
    for ax in _all_axes(fig):
        lg = ax.get_legend()
        if lg is None or not lg.get_visible() or id(ax) not in cache:
            continue
        bb = lg.get_window_extent(renderer)
        P, S = cache[id(ax)]
        npnt, nseg = _inside(bb, P, 1.0), _inside(bb, S, 1.0)
        if npnt or nseg:
            issues.append({"type": "legend_data", "a": f"legend in '{ax.get_title()[:30]}'",
                           "markers": npnt, "line_px": nseg})

    # 4. text that starts inside a drawn box (FancyBboxPatch / filled Rectangle) must stay inside it
    from matplotlib.patches import FancyBboxPatch, Rectangle
    for name, kind, ax, t, bb in items:
        if kind != "text" or ax is None:
            continue
        cx, cy = (bb.x0 + bb.x1) / 2, (bb.y0 + bb.y1) / 2
        boxes = []
        for p_ in ax.patches:
            if isinstance(p_, (FancyBboxPatch, Rectangle)) and p_.get_visible() and p_.get_gid() != "layout-ok":
                pb = p_.get_window_extent(renderer)
                if pb.x0 < cx < pb.x1 and pb.y0 < cy < pb.y1 and pb.width < 0.95 * ax.bbox.width:
                    boxes.append(pb)
        if boxes:
            pb = min(boxes, key=lambda b_: b_.width * b_.height)     # the innermost box
            if bb.x0 < pb.x0 - 0.5 or bb.x1 > pb.x1 + 0.5 or bb.y0 < pb.y0 - 0.5 or bb.y1 > pb.y1 + 0.5:
                issues.append({"type": "text_outside_box", "a": f"text:{name}"})

    # 4b. an axes legend that is partly outside its axes (fully outside = deliberate placement, allowed)
    for ax in fig.axes:
        lg = ax.get_legend()
        if lg is None or not lg.get_visible() or lg.get_gid() == "layout-ok":
            continue
        lb, ab = lg.get_window_extent(renderer), ax.bbox
        inter = (min(lb.x1, ab.x1) - max(lb.x0, ab.x0)) > 0 and (min(lb.y1, ab.y1) - max(lb.y0, ab.y0)) > 0
        inside = lb.x0 >= ab.x0 - 0.5 and lb.x1 <= ab.x1 + 0.5 and lb.y0 >= ab.y0 - 0.5 and lb.y1 <= ab.y1 + 0.5
        if inter and not inside:
            issues.append({"type": "legend_partly_outside", "a": f"legend in '{ax.get_title()[:30]}'"})

    # 4c. text placed in data or axes coordinates that straddles the axes frame (fully outside = deliberate, allowed)
    for ax in fig.axes:
        for t_ in ax.texts:
            if not t_.get_visible() or t_.get_gid() == "layout-ok" or not t_.get_text().strip():
                continue
            if t_.get_transform() not in (ax.transData, ax.transAxes) and not t_.get_transform().contains_branch(ax.transData) \
                    and not t_.get_transform().contains_branch(ax.transAxes):
                continue
            tb, ab = t_.get_window_extent(renderer), ax.bbox
            inter = (min(tb.x1, ab.x1) - max(tb.x0, ab.x0)) > 0 and (min(tb.y1, ab.y1) - max(tb.y0, ab.y0)) > 0
            inside = tb.x0 >= ab.x0 - 0.5 and tb.x1 <= ab.x1 + 0.5 and tb.y0 >= ab.y0 - 0.5 and tb.y1 <= ab.y1 + 0.5
            if inter and not inside:
                issues.append({"type": "text_crosses_axes", "a": f"text:{t_.get_text()[:30]}"})

    # 5. fonts too small for print
    seen = set()
    for name, kind, ax, t, bb in items:
        sz = t.get_fontsize()
        if sz < MIN_PT - 1e-6 and (kind, round(sz, 2)) not in seen:
            seen.add((kind, round(sz, 2)))
            issues.append({"type": "small_font", "a": f"{kind}:{name}", "pt": round(float(sz), 2)})
    return issues
