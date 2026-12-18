#!/bin/bash
set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
python fit.py
python profile_fit.py
python validate.py > results/validation.txt
cat results/validation.txt
bash render.sh
