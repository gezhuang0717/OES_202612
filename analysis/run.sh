set -eu
cd "$(dirname "$0")"
export MPLBACKEND=Agg OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
mkdir -p EN/figures ZH/figures
r=results/ame2026
s=results/compare_2020_2026/screen.csv
python edition_check.py
python -I scripts/v7_recent.py --results "$r"
python -I scripts/factcheck_v7.py --results "$r" --raw data/raw --mass data/ame2026/mass_1.mas26 --nubase data/ame2026/nubase_1.mas26 --screen "$s" --recent data/recent/recent_measurements.csv
python atlas.py
python endpoint.py
for lang in en zh; do
 (
 out=$(echo "$lang"|tr a-z A-Z)/figures
 for id in fig1; do python -I scripts/make_figures.py --results "$r" --lang "$lang" --out "$out" --only "$id";done
 python -I scripts/make_figures_v6.py --results "$r" --lang "$lang" --out "$out" --only figC_chains,figI --screen "$s"
 python -I scripts/redraw.py --results "$r" --lang "$lang" --out "$out"
 python -I scripts/make_figures_v7.py --results "$r" --lang "$lang" --out "$out"
 ) > "$lang.log" 2>&1 &
 if [ "$lang" = en ];then enpid=$!;else zhpid=$!;fi
done
wait "$enpid"
wait "$zhpid"
