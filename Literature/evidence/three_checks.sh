#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
echo '1. Text, references, equations and table contents'
python audit.py
echo '2. Captions, graphics and cross-format coverage'
python evidence/rounds.py
python evidence/verify_map.py
echo '3. Source and PDF citation sequence, page order, package equality'
python evidence/check_order.py
