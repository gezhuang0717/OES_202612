#!/bin/bash
# render_all_v3.sh -- all four figure sets (AME2026 / AME2020, English / Chinese) with the layout audit, in parallel.
cd "$(dirname "$0")/.."
CMP="--compare results/compare_2020_2026,results/compare_2016_2020"
for d in figures_v3 figures_v3_zh figures_v3_ame2020 figures_v3_ame2020_zh; do rm -f $d/layout_report.json; done
python3 -I scripts/make_figures.py --results results_ame2026 --out figures_v3 --lang en $CMP > /tmp/f1.log 2>&1 &
python3 -I scripts/make_figures.py --results results_ame2026 --out figures_v3_zh --lang zh $CMP > /tmp/f2.log 2>&1 &
wait
python3 -I scripts/make_figures.py --results results --out figures_v3_ame2020 --lang en $CMP > /tmp/f3.log 2>&1 &
python3 -I scripts/make_figures.py --results results --out figures_v3_ame2020_zh --lang zh $CMP > /tmp/f4.log 2>&1 &
wait
grep -l Traceback /tmp/f[1-4].log && tail -3 /tmp/f[1-4].log
python3 -c "
import json
for d in ('figures_v3','figures_v3_zh','figures_v3_ame2020','figures_v3_ame2020_zh'):
    R=json.load(open(d+'/layout_report.json')); print(d, len(R), 'figures,', sum(len(v) for v in R.values()), 'issues', [ (k,v) for k,v in R.items() if v][:4])"
