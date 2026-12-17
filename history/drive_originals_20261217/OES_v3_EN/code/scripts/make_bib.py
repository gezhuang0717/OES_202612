#!/usr/bin/env python3
r"""
make_bib.py -- verified references -> an APS-style 'thebibliography' block with only the cited keys,
in order of first citation.  One generator for both editions and both versions (APS main, extended),
so every reference list is identical in content and works in REVTeX, the article class and pandoc.

  refs.bib    paper_v3/src/literature.bib (103 entries verified against INSPIRE / publisher / arXiv /
              repository pages; see literature_survey.md) + paper_v3/src/refs_extra.bib (items cited by
              the paper that are not in the survey: website, RIPL-4, BSkG5, statistics references).
  keys        the survey's keys are mapped to the keys already used in the paper (KEYMAP).

USAGE  python3 -I scripts/make_bib.py --tex paper_v3/en/oes_paper_v3_en.tex --out paper_v3/en/bib_items.tex
       (--tex may be given several times; citation order follows the first file, then the next ...)
The tex file must contain the line  \input{bib_items}  where the bibliography goes.
"""
import argparse, re, os, sys

KEYMAP = {"Huang2026a": "AME2026a", "Huang2026b": "AME2026b", "Kondev2026": "NUBASE2026", "Wang2014": "WS4",
          "Goriely2013": "HFB27", "Moller2016": "FRDM2012", "Grams2025": "BSkG4"}


def parse_bib(text):
    """Minimal BibTeX parser: @type{key, field = {value} | "value" | number, ...} with nested braces."""
    out, i = {}, 0
    while True:
        m = re.compile(r"@(\w+)\s*\{\s*([^,\s]+)\s*,").search(text, i)
        if not m:
            return out
        typ, key, j, depth = m.group(1).lower(), m.group(2), m.end(), 1
        k = j
        while depth and k < len(text):
            depth += {"{": 1, "}": -1}.get(text[k], 0); k += 1
        body, fields, p = text[j:k - 1], {}, 0
        while True:
            fm = re.compile(r"\s*(\w+)\s*=\s*").match(body, p)
            if not fm:
                break
            name, q = fm.group(1).lower(), fm.end()
            if body[q] == "{":
                d, r = 1, q + 1
                while d:
                    d += {"{": 1, "}": -1}.get(body[r], 0); r += 1
                val = body[q + 1:r - 1]
            elif body[q] == '"':
                r = body.index('"', q + 1) + 1; val = body[q + 1:r - 1]
            else:
                r = q
                while r < len(body) and body[r] not in ",\n": r += 1
                val = body[q:r].strip()
            fields[name] = " ".join(val.split())
            p = body.find(",", r)
            p = len(body) if p < 0 else p + 1
        out[KEYMAP.get(key, key)] = (typ, fields)
        i = k


def initials(first):
    parts = []
    for w in first.replace("~", " ").split():
        if w.startswith("{") and w.endswith("}") and len(w) > 2 and not w[1] == "\\":
            w = w[1:-1]
        sub = [s for s in w.split("-") if s]
        ini = []
        for s in sub:
            s2 = s.strip("{}")
            if s2.startswith("\\"):                       # accented initial such as {\'A}
                mm = re.match(r"(\\.\{?\w\}?|\\\w+\{?\w\}?)", s2); ini.append((mm.group(1) if mm else s2[:2]) + ".")
            elif s2.endswith(".") and len(s2) <= 3:
                ini.append(s2)
            else:
                ini.append(s2[0] + ".")
        parts.append("-".join(ini))
    return "~".join(parts)


def authors(a):
    names = [n.strip() for n in re.split(r"\s+and\s+", a)]
    etal = names[-1].lower() == "others"
    names = [n for n in names if n.lower() != "others"]
    fmt = []
    for n in names:
        if "," in n:
            last, first = [x.strip() for x in n.split(",", 1)]
        else:
            w = n.split(); last, first = w[-1], " ".join(w[:-1])
        fmt.append((initials(first) + "~" if first else "") + last)
    if etal or len(fmt) > 4:
        return fmt[0] + " \\emph{et al.}"
    return fmt[0] if len(fmt) == 1 else ", ".join(fmt[:-1]) + (", and " if len(fmt) > 2 else " and ") + fmt[-1]


