"""Audit the optional S9(e) fix and generate an English/Chinese proof sheet."""
from pathlib import Path
import argparse
import hashlib
import numpy as np
import pymupdf as pdf

ROOT = Path(__file__).resolve().parent
ap = argparse.ArgumentParser(description=__doc__)
ap.add_argument("review", type=Path, help="Directory containing preview and validation")
ap.add_argument("--rebuilt", type=Path, help="Directory containing rebuilt NZ_EN.pdf and NZ_ZH.pdf")
ap.add_argument("--proof", type=Path, help="New proof PDF to create, requires --rebuilt")
args = ap.parse_args()
assert not args.proof or args.rebuilt
before = args.review / "preview/figures/Fig_S9.pdf"
after = ROOT / "figures/Fig_S9.pdf"
for f in [before, after]:
    print(f.name, hashlib.sha256(f.read_bytes()).hexdigest())

def raster(page, dpi):
    pix = page.get_pixmap(dpi=dpi)
    return np.frombuffer(pix.samples, dtype=np.uint8).reshape((pix.height, pix.width, 3))

with pdf.open(before) as a, pdf.open(after) as b:
    old, new = a[0], b[0]
    assert old.rect == new.rect
    assert old.get_drawings() == new.get_drawings()
    assert not old.search_for("lower) in MeV") and new.search_for("lower) in MeV")
    changed = (raster(old, 216) != raster(new, 216)).any(axis=2)
    y, x = np.where(changed)
    assert x.min() / 3 > 345 and y.min() / 3 > 188
    print("S9 page size unchanged, equal vector drawings", len(old.get_drawings()))
    print("Changed pixels at 216 dpi", len(x), "in box (pt)", [round(int(v)/3, 3) for v in [x.min(), y.min(), x.max(), y.max()]])
    margins = [min(pg.rect.x1 - span["bbox"][2] for span in pg.get_texttrace()) for pg in (old, new)]
    assert margins[0] < -9 and margins[1] > 3
    print("Minimum text clearance at right edge, pt", *(round(v, 3) for v in margins))

if args.rebuilt:
    sheet = pdf.open()
    dst = sheet.new_page(width=650, height=478)
    ink = (0.057, 0.145, 0.252)
    green = (0.018, 0.375, 0.32)
    def label(x,y,s,size=11,cn=False,color=ink,bold=False):
        dst.insert_text((x,y),s,fontname="china-s" if cn else ("hebo" if bold else "helv"),fontsize=size,color=color)
    label(26,32,"N = Z    /    Fig. S9(e)    /    Label proof",18,bold=True)
    label(425,32,"横坐标单位对照校样",14,True)
    label(26,56,"Review v1.0",12,bold=True)
    label(124,56,"原评阅稿",11,True)
    label(331,56,"Optional correction",12,color=green,bold=True)
    label(462,56,"可选修正",11,True,color=green)
    for row,(lang,count) in enumerate([("EN",25),("ZH",23)]):
        top=81+row*163
        label(27,top,("English     p. 25" if lang=="EN" else "Chinese     p. 23"),11,bold=True)
        label(153,top,("英文第二十五页" if lang=="EN" else "中文第二十三页"),10,True)
        with pdf.open(args.review/f"validation/NZ_{lang}_preview.pdf") as a, pdf.open(args.rebuilt/f"NZ_{lang}.pdf") as b:
            assert len(a) == len(b) == count
            for doc in (a,b):
                assert not any("??" in page.get_text() for page in doc)
            assert not a[-1].search_for("lower) in MeV") and b[-1].search_for("lower) in MeV")
            y = b[-1].search_for("lower) in MeV")[0].y1
            clip=pdf.Rect(420,y-47,555,y+3)
            for col,doc in enumerate([a,b]):
                box=pdf.Rect(26+col*305,top+9,318+col*305,top+108)
                dst.show_pdf_page(box,doc,count-1,clip=clip)
                dst.draw_rect(box,color=(.79,.83,.86),width=.45)
            print(lang, count, "pages. Verified full unit MeV on the final page. No unresolved ?? tokens.")
    label(26,390,"Only the label moves. The data, error bars and panel dimensions are unchanged.",12,bold=True)
    label(26,413,"仅向左移动横坐标标签。数据、误差棒和各分图的大小均保持不变。",12,True)
    label(26,450,"26 Dec 2026   /   S9(e) v1.0   /   EN + ZH    |    Separate proof for author review",10,color=green)
    if args.proof:
        if args.proof.exists(): raise FileExistsError(args.proof)
        sheet.save(args.proof,garbage=4,deflate=True)
