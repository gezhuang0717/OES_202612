# Data of the whole-chart figures · 整个核素图数据

Energies in keV. Uncertainties are one standard deviation, independent masses. 能量单位 keV，不确定度为一个标准差，质量相互独立。

Made by [16 plot chart of nuclides.py](../code/16%20plot%20chart%20of%20nuclides.py). One row per nuclide, only from measured masses. 每行一个核素，仅用实测质量。

| File · 文件 | Figure | 图 |
|---|---|---|
| [S27.csv](S27.csv) | Fig. S27: Whole chart: neutron and proton shell gaps | 图 S27：整个核素图：中子和质子壳隙 |
| [S28.csv](S28.csv) | Fig. S28: Whole chart in 3D: shell gap and δVpn | 图 S28：整个核素图的三维图：壳隙和 δVpn |
| [S29.csv](S29.csv) | Fig. S29: Whole chart: Δ³ and δVpn | 图 S29：整个核素图：Δ³ 和 δVpn |
| [S30.csv](S30.csv) | Fig. S30: Whole chart: AME2020 to AME2026 | 图 S30：整个核素图：AME2020 至 AME2026 |
| [S31.csv](S31.csv) | Fig. S31: Whole chart: errors of the four models | 图 S31：整个核素图：四个模型的误差 |
| [S32.csv](S32.csv) | Fig. S32: Whole chart: neutron and proton pairing gaps | 图 S32：整个核素图：中子和质子配对能隙 |
| [S33.csv](S33.csv) | Fig. S33: Whole chart: unmeasured masses that separate the models | 图 S33：整个核素图：最能区分模型的未测质量 |
| [S34.csv](S34.csv) | Fig. S34: Whole chart: δVpn minus liquid drop, data and models | 图 S34：整个核素图：δVpn 减液滴，数据与模型 |

| Column · 列 | Meaning | 含义 |
|---|---|---|
| `panel` | panel of the figure; model name in S31; `both` or `new` in S30 | 分图；S31 为模型名；S30 为两版均有或新增 |
| `value_keV`, `sigma_diag_keV` | AME2026 value and uncertainty | AME2026 数值和不确定度 |
| `LD9_keV` | the same quantity from the liquid drop | 液滴给出的同一量 |
| `plotted_keV` | what the color or height shows | 颜色或高度所示的量 |
| `model_keV` | value of the model | 模型值 |
| `I`, `scaled_MeV`, `in_fit` | S32: (N − Z)/A, gap times A^(1/3), used in the fit | S32：(N − Z)/A、能隙乘 A^(1/3)、是否用于拟合 |
| `quantity`, `at_Z`, `at_N` | S33: which quantity, and where, the mass of `Z`, `N` completes; `plotted_keV` is the largest difference between the models | S33：`Z`、`N` 的质量所补全的量及其位置；`plotted_keV` 为模型间最大差异 |
| `models_keV`, `models_minus_LD9_keV` | S34: mean of the four models, and minus the liquid drop | S34：四个模型的平均值及其减液滴 |
| `change_keV`, `change_over_sigma2020`, `sigma_ratio` | AME2026 minus AME2020, the same in AME2020 uncertainties, ratio of uncertainties | AME2026 减 AME2020、除以 AME2020 不确定度、不确定度之比 |


[Front page](../README.md) · [首页](../README%20ZH.md)
