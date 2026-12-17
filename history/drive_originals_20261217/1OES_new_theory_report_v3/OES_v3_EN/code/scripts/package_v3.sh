#!/bin/bash
# package_v3.sh -- assemble deliver_v3/<lang>/ into OES_v3_EN.zip and OES_v3_ZH.zip (identical content, two languages)
set -e
cd "$(dirname "$0")/.."
for L in en zh; do
  P=deliver_v3/$L; U=$(echo $L | tr a-z A-Z)
  FIG=figures_v3; F20=figures_v3_ame2020; [ $L = zh ] && FIG=figures_v3_zh && F20=figures_v3_ame2020_zh
  rm -rf $P/manual $P/figures $P/results $P/code
  mkdir -p $P/manual $P/figures/ame2026 $P/figures/ame2020 $P/results/ame2026 $P/results/ame2020 $P/results/compare_2016_2020 $P/results/compare_2020_2026 $P/code
  cp manual/MANUAL_v3_$L.{md,tex,pdf,html,docx} $P/manual/
  cp $FIG/*.pdf $FIG/*.png $FIG/layout_report.json $P/figures/ame2026/
  cp $F20/*.pdf $F20/*.png $F20/layout_report.json $P/figures/ame2020/
  for f in results.json diag_KA.json factcheck.json factcheck_log.txt numbers.tex filters_long.csv post_closure.csv model_rms.csv anomalies_G.csv chains.csv test_log.txt v3_facts.json; do
    [ -f results_ame2026/$f ] && cp results_ame2026/$f $P/results/ame2026/
    [ -f results/$f ] && cp results/$f $P/results/ame2020/
  done
  for c in compare_2016_2020 compare_2020_2026; do cp results/$c/*.json results/$c/*.csv $P/results/$c/ 2>/dev/null || true; done
  cp paper_v3/numbers_v3.tex $P/results/ame2026/
  # code: everything needed to regenerate both packages
  cp -r oes scripts tests check $P/code/ && find $P/code -name __pycache__ -prune -exec rm -rf {} +
  mkdir -p $P/code/data $P/code/paper $P/code/paper_v3/src $P/code/paper_v3/en $P/code/paper_v3/zh $P/code/manual
  cp -r data/README.md data/ame2026 $P/code/data/; mkdir -p $P/code/data/raw
  cp data/raw/2020_nubase_4.mas20.txt data/raw/2016_nubase2016.txt data/raw/2014-WS4-RIPL4.dat data/raw/2013-HFB27-RIPL4.dat \
     data/raw/2012-FRDM-RIPL4.dat data/raw/2025-BSkG4.txt $P/code/data/raw/; cp -r data/raw/readme_ripl4 $P/code/data/raw/
  cp paper/oes_paper.tex $P/code/paper/          # v2 source: theory and derivations are reused by assemble_v3.py
  cp paper_v3/src/* $P/code/paper_v3/src/; cp paper_v3/zh/oes_paper_v3_zh.tex $P/code/paper_v3/zh/
  cp manual/MANUAL_v3_en.md manual/MANUAL_v3_zh.md $P/code/manual/
  cp CHANGELOG.md README.md $P/code/
  (cd deliver_v3 && rm -f OES_v3_$U.zip && cd $L && zip -qr ../OES_v3_$U.zip . -x '*.aux' '*.log' '*.fls' '*.fdb_latexmk')
  echo "$U: $(du -sh $P | cut -f1) folder, zip $(du -h deliver_v3/OES_v3_$U.zip | cut -f1), files $(find $P -type f | wc -l)"
done
