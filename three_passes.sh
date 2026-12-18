#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p logs
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
for run in 1 2 3; do

 {
  echo "Full audit $run"
  python logic.py
  python contrast_check.py
  python check_scores.py
  python history_check.py
  python link_check.py
  python screen_check.py
  python analysis/edition_check.py
  (cd Literature; bash evidence/three_checks.sh)
  python embedded.py
  (cd analysis; python -I tests/test_identities.py; python -I tests/test_appendix.py)
  python Literature/axes/audit_coordinates.py
  python check_zr.py
  python OES3D/N90/Cov/check.py
  echo PASS
 } >"logs/pass-$run.log"
done
