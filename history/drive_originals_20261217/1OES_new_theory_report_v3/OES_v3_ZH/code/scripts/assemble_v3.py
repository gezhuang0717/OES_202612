#!/usr/bin/env python3
"""
assemble_v3.py -- build the English v3 LaTeX source from its parts.

  paper_v3/src/en_front.tex       preamble, abstract, introduction           (new in v3)
  paper/oes_paper.tex             Sec. 2 "Theory" and App. A "Derivations"   (reused from v2, one sentence corrected)
  paper_v3/src/en_identities.tex  Sec. 2.x further exact identities           (new in v3, inserted before "Uncertainties")
  paper_v3/src/en_body.tex        data, results, editions, discussion, conclusions (new in v3)
  paper_v3/src/en_back.tex        new proofs, validation, code, references    (new in v3)

USAGE  python3 -I scripts/assemble_v3.py --root . --out paper_v3/en/oes_paper_v3_en.tex
The Chinese edition paper_v3/zh/oes_paper_v3_zh.tex is written separately with the same structure.
"""
import argparse, os

ap = argparse.ArgumentParser(); ap.add_argument("--root", default="."); ap.add_argument("--out", required=True)
a = ap.parse_args()
J = lambda *p: os.path.join(a.root, *p)
v2 = open(J("paper", "oes_paper.tex")).read()
src = lambda n: open(J("paper_v3", "src", n)).read()

i0, i1 = v2.index("\\section{Theory: exact kernels and their meaning}"), v2.index("\\subsection{Uncertainties}")
i2 = v2.index("%=============================================================================\n\\section{Data and methods}")
theory_a, theory_b = v2[i0:i1], v2[i1:i2]
old = ("Uncorrelated mass errors therefore\ninduce no correlation between $K$ and $\\Ab$: any correlation observed between "
       "them is physical.")
assert old in theory_a, "orthogonality sentence not found"
theory_a = theory_a.replace(old, "Uncorrelated mass errors of equal size therefore induce no correlation between $K$ and "
                            "$\\Ab$; for the actual, unequal errors the induced correlation is small but not zero, and it is "
                            "evaluated in Sec.~\\ref{sec:KA}.")
j0, j1 = v2.index("\\section{Derivations}"), v2.index("\\section{Code, reproducibility")
deriv = v2[j0:j1]

tex = (src("en_front.tex") + theory_a + src("en_identities.tex") + theory_b + src("en_body.tex")
       + "\n\\section*{Acknowledgements}\nThe analysis code, figures and the drafts of this text were prepared with the "
         "assistance of an AI model (Claude, Anthropic); every number is produced by the accompanying scripts and was "
         "checked as described in App.~\\ref{app:validation}.\n\n%=============================================================================\n"
         "\\appendix\n" + deriv + src("en_back.tex"))
os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
open(a.out, "w").write(tex)
print(f"assembled {a.out}: {len(tex.splitlines())} lines")
