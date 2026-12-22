#!/bin/sh
# Redo the whole revision. Needs Python 3 with numpy, pandas, scipy, matplotlib, fonttools and TeX Live (REVTeX 4.2, xeCJK).
cd "$(dirname "$0")" && set -e
[ "$1" = tex ] || { python3 "1 statistics.py"; python3 "2 plot 3D examples.py"; python3 "3 plot figures 6 8 and S15.py"; python3 "7 plot published cases.py"; }
python3 "4 build manuscript.py"; python3 "make Chinese font subset.py"
(cd ../manuscript/EN; for i in 1 2 3; do pdflatex -interaction=nonstopmode OES_EN.tex >/dev/null || true; done)
(cd ../manuscript/ZH; for i in 1 2 3; do xelatex -interaction=nonstopmode OES_ZH.tex >/dev/null || true; done)
for L in EN ZH; do echo $L; grep -E "^!|Overfull|undefined|LaTeX Warning|Missing char|Output written" ../manuscript/$L/OES_$L.log | sort | uniq -c; done
python3 "5 check numbers.py"; python3 "8 atlas file list and ZIPs.py"
