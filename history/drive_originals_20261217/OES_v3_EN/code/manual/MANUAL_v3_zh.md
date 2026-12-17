---
title: "OES 滤波器工具包——使用手册（第 3 版）"
subtitle: "同奇偶曲率滤波器论文的代码、数据、图与文档"
date: "2026-12-17"
toc-title: "目录"
---

# 1. 工具包的功能

本工具包在整个核素图上计算线性质量滤波器（作用于质量过剩的精确有限差分权重核），将其与质量模型以及不同版本的质量评估进行比较，并以英文和中文生成论文中的每一个数字、表格和图。

| 滤波器 | 代码名 | 质量个数 | 表征的量 |
|---|---|---|---|
| Δ⁽³⁾ | `D3` | 3 | 奇偶指标（对关联 + 平均场） |
| R | `R` | 4 | S₂ₙ 的曲率残差（中心三阶差分） |
| R^OES | `Roes` | 4 | Δ⁽³⁾(N) − Δ⁽³⁾(N−2) |
| K | `K` | 5 | 壳曲率，不含奇偶交错；K = ½[δ₂ₙ(N) − δ₂ₙ(N−1)] |
| Ā | `Abar` | 5 | 奇偶梯度，不含曲率 |
| G_OES | `G` | 8 | Δ⁽³⁾ 的曲率 |
| C_Δ | `CD` | 9 | 奇核子猝灭；= −¼(−1)^N δ²_N δ²_Z ME |
| C | `C` | 12 | 梯度的奇核子对比；C = C_Δ(N) − C_Δ(N−2) |

每个滤波器都有中子版本（`axis="n"`，沿同位素链）和质子版本（`axis="p"`，沿同中子素链）。

# 2. 快速上手

```bash
pip install --break-system-packages numpy scipy pandas matplotlib      # Python 3.9+
./scripts/run_all_v3.sh          # tests, analysis of AME2026 and AME2020, diagnostics, fact checks, edition comparisons
/tmp/render.sh                   # or: the two make_figures.py commands of Sec. 6 (English and Chinese figures)
python3 -I scripts/make_v3_macros.py --root . --out paper_v3/numbers_v3.tex --json results_ame2026/v3_facts.json
for L in en zh; do
  python3 -I scripts/make_tables.py    --results results_ame2026 --out paper_v3/tables_$L --lang $L
  python3 -I scripts/make_tables_v3.py --facts results_ame2026/v3_facts.json --out paper_v3/tables_$L --lang $L
done
cp results_ame2026/numbers.tex paper_v3/numbers.tex
./scripts/build_v3.sh en; ./scripts/build_v3.sh zh                  # paper: pdf, tex, docx, html, md
./scripts/build_reports_v3.sh en; ./scripts/build_reports_v3.sh zh  # fact-check report: same five formats
```

全部流程在两个核上运行约需 15 分钟。输出写入 `results*/`、`figures_v3*/`、`paper_v3/` 和 `deliver_v3/<lang>/`。所有 Python 脚本均应在工具包根目录下以 `python3 -I`（隔离模式）运行。

# 3. 数据

| 文件 | 内容 | 来源 |
|---|---|---|
| `data/ame2026/mass_1.mas26` | AME2026 质量，未舍入（主数据） | AMDC，由作者提供 |
| `data/ame2026/nubase_1.mas26` | NUBASE2026（已舍入；用于舍入检验） | 同上 |
| `data/raw/2020_nubase_4.mas20.txt` | NUBASE2020，即 AME2020 基态（已舍入） | nucleardatapy 1.0.2 |
| `data/raw/2016_nubase2016.txt` | NUBASE2016，即 AME2016 基态（已舍入） | nucleardatapy 1.0.2 |
| `data/raw/2014-WS4-RIPL4.dat` | WS4（不含 RBF 修正） | RIPL-4，github.com/IAEA-NDS/RIPL-4，提交 9fab0be |
| `data/raw/2013-HFB27-RIPL4.dat` | HFB-27 | RIPL-4 |
| `data/raw/2012-FRDM-RIPL4.dat` | FRDM-2012 | RIPL-4 |
| `data/raw/2025-BSkG4.txt` | BSkG4 | nucleardatapy 1.0.2 |