def jfmt(j):
    """journal abbreviation with inter-word (not sentence) spaces, tied to the volume that follows"""
    return re.sub(r"\.\s+", ".\\ ", j.strip()) + "~"


def entry(typ, f):
    au = authors(f.get("author", "")) if f.get("author") else ""
    yr, doi = f.get("year", ""), f.get("doi")
    link = (lambda s: f"\\href{{https://doi.org/{doi}}}{{{s}}}") if doi else (lambda s: s)
    first_page = f.get("pages", "").split("--")[0].split("-")[0]
    if typ == "article":
        s = link(f"{jfmt(f['journal'])}\\textbf{{{f.get('volume', '')}}}, {first_page}") + f" ({yr})"
    elif typ == "inproceedings":
        s = link(f"{jfmt(f.get('booktitle', ''))}\\textbf{{{f.get('volume', '')}}}, {first_page}") + f" ({yr})"
    elif typ in ("phdthesis", "mastersthesis", "thesis"):
        kind = {"phdthesis": "Ph.D.\\ thesis", "mastersthesis": "M.Sc.\\ thesis"}.get(typ, f.get("type", "Thesis"))
        s = f"{kind}, {f.get('school', '')}, {yr}" + (f", \\url{{{f['url']}}}" if f.get("url") else "")
    elif typ == "book":
        s = f"\\emph{{{f['title']}}} ({f.get('publisher', '')}, {yr})"
    else:                                                  # misc: preprint or web resource
        if f.get("eprint"):
            cat = f" [{f['primaryclass']}]" if f.get("primaryclass") else ""
            s = f"\\href{{https://arxiv.org/abs/{f['eprint']}}}{{arXiv:{f['eprint']}}}{cat} ({yr})"
        else:
            s = (f"\\emph{{{f['title']}}}" if f.get("title") else "") + (f", \\url{{{f['url']}}}" if f.get("url") else "") \
                + (f", {f['note']}" if f.get("note") else "") + (f" ({yr})" if yr else "")
    if f.get("addendum"):
        s += "; " + f["addendum"]
    return (au + ", " if au else "") + s + "."


ap = argparse.ArgumentParser()
ap.add_argument("--tex", action="append", required=True); ap.add_argument("--out", required=True)
ap.add_argument("--bib", action="append", default=None)
a = ap.parse_args()
here = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "paper_v3", "src")
bibs = a.bib or [os.path.join(here, "literature.bib"), os.path.join(here, "refs_extra.bib")]
DB = {}
for b in bibs:
    DB.update(parse_bib(open(b, encoding="utf-8").read()))
keys = []
for t in a.tex:
    src = re.sub(r"(?<!\\)%.*", "", open(t, encoding="utf-8").read())
    for m in re.finditer(r"\\cite[pt]?\*?(?:\[[^\]]*\])?\{([^}]+)\}", src):
        for k in m.group(1).split(","):
            k = k.strip()
            if k and k not in keys:
                keys.append(k)
missing = [k for k in keys if k not in DB]
if missing:
    sys.exit(f"make_bib: cited keys not in the verified bibliography: {missing}")
with open(a.out, "w", encoding="utf-8") as fo:
    fo.write("% Auto-generated by scripts/make_bib.py from the verified bibliography -- do not edit by hand.\n")
    fo.write(f"\\begin{{thebibliography}}{{{len(keys)}}}\n")
    for k in keys:
        fo.write(f"\\bibitem{{{k}}} {entry(*DB[k])}\n")
    fo.write("\\end{thebibliography}\n")
print(f"make_bib: {len(keys)} references -> {a.out}")
