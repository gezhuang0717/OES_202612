#!/bin/bash
# build_all_v3.sh LANG -- after the analysis (run_all_v3.sh) and the figures (render_all_v3.sh): macros, tables,
# journal and extended versions of the paper, fact-check report and private report, in one language.
set -e
L=${1:-en}
cd "$(dirname "$0")/.."
python3 -I scripts/make_v3_macros.py --out paper_v3/numbers_v3.tex --json results_ame2026/v3_facts.json | tail -1
python3 -I scripts/make_tables.py --results results_ame2026 --out paper_v3/tables_$L --lang $L > /dev/null 2>&1 || true
python3 -I scripts/make_tables_v3.py --facts results_ame2026/v3_facts.json --out paper_v3/tables_$L --lang $L | tail -1
bash scripts/build_v3.sh $L aps  2>&1 | grep -E "^$L/|delivered|Error|^!"
bash scripts/build_v3.sh $L long 2>&1 | grep -E "^$L/|Error|^!"
bash scripts/build_reports_v3.sh $L 2>&1 | grep -E "missing glyphs|Error|^!"
bash scripts/build_private_v3.sh $L 2>&1 | grep -E "undefined|built|Error|^!"
