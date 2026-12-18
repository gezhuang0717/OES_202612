set -eu
python revise.py
for lang in EN ZH; do
 (cd "$lang"; tectonic --keep-intermediates --keep-logs OES_$lang.tex > typeset.txt 2>&1)&
done
wait
python companions.py
