#!/bin/bash
# run_all_v3.sh -- rebuild every result of v3 with the current model set (oes.data.THEORY_FILES).
# AME2026 (mass_1.mas26) is the primary edition; AME2020 and AME2016 are used for comparisons.
# Two independent chains run in parallel (2 cores).  Logs: results*/run_log.txt etc.
set -e
cd "$(dirname "$0")/.."
python3 -I tests/test_identities.py > results_ame2026/test_log.txt
(
  python3 -I scripts/run_analysis.py --mass data/ame2026/mass_1.mas26 --theory-dir data/raw --out results_ame2026 --edition AME2026 > results_ame2026/run_log.txt
  python3 -I scripts/diag_KA.py --results results_ame2026 --raw data/raw --mass data/ame2026/mass_1.mas26 > results_ame2026/diag_log.txt
  python3 -I scripts/compare_filters.py --mass data/ame2026/mass_1.mas26 --raw data/raw --out results_ame2026 > results_ame2026/compare_filters_log.txt
  python3 -I scripts/factcheck.py --results results_ame2026 --raw data/raw --mass data/ame2026/mass_1.mas26 > results_ame2026/factcheck_log.txt
  python3 -I scripts/compare_editions.py --old data/raw/2020_nubase_4.mas20.txt --old-label AME2020 --new data/ame2026/mass_1.mas26 \
      --new-label AME2026 --theory-dir data/raw --out results/compare_2020_2026 > results/compare_2020_2026.log
) &
(
  python3 -I scripts/run_analysis.py --mass data/raw/2020_nubase_4.mas20.txt --theory-dir data/raw --out results --edition AME2020 > results/run_log.txt
  python3 -I scripts/diag_KA.py --results results --raw data/raw --mass data/raw/2020_nubase_4.mas20.txt > results/diag_log.txt
  python3 -I scripts/compare_filters.py --mass data/raw/2020_nubase_4.mas20.txt --raw data/raw --out results > results/compare_filters_log.txt
  python3 -I scripts/factcheck.py --results results --raw data/raw > results/factcheck_log.txt
  python3 -I scripts/compare_editions.py --old data/raw/2016_nubase2016.txt --old-label AME2016 --new data/raw/2020_nubase_4.mas20.txt \
      --new-label AME2020 --theory-dir data/raw --out results/compare_2016_2020 > results/compare_2016_2020.log
) &
wait
echo "analysis done"
