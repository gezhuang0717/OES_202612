# Mass-filter figures 5, 6, 8 and 9 | 质量滤波图

Use Python 3.12 with pandas, NumPy, Matplotlib, fontTools and Noto Sans CJK. Run from Literature. ROOT denotes the existing analysis directory containing results_ame2026 and data/raw. AME denotes the path to the fixed-width AME2026 mass_1.mas26 file. Input tables are not redistributed here.

    python plots/redraw.py --results "$ROOT/results_ame2026" --lang en --out EN/figures
    python plots/redraw.py --results "$ROOT/results_ame2026" --lang zh --out ZH/figures
    python plots/verify9.py "$ROOT" "$AME"

The redraw reads v5.json, v6.json, v6_chains.csv, v5_closure_profiles.csv, v5_pn.csv and v5_odd_proton.csv. Logs show the panel number and final vertical limits. Assertions test data coordinates and error-bar heights. Figure 9 uses three rows. The first preserves the experimental scale, the second includes all model values, and the third gives signed model residuals. The vertical dotted line marks the neutron closure. Lines join consecutive points without smoothing. No frame symbols substitute for numerical values.

The independent check uses the nine-point product of the two second differences, multiplied by minus one quarter times neutron-number parity. The diagonal uncertainty is the Euclidean norm of the weighted input uncertainties. Their absolute sum gives the bound. The source plot table is rounded to 0.001 keV. Check all 60 AME entries and each of 32 predictions per model against the original RIPL and BSkG4 tables. This tests implementation, not physical accuracy of the models.

在 Literature 目录中运行上述命令。ROOT 指含 results_ame2026 和 data/raw 的原分析目录，AME 指 AME2026 固定列质量表。中文绘图使用 Noto Sans CJK 字体。图 9 上排保留实验趋势，中排显示全部模型值，下排显示模型减去评估值的残差。竖直点线表示中子闭壳位置。折线连接相邻数据点，未作平滑处理。核查脚本从原始质量表重算 60 个评估值、对角不确定度、保守上界及 128 个模型预言。图表数据保留到 0.001 keV。
