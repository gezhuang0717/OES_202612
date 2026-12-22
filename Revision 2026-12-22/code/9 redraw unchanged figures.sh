#!/bin/sh
# Redraw the figures that did not change since 20 December, from the data archive in this repository.
# Use:  sh "9 redraw unchanged figures.sh" OUTPUT_FOLDER [en|zh]
# Figures 1, 4, 5, 9, 10, 11 and 13 come from analysis/scripts, with the tables in downloads/research/OES_Analysis.zip.
# Figures 2 and 3: Literature/axes/figures.py.  7: analysis/endpoint.py.  12: OES3D/N90/plate.py.  S16: V45/atlas.py.
set -e
[ -n "$1" ] || { echo "give an output folder"; exit 1; }
mkdir -p "$1"; O=$(cd "$1" && pwd); L=${2:-en}
ROOT=$(cd "$(dirname "$0")/../.." && pwd); W=$(mktemp -d); export MPLBACKEND=Agg
cd "$W"; unzip -q "$ROOT/downloads/research/OES_Analysis.zip"; unzip -qo "$ROOT/downloads/research/OES_Models.zip"
# everything runs on copies in a temporary folder, so nothing in the repository is overwritten
mkdir -p LD2026 OES3D; cp -r "$ROOT/UQ" UQ; cp -r "$ROOT/LD2026/input" LD2026/input; cp -r "$ROOT/OES3D/N90" OES3D/N90; cp -r "$ROOT/Literature" Literature; cp -r "$ROOT/V45" V45
cp "$ROOT/analysis/endpoint.py" analysis/; cp "$ROOT"/analysis/scripts/*.py analysis/scripts/
mkdir -p analysis/data/ame2026 analysis/EN/figures analysis/ZH/figures; cp LD2026/input/mass_1.mas26 analysis/data/ame2026/; cp LD2026/input/mass_1.mas26 analysis/data/
[ -f analysis/data/filters_long.csv ] || cp analysis/results/ame2026/filters_long.csv analysis/data/
R=results/ame2026; U=$(echo $L | tr a-z A-Z)
run(){ echo "== $1"; shift; "$@" >"$W/log" 2>&1 || { echo "FAILED"; tail -4 "$W/log"; }; }
cd "$W/analysis"
run "Fig. 1" python3 scripts/make_figures.py --results $R --lang $L --out "$O" --only fig1
run "Figs. 4, 13" python3 scripts/make_figures_v6.py --results $R --lang $L --out "$O" --only figC_chains,figI --screen results/compare_2020_2026/screen.csv
run "Figs. 5, 9, 10" python3 "$W/Literature/plots/redraw.py" --results $R --lang $L --out "$O"
run "Fig. 11" python3 scripts/make_figures_v7.py --results $R --lang $L --out "$O"
run "Fig. 7" python3 endpoint.py; cp $U/figures/endpoint.pdf "$O"/ || true
cd "$W/Literature/axes"; run "Figs. 2, 3" python3 figures.py $L; cp $U/fig*.pdf "$O"/ || true
cd "$W/OES3D/N90"; run "Fig. 12" python3 plate.py; cp K90_$U.pdf "$O"/K90.pdf || true
cd "$W/V45"; run "Fig. S16" python3 atlas.py; cp $U/figures/LD_cov.pdf "$O"/ 2>/dev/null || find . -name "LD_cov*.pdf" -exec cp {} "$O"/ \;
rm -f "$O/figD6_closures.pdf" "$O/figD6_closures.png" "$O/figE6_parity.pdf"   # old Figs. 6 and 8, replaced by script 3
echo "written to $O"
