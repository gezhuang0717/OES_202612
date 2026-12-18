set -eu
cd "$(dirname "$0")"
python gather.py
cd Literature
mkdir -p ZH/source_pdf
rm -f ZH/source_pdf/*.pdf
python outline.py
python claims.py
for l in EN ZH; do
 (cd "$l" && tectonic ${TECTONIC_OPTIONS:-} --keep-intermediates --keep-logs OES_$l.tex >../../logs/$l.tex.log 2>&1)
 rm -f ../downloads/OES_bib_$l.zip
 zip -q -r ../downloads/OES_bib_$l.zip "$l/OES_$l.tex" "$l/OES_$l.pdf" "$l/figures" -i '*.tex' '*.pdf'
 if [ "$l" = ZH ]; then zip -qr ../downloads/OES_bib_ZH.zip ZH/fonts ZH/build_mac.command ZH/MAC.md; fi
done
python companions.py >../logs/companions.log 2>&1
bash evidence/three_checks.sh > evidence/audit.log
