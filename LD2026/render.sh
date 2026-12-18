set -eu
for f in LD_report Manual; do
  pandoc "$f.md" -s -o "$f.tex" -V geometry:margin=22mm -V fontsize=11pt -V mainfont="DejaVu Serif" -V monofont="DejaVu Sans Mono" -V colorlinks=true -V urlcolor=teal -H style.tex
  xelatex -interaction=nonstopmode -halt-on-error "$f.tex" > /tmp/ld-"$f".log
  xelatex -interaction=nonstopmode -halt-on-error "$f.tex" > /tmp/ld-"$f".log
  pandoc "$f.md" -o "$f.docx"
  pandoc "$f.md" -s --embed-resources --mathml -c style.css -o "$f.html"
  rm -f "$f.aux" "$f.log" "$f.out"
done
