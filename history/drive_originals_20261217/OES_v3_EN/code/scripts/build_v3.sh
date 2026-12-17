#!/bin/bash
# build_v3.sh LANG [VERSION] -- build the paper in one language and one version, in PDF, TeX, DOCX, HTML and Markdown.
#   LANG    en | zh                 (zh: xelatex with ctex / xeCJK; same content, only the language differs)
#   VERSION aps  (default) journal version, REVTeX 4.2 for Physical Review C -> paper_v3/<LANG>/ and deliver_v3/<LANG>/paper/
#           long extended version (article class), the body of the private report -> paper_v3/<LANG>_long/
# Numbers (numbers*.tex), tables, figures and the reference list are generated; nothing is typed by hand here.
set -e
L=${1:-en}; V=${2:-aps}
cd "$(dirname "$0")/.."
ROOT=$(pwd)
if [ "$V" = aps ]; then D=paper_v3/$L; NAME=oes_paper_v3_$L; OUT=deliver_v3/$L/paper
else D=paper_v3/${L}_long; NAME=oes_paper_v3_${L}_long; OUT=""; fi
FIG=figures_v3; [ "$L" = zh ] && FIG=figures_v3_zh
python3 -I scripts/assemble_v3.py --version $V --lang $L --out $D/$NAME.tex
python3 -I scripts/make_bib.py --tex $D/$NAME.tex --out $D/bib_items.tex
mkdir -p $D/tables $D/figures $D/build/figures
cp paper_v3/numbers.tex paper_v3/numbers_v3.tex $D/
cp paper_v3/tables_$L/*.tex $D/tables/
cp $FIG/*.pdf $FIG/*.png $D/figures/
cd $D
ENG=-pdf; [ "$L" = zh ] && ENG=-xelatex
latexmk $ENG -interaction=nonstopmode -halt-on-error $NAME.tex > build_latex.log 2>&1 || { grep -n "^!" -A4 $NAME.log | head -30; exit 1; }
echo "$L/$V: pages $(pdfinfo $NAME.pdf | awk '/Pages/{print $2}')  undefined: $(grep -c 'undefined' $NAME.log)  overfull: $(grep -c 'Overfull' $NAME.log)"
cp $NAME.pdf build/
cp figures/*.png figures/*.pdf build/figures/
# flatten \input (paper -> tables, bibliography) so the shipped .tex and the converters see one source
python3 -I - "$NAME" <<'PY'
import re, sys
n = sys.argv[1]
src = open(n + ".tex", encoding="utf-8").read()
for _ in range(3):
    src = re.sub(r"\\input\{([^}]+)\}", lambda m: open(m.group(1) if m.group(1).endswith(".tex") else m.group(1) + ".tex", encoding="utf-8").read(), src)
# a clean source for submission: number macros replaced by their values, comment lines removed
vals = {}
for fn in ("numbers.tex", "numbers_v3.tex"):
    for m in re.finditer(r"\\newcommand\{\\(\w+)\}\{(.*)\}\s*$", open(fn, encoding="utf-8").read(), re.M):
        vals[m.group(1)] = m.group(2)
src = re.sub(r"\\input\{numbers(_v3)?\.tex\}\n", "", src)
for _ in range(2):
    src = re.sub(r"\\newcommand\{\\(\w+)\}\{(.*)\}\n", lambda m: "" if m.group(1) in vals else m.group(0), src)
src = re.sub(r"\\([A-Za-z]+)(?![A-Za-z])", lambda m: vals[m.group(1)] if m.group(1) in vals else m.group(0), src)
src = "\n".join(l for l in src.split("\n") if not l.lstrip().startswith("%"))
src = re.sub(r"\n{3,}", "\n\n", src)
open("build/" + n + ".tex", "w", encoding="utf-8").write(src)
PY
python3 -I "$ROOT/scripts/tex_for_pandoc.py" "$NAME" "$L"
cd build
export LC_ALL=C.UTF-8 LANG=C.UTF-8
COMMON=(--from=latex --resource-path=.:figures --default-image-extension=png --number-sections)
TITLE="Separating shell curvature from odd–even staggering with orthogonal mass filters"
[ "$L" = zh ] && TITLE="用正交质量滤波器分离壳曲率与奇偶交错"
pandoc ${NAME}_docx.tex "${COMMON[@]}" -o $NAME.docx
cp "$ROOT/paper_v3/src/paper_$L.css" paper.css
pandoc ${NAME}_pandoc.tex "${COMMON[@]}" --mathml --standalone --embed-resources --css paper.css --metadata title="$TITLE" -o $NAME.html
pandoc ${NAME}_pandoc.tex "${COMMON[@]}" -t markdown --standalone --extract-media=. -o $NAME.md
if [ -n "$OUT" ]; then
  OUT="$ROOT/$OUT"; rm -rf "$OUT"; mkdir -p "$OUT/figures"
  cp $NAME.pdf $NAME.tex $NAME.docx $NAME.html $NAME.md "$OUT/"
  cp figures/*.png figures/*.pdf "$OUT/figures/"
  echo "delivered $L/$V -> $OUT"
fi