SHA-256 哈希值见 `data/README.md` 和事实核查报告。模型集合只在一处定义，即 `oes.data.THEORY_FILES`；如需使用其他表格，将其放入 `data/raw/` 并登记到该字典中（读取器根据表头识别 RIPL-4 定宽格式文件、nucleardatapy 的 `Z N Mexp Mth ...` 文件以及普通的 `Z N M` 文件）。**每个模型族使用其最新的表格**：v3 的模型集合为 WS4、HFB-27、FRDM-2012 和 BSkG4。HFB-30–32 和 BSkG5 更新，但无法离线获取；获得后在此加入并重新运行全部流程。

## 3.1 新的质量评估

`oes.data.read_any(path)` 可识别 AME `mass_1` 文件（未舍入；优先使用）和 NUBASE 文件。对于新版本，先运行 `run_analysis.py --mass <file> --edition <name> --out <dir>`，再用 `compare_editions.py` 与上一版本比较。其他均无需改动。

# 4. `oes` 包

## 4.1 `oes/data.py`

- `read_ame_mass1(path)`、`read_nubase(path)`、`read_any(path)` → `{(Z, N): Entry(me, sigma, extrapolated)}`（质量过剩及其不确定度，单位 keV；对带 `#` 的值，`extrapolated` 为 True）。
- `read_theory(path)` → 模型表格的同样结构的字典（sigma = 0）。
- `THEORY_FILES`、`MAGIC`、`ME_NEUTRON`、`ME_HYDROGEN`。

## 4.2 `oes/filters.py`

- 权重核函数 `k_D3, k_R, k_Roes, k_K, k_Abar, k_G, k_CD, k_C (Z, N, axis)` 返回作用于质量过剩的 `{(dZ, dN): weight}`；`FILTERS` 将代码名映射到这些函数。
- `evaluate(table, Z, N, kernel, cov=None)` → `(value, sigma, measured)`；`sigma` 为精确传递的不确定度 √(Σ w²σ²)（给定协方差矩阵 `cov` 时为 wᵀCw）；若任一质量为外推值或缺失，`measured` 为 False。
- `kernel_norm2(kernel)`（Σw²）、`frequency_response(kernel, k)`。

添加滤波器：编写返回其权重的 `k_new(Z, N, axis)`，将其加入 `FILTERS`，并在 `tests/test_identities.py` 中添加一项测试。之后 `run_analysis.py` 会在所有位置计算它。

## 4.3 `oes/stats.py`

`chain_bootstrap(values, groups, stat, n_boot, seed)` 对整条链（区块）进行有放回重抽样，并返回统计量的分布；`explained_variance(exp, model)`；`rms(x)`。

## 4.4 `oes/plotstyle.py` 与 `oes/layoutcheck.py`

- `use_style()`、`panel_label(ax, "(a)")`、`OKABE` 配色、`MODEL_COLORS`、`chart_map(...)`（核素图分布图）。
- `nuclide_label(Z, N, filt, axis)` → 例如 `$^{66}$Fe $\bar A_n$`。
- `place_labels(ax, [(x, y, text), ...])`：避免碰撞的标注。在每个点周围的环上选取候选位置，并依据以下因素打分：文字下方的数据标记和曲线、与参考线的交叉、超出坐标轴范围，以及与图例或其他标注的重叠；联合搜索多达约 2·10⁵ 种组合。应在 `tight_layout` 之后调用。
- `save(fig, stem)` 写出 `stem.pdf` 和 300 dpi 的 `stem.png`，写出前先运行版式审查 `layoutcheck.audit(fig)`，将文字与文字的重叠（按真实旋转边框计算）、文字压住数据、图例压住数据以及小于 6 pt 的字号记录到图旁边的 `layout_report.json` 中。合格的图对应空列表。用 `artist.set_gid("layout-ok")` 可豁免某个 artist。

