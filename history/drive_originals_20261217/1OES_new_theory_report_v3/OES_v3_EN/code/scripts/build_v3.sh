#!/bin/bash
# build_v3.sh LANG  -- build the v3 paper in one language (en or zh) in all five formats.
#   en: pdflatex;  zh: xelatex (ctexart).  Output: paper_v3/<LANG>/build/ and deliver_v3/<LANG>/paper/
# Numbers, tables and figures are copied from the generated files; nothing is typed by hand here.
set -e
L=${1:-en}
cd "$(dirname "$0")/.."
ROOT=$(pwd)
D=paper_v3/$L; NAME=oes_paper_v3_$L
FIG=figures_v3; [ "$L" = zh ] && FIG=figures_v3_zh
[ "$L" = en ] && python3 -I scripts/assemble_v3.py --root . --out $D/$NAME.tex
mkdir -p $D/tables $D/figures $D/build/figures
cp paper_v3/numbers.tex paper_v3/numbers_v3.tex $D/
cp paper_v3/tables_$L/*.tex $D/tables/
cp $FIG/*.pdf $FIG/*.png $D/figures/
cd $D
ENG=-pdf; [ "$L" = zh ] && ENG=-xelatex
latexmk $ENG -interaction=nonstopmode -halt-on-error $NAME.tex > build_latex.log 2>&1 || { grep -n "^!" -A4 build_latex.log | head -30; exit 1; }
grep -c "Overfull" build_latex.log | xargs echo "overfull boxes:"
grep -q "undefined" build_latex.log && grep "undefined" build_latex.log | sort -u | head -5
cp $NAME.pdf build/
cp figures/*.png figures/*.pdf build/figures/
# flatten \input so the shipped .tex and the converters see one source
python3 -I - "$NAME" <<'EOF'
import re, sys
n = sys.argv[1]
src = open(n + ".tex").read()
flat = re.sub(r"\\input\{([^}]+)\}", lambda m: open(m.group(1) if m.group(1).endswith(".tex") else m.group(1) + ".tex").read(), src)
open("build/" + n + ".tex", "w").write(flat)
EOF
# resolve \ref, \eqref, \cite and caption numbers from LaTeX's .aux for pandoc
python3 -I - "$NAME" "$L" <<'EOF2'
import re, sys
n, L = sys.argv[1], sys.argv[2]
W = {"en": ("Figure", "Table", "References"), "zh": ("图", "表", "参考文献")}[L]
aux = open(n + ".aux").read()
lab = {m.group(1): m.group(2) for m in re.finditer(r"\\newlabel\{([^}]+)\}\{\{([^}]*)\}", aux)}
src = open("build/" + n + ".tex").read()
num = {k: i + 1 for i, k in enumerate(re.findall(r"\\bibitem\{([^}]+)\}", src))}
src = re.sub(r"\\eqref\{([^}]+)\}", lambda m: "(" + lab.get(m.group(1), "?") + ")", src)
src = re.sub(r"\\ref\{([^}]+)\}", lambda m: lab.get(m.group(1), "?"), src)
src = re.sub(r"\\cite\{([^}]+)\}", lambda m: "[" + ", ".join(str(num[k.strip()]) for k in m.group(1).split(",")) + "]", src)
def cap(word):
    def f(m):
        body = m.group(0); l = re.search(r"\\label\{([^}]+)\}", body)
        return body.replace("\\caption{", "\\caption{\\textbf{%s %s.} " % (word, lab.get(l.group(1), "?") if l else "?"), 1)
    return f
src = re.sub(r"\\begin\{figure\}.*?\\end\{figure\}", cap(W[0]), src, flags=re.S)
src = re.sub(r"\\begin\{table\}.*?\\end\{table\}", cap(W[1]), src, flags=re.S)
src = src.replace("\\begin{thebibliography}{99}", "\\section*{%s}\n\\begin{enumerate}" % W[2]).replace("\\end{thebibliography}", "\\end{enumerate}")
src = re.sub(r"\\bibitem\{[^}]+\}", r"\\item", src).replace("\\tableofcontents", "")
src = re.sub(r"\\label\{(eq:[^}]+)\}", lambda m: "\\tag{" + lab.get(m.group(1), "?") + "}", src).replace("\\nonumber", "")
# pandoc does not know these macros/packages: expand the few that matter
src = src.replace("$^{\\#}$", "#")
src = re.sub(r"\{\\rm ([^{}]*)\}", r"\\mathrm{\1}", src)
open("build/" + n + "_pandoc.tex", "w").write(src)
open("build/" + n + "_docx.tex", "w").write(re.sub(r"\\tag\{([^}]+)\}", r"\\qquad\\qquad(\1)", src))
EOF2
cd build
export LC_ALL=C.UTF-8 LANG=C.UTF-8
COMMON=(--from=latex --resource-path=.:figures --default-image-extension=png --number-sections --toc)
TITLE="Same-parity curvature filters (v3)"; [ "$L" = zh ] && TITLE="同宇称曲率滤波器（第三版）"
pandoc ${NAME}_docx.tex "${COMMON[@]}" -o $NAME.docx
cp "$ROOT/paper_v3/src/paper_$L.css" paper.css
pandoc ${NAME}_pandoc.tex "${COMMON[@]}" --mathml --standalone --embed-resources --css paper.css --metadata title="$TITLE" -o $NAME.html
pandoc ${NAME}_pandoc.tex "${COMMON[@]}" -t markdown --standalone --extract-media=. -o $NAME.md
OUT="$ROOT/deliver_v3/$L/paper"; mkdir -p "$OUT/figures"
cp $NAME.pdf $NAME.tex $NAME.docx $NAME.html $NAME.md "$OUT/"
cp figures/*.png figures/*.pdf "$OUT/figures/"
echo "built $L -> $OUT"; ls -la "$OUT" | grep -v figures
