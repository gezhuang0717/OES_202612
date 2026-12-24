#!/bin/sh
# Redo the whole revision. Needs Python 3 with numpy, pandas, scipy, matplotlib, fonttools, poppler and TeX Live (REVTeX 4.2, xeCJK).
# "run all.sh" draws everything; "run all.sh tex" rebuilds only the manuscripts.
# Each language is built twice: OES_EN.tex with 1093.2 +- 4.1 (main) and OES_EN_parentheses.tex with 1093.2(41).
cd "$(dirname "$0")" && set -e
[ "$1" = tex ] || { python3 "1 statistics.py"; python3 "2 plot 3D examples.py"; python3 "3 plot figures 6 8 and S15.py"; python3 "7 plot published cases.py"; python3 "16 plot chart of nuclides.py"; python3 "17 plot reading guide.py"; sh "9 draw other main figures.sh"; }
python3 "4 build manuscript.py"; python3 "make Chinese font subset.py"
for v in "" _parentheses; do
(cd ../manuscript/EN; for i in 1 2 3; do pdflatex -interaction=nonstopmode OES_EN$v.tex >/dev/null 2>&1 || true; done)
(cd ../manuscript/ZH; for i in 1 2 3; do xelatex -interaction=nonstopmode OES_ZH$v.tex >/dev/null 2>&1 || true; done)
for L in EN ZH; do echo $L$v; grep -E "^!|Overfull|undefined|LaTeX Warning|Missing char|Output written" ../manuscript/$L/OES_$L$v.log | sort | uniq -c; done
done
python3 "5 check numbers.py"; python3 "12 independent check.py" | tail -1; [ "$1" = tex ] || python3 "15 check error bars.py" | tail -1; python3 "13 check tables and captions.py" | tail -2; [ "$1" = tex ] || python3 "10 build book.py"; python3 "18 mark changes since arXiv version.py"; python3 "18 mark changes since arXiv version.py" december; python3 "14 write READMEs.py"; python3 "8 atlas file list and ZIPs.py"
