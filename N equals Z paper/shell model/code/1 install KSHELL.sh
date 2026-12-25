#!/bin/sh
# Download and compile KSHELL (shell-model code of N. Shimizu et al., GPLv3). About 1 minute.
# Use: sh "1 install KSHELL.sh" [folder, default ~/kshell]
# Needs git, gfortran, make, LAPACK and OpenBLAS. Ubuntu, Debian and Windows with WSL:
#   sudo apt install git gfortran make liblapack-dev libopenblas-dev python3-numpy
# macOS: brew install gcc openblas, then run with
#   LIBS="-L$(brew --prefix openblas)/lib -lopenblas -lm" sh "1 install KSHELL.sh"
set -e
D=${1:-$HOME/kshell}; LIBS=${LIBS:-"-llapack -lblas -lm"}; ARCH=${ARCH:--march=native}
[ -d "$D" ] || git clone https://github.com/GaffaSnobb/kshell "$D"
cd "$D"; git checkout -q 41ea03a 2>/dev/null || echo "note: version 41ea03a (3 October 2025) not found, the newest version is used"
cd src
make FC=gfortran FFLAGS="-O3 $ARCH -fopenmp -fallow-argument-mismatch" LIBS="$LIBS"
cp -f kshell.exe transit.exe count_dim.exe ../bin/ 2>/dev/null || true
ls -l ../bin/*.exe
echo "Done. Now:  export KSHELL_DIR=$D"
