# Uncertainties and provenance | 不确定度与数据来源

The manuscripts cite the evaluation. The packaged AME2026 input is analysis/data/ame2026/mass_1.mas26, headed 24 Oct 2026 at 17:19. The header calls it mass.mas26. The manifest gives the byte count and SHA-256. For ⁸⁰Zr see [LEBIT provenance](Zr80.md). For ²⁰⁴Pt, AME2026 I, Table I, p. 320 and II, p. 468 identify 26Fe.C (2026Fe.C). The October input −19473.6 ± 10.4 μu corresponds to −18139.544 ± 9.688 keV. The July preprint value is used solely in the sensitivity test.

正文引用质量评价。配套输入文件 mass_1.mas26 的表头为 2026 年 10 月 24 日 17:19。清单保存原始字节数和 SHA-256。⁸⁰Zr 采用 LEBIT 更新值。²⁰⁴Pt 采用 AME2026 第一部分第 320 页及第二部分第 468 页列出的 26Fe.C 更新值，七月预印本值仅用于灵敏度检验。

## One set of nine masses | 同一组九个质量

Run `python contrast_check.py` from the restored package root. [contrast.csv](contrast.csv) records both orientations, parity sign, propagated standard uncertainties and the absolute floating-point residual in keV. Write s = (−1)^(N+Z). Since wₙ = s wₚ, Var(Cₙ − s Cₚ) = (wₙ − s wₚ)ᵀ C (wₙ − s wₚ) = 0. Adding two individual variances would count the same inputs twice. The direct computation gives a maximum numerical residual of 7.28 × 10⁻¹² keV. The previous reporting threshold of 10⁻⁹ keV hid the roundoff. No measurement has been assigned this numerical tolerance as its uncertainty.

All 3,131 neighborhoods have positive individual diagonal standard uncertainties. There are 2,015 neighborhoods without extrapolated inputs before the central Z cut. Of these, 106 have complete mass covariance. These populations differ from the 1,006 odd-Z cases and from the 425 of 2,151 neutron OES increments with full covariance. For example, at Z = 21 and N = 27 the two contrasts both equal −423.68925 keV with u_diag = 1.34652 keV and u_cov = 1.34644 keV.

中子和质子两式在符号修正后，九个质量的权重逐项相同。两者之差的方差恒为零。浮点运算的最大残差为 7.28 × 10⁻¹² keV。每个对比量本身的对角标准不确定度均大于零。3131 组中有 2015 组不含外推质量，其中 106 组具备完整协方差。这里尚未施加中心核质子数限制。奇 Z 样本和中子奇偶交错增量采用不同的选取条件。

## Isotopic chains | 同位素链

[chains_u.csv](chains_u.csv) gives 1,891 individual results and window averages in total for the 18 chains. The 642 rows with complete AMDC coverage include u_cov. Blank entries mean insufficient covariance data. Each row gives the filter, endpoints, optional subtracted chain, central value and one-standard-deviation uncertainties in keV. All input masses must be non-extrapolated. For averages the code combines shared coefficients before applying either propagation. These uncertainties quantify mass errors at fixed nuclei. Chain bootstrap intervals describe a separate source of variation. Quoted ranges across isotopes describe extrema, not confidence intervals. Exact coefficients, counts, synthetic amplitudes and deterministic model predictions are distinct from measured quantities.

18 条同位素链的结果及区间平均值合计 1891 项，642 项具备完整协方差。空白表示协方差不足。均值先合并共用质量的权重，再传播不确定度。固定核素集合的质量不确定度与整链重抽样区间含义不同。跨同位素取值范围仅表示极值。

## Citation scope | 引文范围

[Claim contexts](claims.csv) pair 317 citation uses in each language with 100 bibliographic records. Source access varies by paper and is recorded in [sources.csv](sources.csv). For the selected few-keV examples see [precision benchmarks](precision.md). The two silver and dysprosium measurements constrain different observables. The latter is a decay energy. Chain averages, algebraic identities and controlled synthetic tests originate in this analysis.

中英文各有 317 处逐条引文记录，对应 100 项参考文献。来源清单注明各项证据的覆盖范围。银同位素的质量与镝的衰变能是不同观测量。链平均、恒等式和合成检验均来自本文分析。

## Model scores | 模型评分

Run `python check_scores.py` after extraction. [Results](../../logs/scores.txt) list the edition, filter, eligible count, common count, minimum and maximum, then WS4, HFB-27, FRDM-2012 and BSkG4. Each model is compared with the mean of the evaluated filter values on the same set of nuclei. The regional calculation recomputes that mean within each mass interval, including the lower bound and excluding the upper bound. Table III gives the extrema across models. Statistical intervals for differences in scores are obtained by paired resampling of chains. Changing the sign of a filter on alternating nuclei preserves squared residuals but can change the reference mean and variance.

表 III 的末列给出四个模型中最低和最高的评分。以中子奇偶交错增量为例，2151 个合格值中有 2135 个由四个模型共同覆盖。只在共同样本上计算均值和模型误差。区域评分使用各自区域内的均值，质量数区间含下限而不含上限。评分的模型间极值与配对重抽样得到的置信区间含义不同。
