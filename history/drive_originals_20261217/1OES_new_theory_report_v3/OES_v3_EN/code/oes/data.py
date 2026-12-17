"""
oes.data -- readers for experimental and theoretical mass tables.

read_nubase(path)  -> MassTable of ground states from a NUBASE2020-format file
read_theory(path)  -> MassTable of a model (lines "Z N ME[MeV]", '#' comments)

A MassTable is a dict {(Z, N): Entry}.  Entry = (me_keV, sigma_keV, extrapolated_bool).
For theory tables sigma = 0 and extrapolated = False.

Why NUBASE2020: its ground-state mass excesses are the AME2020 values
(Kondev et al., Chin. Phys. C 45, 030001 (2021)), and it flags systematics-based
('#') values, which we must exclude from "measured-only" filters.
"""
from collections import namedtuple

Entry = namedtuple("Entry", "me sigma extrapolated")

ME_NEUTRON = 8071.3181      # keV, AME2020
ME_HYDROGEN = 7288.971064   # keV, AME2020 (1H atom)
MAGIC = (2, 8, 20, 28, 50, 82, 126)


def read_nubase(path):
    """Parse NUBASE2020 fixed-width format; keep ground states (isomer flag i = 0).

    Columns (1-based, from the file header): 1-3 A, 5-8 ZZZi, 19-31 mass excess (keV,
    '#' = systematics), 32-42 uncertainty.  Returns {(Z, N): Entry}.
    """
    table = {}
    with open(path, encoding="latin-1") as fh:
        for line in fh:
            if line.startswith("#") or len(line) < 42:
                continue
            zi = line[4:8]
            if zi[3] != "0":                    # isomers / levels / IAS skipped
                continue
            A, Z = int(line[0:3]), int(zi[0:3])
            # Token-based: the first two tokens after the nuclide name (cols 12-18) are the mass
            # excess and its uncertainty.  Works for NUBASE2016 (cols 19-29/30-38) and NUBASE2020
            # (cols 19-31/32-42) alike; verified against the fixed-column parse in tests.
            tok = line[18:].split()
            if len(tok) < 2:
                continue
            ms, ds = tok[0], tok[1]
            if not ms:
                continue
            try:
                me = float(ms.replace("#", ""))
                sg = float(ds.replace("#", "")) if ds else float("nan")
            except ValueError:
                continue
            table[(Z, A - Z)] = Entry(me, sg, "#" in ms or "#" in ds)
    return table


def read_theory(path):
    """Parse a model mass table; returns {(Z, N): Entry(mass excess keV, 0, False)}.

    Three layouts are recognised from the header:
      * RIPL-4 (mass-*.dat):  fixed columns 'Z A s fl Mexp Err Mth ...', Mth (MeV) in columns 34-43;
      * nucleardatapy BSkG4:  'Z N Mexp[MeV] Mth[MeV] Err[MeV] ...' (Mexp = 99.9 when unmeasured);
      * plain 'Z N M' tables (M = model mass excess in MeV), e.g. the older nucleardatapy files.
    The model value (never the experimental column) is returned.  Handles CR or LF line ends."""
    raw = open(path, "rb").read().decode("latin-1").replace("\r", "\n").split("\n")
    head = " ".join(l for l in raw[:12] if l.lstrip().startswith("#"))
    ripl = " s fl " in head and "Mth" in head
    mth_col = 3 if "Mth[MeV]" in head else 2
    table = {}
    for line in raw:
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        try:
            if ripl:
                Z, A, mth = int(line[0:4]), int(line[4:8]), line[33:43].strip()
                if not mth:
                    continue
                table[(Z, A - Z)] = Entry(float(mth) * 1000.0, 0.0, False)
            else:
                p = s.split()
                if len(p) <= mth_col:
                    continue
                table[(int(p[0]), int(p[1]))] = Entry(float(p[mth_col]) * 1000.0, 0.0, False)
        except ValueError:
            continue
    return table


def read_ame_mass1(path):
    """Parse an AME 'mass_1.masNN' file (AME2020 / AME2026 fixed-width format).

    Format (AME2020 header, a1,i3,i5,i5,i5,1x,a3,a4,1x,f14.6,f12.6,...):
      cols 2-4 N-Z, 5-9 N, 10-14 Z, 15-19 A, 21-23 El, 24-27 origin,
      29-42 mass excess (keV, '#' = non-experimental), 43-54 uncertainty.
    Data start after the line beginning with '0' that precedes the table; we simply
    try to parse every line and keep those whose fields convert.
    Returns {(Z, N): Entry}.  Use this for AME2026 by passing mass_1.mas26.
    """
    table = {}
    with open(path, encoding="latin-1") as fh:
        for line in fh:
            if len(line) < 54:
                continue
            try:
                N = int(line[4:9]); Z = int(line[9:14]); A = int(line[14:19])
            except ValueError:
                continue
            if N + Z != A:
                continue
            ms, ds = line[28:42].strip(), line[42:54].strip()
            try:
                me = float(ms.replace("#", "")); sg = float(ds.replace("#", ""))
            except ValueError:
                continue
            table[(Z, N)] = Entry(me, sg, "#" in ms or "#" in ds)
    return table


def read_any(path):
    """Dispatch on file name: 'nubase' -> read_nubase, 'mass_1'/'mass.' -> read_ame_mass1."""
    name = path.lower()
    if "nubase" in name:
        return read_nubase(path)
    return read_ame_mass1(path)


THEORY_FILES = {          # newest table of each model family available offline (see data/README.md)
    "WS4": "2014-WS4-RIPL4.dat",          # Wang, Liu, Wu, Meng, PLB 734, 215 (2014); RIPL-4 file
    "HFB-27": "2013-HFB27-RIPL4.dat",     # Goriely, Chamel, Pearson, PRC 88, 061302(R) (2013); RIPL-4 file
    "FRDM-2012": "2012-FRDM-RIPL4.dat",   # Moller, Sierk, Ichikawa, Sagawa, ADNDT 109-110, 1 (2016); RIPL-4 file
    "BSkG4": "2025-BSkG4.txt",            # Grams et al., EPJA 61, 35 (2025); nucleardatapy 1.0.2
}
