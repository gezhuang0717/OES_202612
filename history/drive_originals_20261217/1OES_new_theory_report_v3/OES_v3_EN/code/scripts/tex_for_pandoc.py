#!/usr/bin/env python3
"""tex_for_pandoc.py NAME LANG -- run in a LaTeX build folder after compilation: writes build/NAME_pandoc.tex and
build/NAME_docx.tex with \\ref, \\eqref, \\cite and caption numbers resolved from NAME.aux (same numbering as the PDF)."""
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
