# Logical sequence and physics checks | 物理逻辑与顺序核查

Based on [ba5633b](https://github.com/gezhuang0717/OES_202612/commit/ba5633b81e93297bb46038a803fcc5f869db067a). The two editions share equation order, numerical tables and references. Figures retain their language-specific labels. The 37 numbered equations occupy 33 display environments including unnumbered derivations. See [equation pages](equations.csv) and [callouts and captions](order.csv).

## Definitions and derivations | 定义与推导

- Sections I–II introduce the sign conventions, derive the residual and the OES identity in Eqs. (3)–(9), then develop the other filters. The centers follow the definition of the parity-balanced curvature. Frequency limits follow the definition of the Fourier response.
- Equation (8) introduces a formal spacing h for a smooth mass trend. The third derivative is evaluated about N−1. Appendix A 2 derives the leading coefficient 1/4 and the bound on the remainder from the moments. No numerical derivative replaces the exact mass combination at h = 1.
- The cancellation of a linearly varying staggering amplitude refers to the specified mass-excess surface. A linear amplitude in the two-neutron separation energy need not cancel. The appendix uses the average for the background contribution to the parity-averaged increment and refers to Eq. (5) for the residual.
- Sections II–IV define the diagonal and covariance uncertainties before use. Equation (22) distinguishes tabulated uncertainties from the covariance diagonal. At a common index the three-point and gap error correlation alternates between +2/3 and −2/3 for equal independent errors. The adjacent K and A-bar overlap is an unnormalized dot product.
- Sections V–XII distinguish sample covariance from measurement covariance, account for the sign of the curvature terms, and state the equal-variance and stationarity assumptions behind the fluctuation interpretation. Equation (20) supplies the cross-shell definition used in Fig. 14.
- Sections XIII–XIV separate empirical constraints, hypotheses and tests from the final results. The condensed discussion retains regional exceptions and the dependence on the choice of window.

第II节先定义滤波器，再给出中心位置、频率响应和物理解释。式（8）用形式步长说明三阶导数近似的误差阶数，附录A第2节给出系数和余项界。实际计算仍按式（7）直接组合质量。对质量过剩的线性交错振幅与双中子分离能的线性交错振幅分别讨论。式（22）将误差传播提前至应用之前。在等精度、独立误差假定下，三点指标与壳隙指标的误差相关系数随中子数奇偶性变号。讨论部分区分直接约束、待检验假设与结论。

## Checks | 核验

Run bash three_passes.sh from the restored root after compilation. The three logs repeat the same full automated suite. They are consistency checks, not three independent peer reviews. The earlier and revised editions share the same numerical tables and plots. Float placement in two-column REVTeX can put a caption several pages after its first mention.

排版后运行 bash three_passes.sh。三份日志记录同一套完整自动化核验的三次运行。两栏排版可能使图表与首次引用相隔数页。请按顺序清单查阅。
