#!/bin/bash
set -eu
cd "$(dirname "$0")"
python write.py
for lang in EN ZH; do
 (cd "$lang"
 for name in OES_V44 LD_guide; do
  tectonic --keep-intermediates --keep-logs "${name}_${lang}.tex"
 done)
done
python companions.py