# 5. 分析脚本及其输出

| 脚本 | 参数 | 输出 |
|---|---|---|
| `run_analysis.py` | `--mass --theory-dir --out --edition` | `filters_long.csv`（每个滤波器值、σ、测量标志、模型值）、`results.json`、`numbers.tex`、`post_closure.csv`、`model_rms.csv`、`anomalies_G.csv`、`chains.csv`，以及带 95% 自助法拟合带的对能律拟合 |
| `diag_KA.py` | `--results --raw --mass` | `diag_KA.json`：K–Ā 检验（奇偶性、A 分箱、过渡区、链、链平移零检验、合成对照、模型）、带 95% 拟合带的 Theil–Sen 拟合、分箱中位数、噪声诱导的相关 |
| `factcheck.py` | `--results --raw [--mass]` | `factcheck.json`、`factcheck_log.txt`：97 项检查，途径 A/B/C |
| `compare_editions.py` | `--old --old-label --new --new-label --theory-dir --out` | `mass_diff.csv`、`filter_diff.csv`、`screen.csv`、`summary.json`、`headline.json` |
| `make_v3_macros.py` | `--root --out --json` | `numbers_v3.tex`（LaTeX 宏）和 `v3_facts.json` |
| `make_tables.py`、`make_tables_v3.py` | `--lang en|zh` | 两种语言中数字完全相同的 LaTeX 表格 |
| `make_factcheck_report.py` | `--lang --aux --out` | 事实核查报告（Markdown） |
| `run_all_v3.sh` | – | 并行运行 AME2026 和 AME2020 的分析链 |
| `build_v3.sh LANG`、`build_reports_v3.sh LANG` | `en` 或 `zh` | PDF、TeX、DOCX、HTML、MD 格式的论文和报告 |

`compare_editions.py` 使用的定义：若某质量的变动 > 3σ_old 且 ≥ 0.5 keV，则称其被*修订*；若某滤波器值在新版本中为干净值而在旧版本中不是，则称其带有*新信息*；其*旧系统误差*是旧版本中由外推质量构成的该值；z_sys = (new − old)/√(σ_new² + σ_old²)；*候选*满足 |z_sys| > 2，且四个模型均以同一方向未能描述该值，min|z_m| > 1。

# 6. 图

```bash
python3 -I scripts/make_figures.py --results results_ame2026 --out figures_v3    --lang en \
        --compare results/compare_2020_2026,results/compare_2016_2020 [--only fig9]
python3 -I scripts/make_figures.py --results results_ame2026 --out figures_v3_zh --lang zh \
        --compare results/compare_2020_2026,results/compare_2016_2020
```

所有可见字符串都经过 `figure_text.T(s, lang)`；中文词典为 `figure_text.ZH`。中文图使用 Noto Sans CJK SC 字体并以 DejaVu Sans 作为后备字体，负号使用真正的减号。

