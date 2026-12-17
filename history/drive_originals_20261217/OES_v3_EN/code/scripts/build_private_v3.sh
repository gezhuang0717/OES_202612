#!/bin/bash
# build_private_v3.sh LANG -- private technical report (complete paper + all supporting material) in
# PDF (xelatex), TeX, DOCX, HTML and MD.  Output: deliver_v3/<LANG>/private_report/
set -e
L=${1:-en}
cd "$(dirname "$0")/.."
ROOT=$(pwd); D=paper_v3/private_$L; NAME=private_report_v3_$L
FIG=figures_v3; F20=figures_v3_ame2020; [ "$L" = zh ] && FIG=figures_v3_zh && F20=figures_v3_ame2020_zh
python3 -I scripts/make_private_report.py --root . --lang $L --out $D
mkdir -p $D/tables $D/figures $D/figures2020 $D/build/figures $D/build/figures2020
cp paper_v3/numbers.tex paper_v3/numbers_v3.tex $D/
cp paper_v3/tables_$L/*.tex $D/tables/
cp $FIG/*.pdf $FIG/*.png $D/figures/; cp $F20/*.pdf $F20/*.png $D/figures2020/
python3 -I scripts/make_bib.py --tex $D/$NAME.tex --out $D/bib_items.tex
cd $D
latexmk -xelatex -interaction=nonstopmode -halt-on-error $NAME.tex > build_latex.log 2>&1 || { grep -n "^!" -A4 $NAME.log | head -30; exit 1; }
echo "undefined: $(grep -c 'undefined' $NAME.log)  overfull: $(grep -c 'Overfull' $NAME.log)  missing glyphs: $(grep -c 'Missing character' $NAME.log)"
cp $NAME.pdf build/; cp figures/* build/figures/; cp figures2020/* build/figures2020/
python3 -I - "$NAME" <<'PY'
import re, sys
n = sys.argv[1]
src = open(n + ".tex").read()
for _ in range(3):   # nested \input (supplement -> nothing; tables)
    src = re.sub(r"\\input\{([^}]+)\}", lambda m: open(m.group(1) if m.group(1).endswith(".tex") else m.group(1) + ".tex").read(), src)
open("build/" + n + ".tex", "w").write(src)
PY
python3 -I "$ROOT/scripts/tex_for_pandoc.py" "$NAME" "$L"
cd build
export LC_ALL=C.UTF-8 LANG=C.UTF-8
COMMON=(--from=latex --resource-path=.:figures:figures2020 --default-image-extension=png --number-sections --toc)
TITLE="Private technical report (v3)"; [ "$L" = zh ] && TITLE="内部技术报告（第三版）"
pandoc ${NAME}_docx.tex "${COMMON[@]}" -o $NAME.docx
cp "$ROOT/paper_v3/src/paper_$L.css" paper.css
pandoc ${NAME}_pandoc.tex "${COMMON[@]}" --mathml --standalone --embed-resources --css paper.css --metadata title="$TITLE" -o $NAME.html
pandoc ${NAME}_pandoc.tex "${COMMON[@]}" -t markdown --standalone --extract-media=. -o $NAME.md
OUT="$ROOT/deliver_v3/$L/private_report"; mkdir -p "$OUT/figures" "$OUT/figures2020"
cp $NAME.pdf $NAME.tex $NAME.docx $NAME.html $NAME.md "$OUT/"
cp figures/* "$OUT/figures/"; cp figures2020/* "$OUT/figures2020/"
echo "built private report $L -> $OUT"; ls -la "$OUT" | grep -v "^d\|total"
