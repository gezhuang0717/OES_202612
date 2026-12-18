#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PATH="/Library/TeX/texbin:/opt/homebrew/bin:/usr/local/bin:$PATH"
for f in fonts/MassPaperSC-{Regular,Bold}.otf figures/K90.pdf OES_ZH.tex;do
  test -s "$f" || { echo "Missing $f. Extract the complete ZIP first. 请完整解压。";exit 1; }
done
mkdir -p build
if command -v xelatex >/dev/null;then
 for run in 1 2 3;do
  xelatex -interaction=nonstopmode -halt-on-error -file-line-error -output-directory=build OES_ZH.tex > "build/pass-$run.txt" || { tail -35 "build/pass-$run.txt";exit 1; }
 done
elif command -v tectonic >/dev/null;then
 tectonic --keep-logs --outdir build OES_ZH.tex
else
 echo 'Install full MacTeX or Tectonic. 请安装完整 MacTeX 或 Tectonic。'
 exit 1
fi
if grep -E 'Missing character|undefined references|multiply defined|Overfull|Citation .* undefined' build/OES_ZH.log;then
 echo "Inspect build/OES_ZH.log. 请检查排版日志。"
 exit 1
fi
test -s build/OES_ZH.pdf
echo "Built successfully / 编译成功  $PWD/build/OES_ZH.pdf"
