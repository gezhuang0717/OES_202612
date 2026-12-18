set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg PYTHONDONTWRITEBYTECODE=1
mkdir -p logs
for d in analysis/{EN,ZH}/figures Literature/axes/{EN,ZH}; do mkdir -p "$d"; rm -f "$d"/*.pdf "$d"/*.png; done
rm -f OES3D/N90/K90_*.{png,pdf}
bash analysis/run.sh > logs/core 2>&1 & a=$!
(python Literature/axes/figures.py en && python Literature/axes/figures.py zh) > logs/axes 2>&1 & b=$!
python OES3D/N90/plate.py >logs/plate 2>&1
wait "$a"; wait "$b"
