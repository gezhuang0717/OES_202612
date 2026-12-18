#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python verify.py restored
cd restored
bash rebuild.sh
