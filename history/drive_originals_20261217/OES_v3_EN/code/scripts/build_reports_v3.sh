#!/bin/bash
# build_reports_v3.sh LANG -- fact-check report of v3 in Markdown, HTML, DOCX, LaTeX and PDF (xelatex).
# The Markdown is generated from the result files by make_factcheck_report.py; nothing is typed by hand here.
set -e
L=${1:-en}
cd "$(dirname "$0")/.."
ROOT=$(pwd); OUT=deliver_v3/$L/factcheck; N=factcheck_report_v3_$L
mkdir -p $OUT
python3 -I scripts/make_factcheck_report.py --root . --lang $L --aux paper_v3/${L}_long/oes_paper_v3_${L}_long.aux --out $OUT/$N.md
cd $OUT
export LC_ALL=C.UTF-8 LANG=C.UTF-8
cp "$ROOT/paper_v3/src/paper_$L.css" report.css
pandoc $N.md --standalone --embed-resources --css report.css --toc -o $N.html
pandoc $N.md --columns=40 --toc -o $N.docx
VARS=(-V geometry:margin=1.6cm -V fontsize=9pt -V mainfont="DejaVu Serif" -V sansfont="DejaVu Sans" -V monofont="DejaVu Sans Mono"
      -V CJKmainfont="Noto Serif CJK SC" -V CJKsansfont="Noto Sans CJK SC" -V colorlinks=true -V linkcolor=blue --toc)
pandoc $N.md --columns=40 --standalone "${VARS[@]}" --pdf-engine=xelatex -o $N.tex
latexmk -xelatex -interaction=nonstopmode -halt-on-error $N.tex > build.log 2>&1 || { grep -n "^!" -A3 build.log | head; exit 1; }
grep -c "Missing character" $N.log | xargs echo "missing glyphs:"
latexmk -c $N.tex > /dev/null 2>&1; rm -f build.log report.css $N.log
ls -la
