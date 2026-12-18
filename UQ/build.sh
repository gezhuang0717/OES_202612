set -eu
python edit.py
for lang in EN ZH; do
 (cd "$lang"; for f in *.tex; do tectonic --keep-intermediates --keep-logs "$f" > "$f.outlog" 2>&1; done)&
done
wait
python companions.py
