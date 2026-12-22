# Data of the 3D figures · 三维图数据

Energies in keV. Uncertainties are one standard deviation, independent masses. 能量单位 keV，不确定度为一个标准差，质量相互独立。

Made by [2 plot 3D examples.py](../code/2%20plot%203D%20examples.py). One row per nuclide.

| File · 文件 | Figure | 图 |
|---|---|---|
| [K90.csv](K90.csv) | Fig. 12: Shell-gap change near N = 90 | 图 12：N = 90 附近壳隙的变化 |
| [S01.csv](S01.csv) | Fig. S1: Δ³ around N = 82 | 图 S1：N = 82 附近的 Δ³ |
| [S02.csv](S02.csv) | Fig. S2: Shell gap, S to Co (N = 28, 32) | 图 S2：壳隙，S 至 Co（N = 28、32） |
| [S03.csv](S03.csv) | Fig. S3: OES increment around N = 50 | 图 S3：N = 50 附近的交错增量 |
| [S04.csv](S04.csv) | Fig. S4: OES increment around N = 126 | 图 S4：N = 126 附近的交错增量 |
| [S05.csv](S05.csv) | Fig. S5: K near N = 60 | 图 S5：N = 60 附近的 K |
| [S06.csv](S06.csv) | Fig. S6: Mean increment Ā near N = 90 | 图 S6：N = 90 附近的平均增量 Ā |
| [S07.csv](S07.csv) | Fig. S7: Odd-proton contrast around ¹³²Sn | 图 S7：¹³²Sn 附近的奇质子对比 |
| [S08.csv](S08.csv) | Fig. S8: Odd-proton contrast around ²⁰⁸Pb | 图 S8：²⁰⁸Pb 附近的奇质子对比 |
| [S09.csv](S09.csv) | Fig. S9: δVpn near N = Z | 图 S9：N = Z 附近的 δVpn |
| [S10.csv](S10.csv) | Fig. S10: OES increment near N = Z | 图 S10：N = Z 附近的交错增量 |
| [S11.csv](S11.csv) | Fig. S11: ⁸⁰Y in AME2020 and AME2026 | 图 S11：两版 AME 中的 ⁸⁰Y |
| [S12.csv](S12.csv) | Fig. S12: Shell gap minus liquid drop LD9 | 图 S12：壳隙减液滴 LD9 |
| [S13.csv](S13.csv) | Fig. S13: Proton OES increment around Z = 82 | 图 S13：Z = 82 附近的质子交错增量 |
| [S14.csv](S14.csv) | Fig. S14: Curvature G beyond N = 82 | 图 S14：N = 82 以上的曲率 G |
| [S21.csv](S21.csv) | Fig. S21: Island of inversion, N = 20 | 图 S21：反转岛，N = 20 |
| [S22.csv](S22.csv) | Fig. S22: Deformed gap N = 152 | 图 S22：形变壳隙 N = 152 |
| [S23.csv](S23.csv) | Fig. S23: δVpn around ²⁰⁸Pb | 图 S23：²⁰⁸Pb 附近的 δVpn |
| [S24.csv](S24.csv) | Fig. S24: Δ³ in the rare earths | 图 S24：稀土区的 Δ³ |
| [summary.csv](summary.csv) | smallest and largest value of each figure | 各图的最小值和最大值 |

| Column · 列 | Meaning | 含义 |
|---|---|---|
| Z, N | position | 位置 |
| x, y | plotted coordinates; x = N + 1/2 for K and Ā | 绘图坐标；K 和 Ā 的 x = N + 1/2 |
| AME2026_keV, sigma_diag_keV | value and uncertainty | 数值和不确定度 |
| AME2020_keV, sigma2020_diag_keV | the same with AME2020 | AME2020 的数值和不确定度 |
| AME2020_extrapolated | True if an AME2020 input is extrapolated | AME2020 输入含外推值时为 True |
| LD9_keV | nine-term liquid drop | 九项液滴模型 |
| plotted_keV | value drawn (S12: minus LD9) | 所绘数值（S12 减去 LD9） |
| departure_keV | local peak or dip: value − mean of the two neighbours two neutrons away (S13: protons) | 局部峰或谷：数值减去相隔两个中子的两邻核平均（S13 为质子） |
| WS4_keV … BSkG4_keV | model values | 模型值 |
| named_in_map | True if named in panel (c) | (c) 中标出名称时为 True |


[Front page](../README.md) · [首页](../README%20ZH.md)
