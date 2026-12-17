#!/usr/bin/env bash
# build_paper.sh -- rebuild results, figures, tables and the paper in every format.
#
# USAGE (from the toolkit root):
#   bash scripts/build_paper.sh [MASS_FILE] [EDITION_LABEL]
#   defaults: data/raw/2020_nubase_4.mas20.txt  AME2020
#   AME2026:  bash scripts/build_paper.sh data/raw/nubase_1.mas26 AME2026
#
# OUTPUT: paper/build/oes_paper.{pdf,docx,html,md,tex}
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
MASS="${1:-$ROOT/data/raw/2020_nubase_4.mas20.txt}"
ED="${2:-AME2020}"
cd "$ROOT"
echo "[1/5] tests";        python3 -I tests/test_identities.py > results/test_log.txt
echo "[2/5] analysis";     python3 -I scripts/run_analysis.py --mass "$MASS" --theory-dir data/raw --out results --edition "$ED" > results/run_log.txt
echo "[3/5] figures";      python3 -I scripts/make_figures.py --results results --out figures > /dev/null
echo "[4/5] tables";       python3 -I scripts/make_tables.py --results results --out paper/tables > /dev/null
cp results/numbers.tex paper/numbers.tex
echo "[5/5] paper";        cd paper
latexmk -pdf -interaction=nonstopmode -halt-on-error oes_paper.tex > build_latex.log 2>&1 || { tail -40 build_latex.log; exit 1; }
mkdir -p build
cp oes_paper.pdf build/oes_paper.pdf
# Flatten \input files so every converter sees one source; this flat file is also the shipped .tex.
python3 -I - <<'EOF'
import re
src = open("oes_paper.tex").read()
def inline(m):
    return open(m.group(1) if m.group(1).endswith(".tex") else m.group(1) + ".tex").read()
flat = re.sub(r"\\input\{([^}]+)\}", inline, src)
flat = flat.replace("\\graphicspath{{../figures/}}", "\\graphicspath{{figures/}}")
open("build/oes_paper.tex", "w").write(flat)
EOF
mkdir -p build/figures && cp ../figures/*.png ../figures/*.pdf build/figures/
# For pandoc: resolve \ref/\eqref/\cite and number captions using LaTeX's own .aux, so every format
# shows exactly the numbering of the PDF.
python3 -I - <<'EOF2'
import re
aux = open("oes_paper.aux").read()
lab = {m.group(1): m.group(2) for m in re.finditer(r"\\newlabel\{([^}]+)\}\{\{([^}]*)\}", aux)}
src = open("build/oes_paper.tex").read()
bib = re.findall(r"\\bibitem\{([^}]+)\}", src)
num = {k: i + 1 for i, k in enumerate(bib)}
src = re.sub(r"\\eqref\{([^}]+)\}", lambda m: "(" + lab.get(m.group(1), "?") + ")", src)
src = re.sub(r"\\ref\{([^}]+)\}", lambda m: lab.get(m.group(1), "?"), src)
src = re.sub(r"\\cite\{([^}]+)\}", lambda m: "[" + ", ".join(str(num[k.strip()]) for k in m.group(1).split(",")) + "]", src)
def cap(env, word):
    def f(m):
        body = m.group(0)
        l = re.search(r"\\label\{([^}]+)\}", body)
        n = lab.get(l.group(1), "?") if l else "?"
        return body.replace("\\caption{", "\\caption{\\textbf{%s %s.} " % (word, n), 1)
    return f
src = re.sub(r"\\begin\{figure\}.*?\\end\{figure\}", cap("figure", "Figure"), src, flags=re.S)
src = re.sub(r"\\begin\{table\}.*?\\end\{table\}", cap("table", "Table"), src, flags=re.S)
src = src.replace("\\begin{thebibliography}{99}", "\\section*{References}\n\\begin{enumerate}")
src = src.replace("\\end{thebibliography}", "\\end{enumerate}")
src = re.sub(r"\\bibitem\{[^}]+\}", r"\\item", src)
src = src.replace("\\tableofcontents", "")
src = re.sub(r"\\label\{(eq:[^}]+)\}", lambda m: "\\tag{" + lab.get(m.group(1), "?") + "}", src)
src = src.replace("\\nonumber", "")
open("build/oes_paper_pandoc.tex", "w").write(src)
# Word ignores \tag: write the number as visible text at the end of the equation line instead.
open("build/oes_paper_docx.tex", "w").write(re.sub(r"\\tag\{([^}]+)\}", r"\\qquad\\qquad(\1)", src))
EOF2
cd build
COMMON=(--from=latex --resource-path=.:figures --default-image-extension=png --number-sections --toc)
pandoc oes_paper_docx.tex "${COMMON[@]}" -o oes_paper.docx
# HTML: MathML (rendered natively by current browsers, no network needed) and embedded figures/CSS.
cat > paper.css <<'CSS'
body{max-width:52em;margin:2em auto;padding:0 1.2em;font-family:Georgia,'Times New Roman',serif;line-height:1.5;color:#222}
img{max-width:100%;height:auto} figure{margin:1.5em 0} figcaption{font-size:.9em;color:#444}
table{border-collapse:collapse;font-size:.85em;margin:1em auto} th,td{padding:.25em .5em;border-bottom:1px solid #ccc}
h1,h2,h3{font-family:Helvetica,Arial,sans-serif;color:#123} math{font-size:1.05em}
CSS
pandoc oes_paper_pandoc.tex "${COMMON[@]}" --standalone --mathml --embed-resources --css paper.css \
       --metadata title="Same-parity curvature filters of two-nucleon separation energies" -o oes_paper.html
pandoc oes_paper_pandoc.tex --from=latex --to=markdown-raw_html-native_divs-fenced_divs-bracketed_spans-link_attributes --standalone --wrap=none \
       --default-image-extension=png -o oes_paper.md
rm -f oes_paper_pandoc.tex oes_paper_docx.tex
ls -la
