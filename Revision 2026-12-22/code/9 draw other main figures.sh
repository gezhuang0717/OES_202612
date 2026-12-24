#!/bin/sh
# Draw Figs. 1-5, 7, 9-11, 13 and S16 in the common style (restyle.py), in English and Chinese.
# Use:  sh "9 draw other main figures.sh"            needs Noto Sans CJK for the Chinese figures
# Figures 1, 4, 5, 9, 10, 11 and 13 come from analysis/scripts, with the tables in downloads/research/OES_Analysis.zip.
# Figures 2 and 3: Literature/axes/figures.py.  7: analysis/endpoint.py.  S16: V45/atlas.py.
# Output: ../figures/<name>_EN.pdf and _ZH.pdf, plotted values in ../data for main figures/<name>.csv
set -e
H=$(cd "$(dirname "$0")" && pwd); F="$H/../figures"; D="$H/../data for main figures"; mkdir -p "$D"
ROOT=$(cd "$H/../.." && pwd); W=$(mktemp -d); export MPLBACKEND=Agg FIGURE_DATA="$W/plotted"; mkdir -p "$FIGURE_DATA"
cd "$W"; unzip -q "$ROOT/downloads/research/OES_Analysis.zip"; unzip -qo "$ROOT/downloads/research/OES_Models.zip"
# everything runs on copies in a temporary folder, so nothing in the repository is overwritten
mkdir -p LD2026; cp -r "$ROOT/UQ" UQ; cp -r "$ROOT/LD2026/input" LD2026/input; cp -r "$ROOT/Literature" Literature; cp -r "$ROOT/V45" V45
cp "$ROOT/analysis/endpoint.py" analysis/; cp "$ROOT"/analysis/scripts/*.py analysis/scripts/
mkdir -p analysis/data/ame2026 analysis/EN/figures analysis/ZH/figures; cp LD2026/input/mass_1.mas26 analysis/data/ame2026/; cp LD2026/input/mass_1.mas26 analysis/data/
[ -f analysis/data/filters_long.csv ] || cp analysis/results/ame2026/filters_long.csv analysis/data/
mkdir -p Literature/evidence; R=results/ame2026
run(){ echo "== $1"; shift; python3 "$H/restyle.py" "$@" >"$W/log" 2>&1 || { echo FAILED; tail -4 "$W/log"; exit 1; }; }
for L in en zh; do
U=$(echo $L | tr a-z A-Z); O="$W/out$U"; mkdir -p "$O"
cd "$W/analysis"
run "Fig. 1 $U" scripts/make_figures.py --results $R --lang $L --out "$O" --only fig1
run "Figs. 4, 13 $U" scripts/make_figures_v6.py --results $R --lang $L --out "$O" --only figC_chains,figI --screen results/compare_2020_2026/screen.csv
run "Figs. 5, 9, 10 $U" "$W/Literature/plots/redraw.py" --results $R --lang $L --out "$O"
run "Fig. 11 $U" scripts/make_figures_v7.py --results $R --lang $L --out "$O"
cd "$W/Literature/axes"; run "Figs. 2, 3 $U" figures.py $L; cp $U/figB_comparison.pdf $U/fig2_maps_neutron.pdf "$O"/
done
cd "$W/analysis"; run "Fig. 7" endpoint.py
cd "$W/V45"; run "Fig. S16" atlas.py
for U in EN ZH; do
cp "$W/analysis/$U/figures/endpoint.pdf" "$W/V45/$U/figures/LD_cov.pdf" "$W/out$U"/
for n in fig1_kernels figB_comparison fig2_maps_neutron figC_chains figC_models endpoint figF6_pn figG6_odd_proton figJ7_recent figI6_screen LD_cov; do cp "$W/out$U/$n.pdf" "$F/${n}_$U.pdf"; done
done
rm -f "$FIGURE_DATA/figD6_closures.csv" "$FIGURE_DATA/figE6_parity.csv"     # older versions: script 3 draws Figs. 6 and 8 and writes their data
cp "$FIGURE_DATA"/*.csv "$D"/
echo "main figures written"