| 文件 | 论文（v3） | 内容 | 数据 |
|---|---|---|---|
| `fig1_kernels` | 图 1 | 权重核 (a) 与频率响应 (b) | 闭合形式 |
| `fig2_maps_neutron`、`fig3_maps_proton` | 图 2、3 | R^OES、K、Ā、C 的核素图分布 | `filters_long.csv` |
| `fig6_pairing_law` | 图 4 | Δ⁽³⁾ 随 A 的变化，含拟合定律及 95% 自助法拟合带 | `filters_long.csv`、`results.json` |
| `fig4_post_closure` | 图 5 | 壳闭合之后的均值、按奇偶性拆分、模型 | `results.json` |
| `fig5_models` | 图 6 | 解释方差；残差 rms 随 A 的变化 | `results.json` |
| `fig9_K_vs_Abar` | 图 7 | K–Ā：六边形分箱图、Theil–Sen 拟合 + 95% 拟合带、分箱中位数；零检验；子集与模型 | `diag_KA.json` |
| `fig10_odd_nucleon_quenching` | 图 8 | C_Δ 随越过壳闭合的距离的变化 | `results.json` |
| `fig8_chains` | 图 9 | ¹³²Sn 和 ²⁰⁸Pb 以上的 Δ⁽³⁾、R^OES、C；超出坐标范围的值以边缘三角形表示 | `chains.csv` |
| `fig7_consensus` | 图 10 | 四个模型均未能描述的窗口 | `anomalies_G.csv` |
| `fig11_editions_2020_2026`、`fig11_editions_2016_2020` | 图 11、12 | 版本比较 | `compare_*` |

常用操作：

- *更改颜色或字号*：`oes/plotstyle.py`（`OKABE`、`MODEL_COLORS`、`use_style`）。字号保持 ≥ 6 pt；版式审查会标记更小的文字。
- *移动图例*：修改该图函数中的 `loc`/`bbox_to_anchor`；重新渲染并查看 `layout_report.json`。
- *标注数据点*：使用 `P.place_labels`，而不是固定偏移。
- *添加拟合*：在分析脚本中计算拟合及其链自助法拟合带（参见 `diag_KA.py` 和 `run_analysis.py` 中的对能律），并用 `fill_between` 绘制该带；绝不绘制不带拟合带的拟合线。
- *翻译新标签*：将英文字符串及其中文形式加入 `figure_text.ZH`。

# 7. 统计约定

置信区间来自链（区块）自助法：均值用 4000 次重抽样，解释方差用 1000 次，Theil–Sen 直线和秩相关用 400 次，对能律重新拟合用 200 次。相关系数采用 Spearman 相关，斜率采用 Theil–Sen 估计。解释方差 = 1 − ⟨(exp − model)²⟩/⟨exp²⟩。一致性检验中的模型不确定度 = 该模型在整个核素图上对该滤波器的残差 rms。

# 8. 测试与检查

- `tests/test_identities.py`：在合成和随机质量面上检验 15 个恒等式（权重核定义、R^OES = Δ⁽³⁾(N) − Δ⁽³⁾(N−2)、K–Ā 正交性、权重核范数、K = δ₂ₙ 恒等式、Δ⁽⁵⁾、C_Δ 混合四阶差分及其 n/p 对称性、读取器测试）。
- `factcheck.py`：途径 A（独立的解析器和定义）、B（独立重新计算）、C（外部事实与稳健性）。状态为 PASS、FAIL、NOT ROBUST。
- 每个图文件夹中的 `layout_report.json`：每张图都必须为空。

# 9. 故障排除

| 症状 | 原因与解决方法 |
|---|---|
| 图中汉字显示为方框 | 安装 `fonts-noto-cjk`；CJK 字体必须位于 `font.family` 的首位 |
| pandoc 输出的中文乱码 | 使用 `LC_ALL=C.UTF-8` 运行（构建脚本已如此设置） |
| 表格中出现 `Double subscript` | 对带下标的符号使用 `make_tables_v3.fsym(filt, axis)` |
| 更新数据后某项检查 FAIL | 阅读 `factcheck_log.txt`；若某项论断检查失败，说明论文中的相应句子必须随数据一同修改 |
| 模型列读取错误 | 检查表头；`read_theory` 依据表头选择格式 |

# 10. 出处与版本

第 3 版（2026 年 12 月 17 日）：以 AME2026 为主数据；采用最新的模型表格；版本比较；拟合带；版式审查；内容完全相同的双语文件包。全部改动见 `CHANGELOG.md`，每条陈述的核验见 `deliver_v3/<lang>/factcheck/`。
