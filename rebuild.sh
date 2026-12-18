#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
if [ ! -f analysis/results/ame2026/filters_long.csv ]; then
  exec bash downloads/research/reproduce.sh
fi
mkdir -p logs downloads
export MPLBACKEND=Agg OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
python check_zr.py >logs/Zr80.txt
python Literature/axes/audit_coordinates.py >logs/coordinates.txt
bash figures.sh
bash paper.sh
python embedded.py >logs/embedded.txt
bash three_passes.sh
(cd OES3D/N90 && python paired.py && python Cov/propagate.py && python Cov/check.py && python Cov/plot.py) >logs/covariance.txt
python Audit/verify.py Audit/mass.mas26 OES3D/N90/Cov/covariance.zip >logs/independent.txt
echo 'Both papers rebuilt. See Literature/evidence/audit.log and logs/.'
