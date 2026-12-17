#!/usr/bin/env python3
r"""tex_for_pandoc.py NAME LANG -- run in a LaTeX build folder after compilation.

Reads build/NAME.tex (the flattened source) and NAME.aux and writes build/NAME_pandoc.tex (for HTML and Markdown)
and build/NAME_docx.tex (for Word), in which \ref, \eqref, \cite and the figure and table numbers are resolved from
the .aux file, so the converted documents carry the same numbering as the PDF.  REVTeX constructs (affiliation,
acknowledgments, figure*, table*) are mapped to their article-class equivalents, which pandoc understands.
"""
import re, sys
n, L = sys.argv[1], sys.argv[2]
W = {"en": ("Figure", "Table", "References", "Acknowledgments"), "zh": ("图", "表", "参考文献", "致谢")}[L]
aux = open(n + ".aux", encoding="utf-8").read()
lab = {m.group(1): m.group(2) for m in re.finditer(r"\\newlabel\{([^}]+)\}\{\{([^}]*)\}", aux)}
src = open("build/" + n + ".tex", encoding="utf-8").read()
# ---- REVTeX -> article
src = re.sub(r"\\documentclass\[[^\]]*\]\{revtex4-2\}", r"\\documentclass{article}", src)
aff = re.findall(r"\\affiliation\{((?:[^{}]|\{[^{}]*\})*)\}", src)
src = re.sub(r"\\affiliation\{((?:[^{}]|\{[^{}]*\})*)\}\n?", "", src)
if aff:
    src = re.sub(r"\\author\{([^}]*)\}", lambda m: "\\author{" + m.group(1) + ", " + "; ".join(aff) + "}", src, count=1)
src = src.replace("\\begin{acknowledgments}", "\\section*{%s}" % W[3]).replace("\\end{acknowledgments}", "")
src = re.sub(r"\\(begin|end)\{(figure|table)\*\}", r"\\\1{\2}", src)
src = re.sub(r"\\begin\{(figure|table)\}\[[^\]]*\]", r"\\begin{\1}", src)
# ---- numbering resolved from the .aux file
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
src = re.sub(r"\\begin\{thebibliography\}\{[^}]*\}", "\\\\section*{%s}\n\\\\begin{enumerate}" % W[2], src).replace("\\end{thebibliography}", "\\end{enumerate}")
src = re.sub(r"\\bibitem\{[^}]+\}", r"\\item", src).replace("\\tableofcontents", "")
src = re.sub(r"\\label\{(eq:[^}]+)\}", lambda m: "\\tag{" + lab.get(m.group(1), "?") + "}", src).replace("\\nonumber", "")
# ---- macros and constructs pandoc does not know
src = src.replace("$^{\\#}$", "#")
src = re.sub(r"\{\\rm ([^{}]*)\}", r"\\mathrm{\1}", src)
src = src.replace("\\maketitle", "\\maketitle\n")
open("build/" + n + "_pandoc.tex", "w", encoding="utf-8").write(src)
open("build/" + n + "_docx.tex", "w", encoding="utf-8").write(re.sub(r"\\tag\{([^}]+)\}", r"\\qquad\\qquad(\1)", src))
print("tex_for_pandoc:", n, "refs", len(lab), "bib", len(num))
