#!/usr/bin/env python3
r"""
assemble_v3.py -- build one LaTeX source of the paper from its parts, in either version and either language.

  --version aps   journal version (REVTeX 4.2, Physical Review C, two-column): lean, publication material only
  --version long  extended version (article class): everything, including the workflow, highlights, supplementary
                  maps and tables, and the validation and code appendices; it is the body of the private report
  --lang en|zh    the sources paper_v3/src/<lang>_*.tex; both languages have the same files and the same markers,
                  so the two editions differ only in language

Sources (paper_v3/src/<lang>_...):
  front_long.tex / aps_front.tex   preamble, title, author                       (one per version)
  abstract.tex                     abstract                                      (both)
  long_extras.tex                  keywords, highlights, contents               (long only)
  intro.tex                        introduction                                 (both)
  theory.tex                       exact kernels, identities, uncertainties     (both)
  body.tex                         data and methods, results, editions, discussion, conclusions (both, marked)
  compare.tex                      comparison with established filters, inserted before "Results"  (both)
  ack.tex                          acknowledgements                             (both, marked)
  deriv.tex                        derivations (appendix)                       (both)
  back.tex                         further proofs, validation, code, data statement, bibliography (both, marked)

Blocks between the lines  %<*long>  and  %</long>  are kept only in the extended version, blocks between  %<*aps>
and  %</aps>  only in the journal version.  In the journal version every figure becomes figure* (the figures are
drawn for the full page width) and every table except a few narrow ones becomes table*.

USAGE  python3 -I scripts/assemble_v3.py --version aps  --lang en --out paper_v3/en/oes_paper_v3_en.tex
       python3 -I scripts/assemble_v3.py --version long --lang en --out paper_v3/en_long/oes_paper_v3_en_long.tex
"""
import argparse, os, re

ap = argparse.ArgumentParser()
ap.add_argument("--root", default="."); ap.add_argument("--out", required=True)
ap.add_argument("--version", choices=["aps", "long"], default="aps"); ap.add_argument("--lang", choices=["en", "zh"], default="en")
a = ap.parse_args()
src = lambda n: open(os.path.join(a.root, "paper_v3", "src", f"{a.lang}_{n}.tex"), encoding="utf-8").read()


def select(text, keep):
    """keep the blocks of version `keep`, drop the blocks of the other version, remove the marker lines"""
    out, stack = [], []
    for line in text.splitlines(keepends=True):
        m, n = re.match(r"%<\*(long|aps)>\s*$", line), re.match(r"%</(long|aps)>\s*$", line)
        if m:
            stack.append(m.group(1)); continue
        if n:
            assert stack and stack[-1] == n.group(1), f"unbalanced marker {line!r}"
            stack.pop(); continue
        if all(t == keep for t in stack):
            out.append(line)
    assert not stack, f"unclosed marker {stack}"
    return "".join(out)


body = src("body")
k = body.index("%=============================================================================\n\\section{Results")
body = body[:k] + src("compare") + "\n" + body[k:]
abstract = "\\begin{abstract}\n" + src("abstract") + "\\end{abstract}\n"
if a.version == "long":
    parts = [src("front_long"), abstract, src("long_extras"), src("intro"), src("theory"), body, src("ack"),
             "\n%=============================================================================\n\\appendix\n", src("deriv"), src("back")]
else:
    parts = [src("aps_front"), abstract, "\\maketitle\n", src("intro"), src("theory"), body, src("ack"),
             "\n%=============================================================================\n\\appendix\n", src("deriv"), src("back")]
tex = select("".join(parts), a.version)

NARROW = {"tab:modelrms", "tab:tb162"}          # tables that fit one REVTeX column
if a.version == "aps":
    tex = re.sub(r"\\begin\{figure\}(\[[^\]]*\])?", r"\\begin{figure*}[tb]", tex).replace("\\end{figure}", "\\end{figure*}")

    def tab(m):
        env = m.group(0); lab = re.search(r"\\label\{([^}]+)\}", env)
        if lab and lab.group(1) in NARROW:
            return re.sub(r"^\\begin\{table\}(\[[^\]]*\])?", r"\\begin{table}[tb]", env)
        env = re.sub(r"^\\begin\{table\*?\}(\[[^\]]*\])?", r"\\begin{table*}[tb]", env)
        return re.sub(r"\\end\{table\*?\}$", r"\\end{table*}", env)
    tex = re.sub(r"\\begin\{table\*?\}.*?\\end\{table\*?\}", tab, tex, flags=re.S)
os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
open(a.out, "w", encoding="utf-8").write(tex)
print(f"assembled {a.version}/{a.lang}: {a.out} ({len(tex.splitlines())} lines)")
