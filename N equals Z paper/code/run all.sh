#!/bin/sh
# Everything in one go, about 3 minutes. Needs Python 3 (numpy, pandas, scipy, matplotlib, fonttools) and TeX Live (REVTeX 4.2, xeCJK) and pandoc.
cd "$(dirname "$0")" && set -e
python3 "1 analysis.py" > /dev/null; python3 "1b beta decay.py" > /dev/null; python3 "1c decay data in AME2026.py" > /dev/null; python3 "2 draw figures.py"; python3 "../shell model/code/3 analyze and draw.py" > /dev/null; python3 "3 build manuscript.py"; python3 "4 check numbers.py"; python3 "5 first look at further ideas.py" > /dev/null; python3 "6 atlas file list and ZIPs.py"
