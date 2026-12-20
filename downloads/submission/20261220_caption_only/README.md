# OES submission candidates · 20 December 2026

| Language | Manuscript | Source | Full package |
|---|---|---|---|
| English, 37 pages | [PDF](OES_EN.pdf) | [TeX](OES_EN.tex) | [ZIP](OES_EN_submission.zip) |
| 中文，32 页 | [PDF](OES_ZH.pdf) | [TeX](OES_ZH.tex) | [ZIP](OES_ZH_submission.zip) |

The [only source change](../../../review/20261220_current/caption_only.patch) relative to the 19 December manuscript is the Figure 11 caption in each language, on English page 28 and Chinese page 26. All 14 figure files in each archive retain their original bytes. The earlier numbered redraw is superseded. The longer caption changes the layout of subsequent text. Extract the full ZIP to compile with Tectonic.

## Why the axis has half steps

Both neutron number N and proton number Z are integers. The plotted quantity combines two neighbouring values and the horizontal axis labels the pair. For Ba at Z = 56,

$$K(90.5)=R_n(90)+R_n(91)=\frac{\delta_{2n}(90)-\delta_{2n}(89)}{2}=\frac{417.661-800.913}{2}=-191.626\ \mathrm{keV}.$$

The residual indices average to 90.5. The gap indices average to 89.5. This offset follows from the definition of the two-neutron gap, which uses separation energies at N and N + 2. The dashed guide at 90 is a cell boundary. A positive value indicates an increasing gap from N − 1 to N.

## 图 11 的半整数横坐标

中子数 N 和质子数 Z 都是整数。横坐标表示相邻两个残差的中点。以钡为例，Z = 56，横坐标 90.5 表示中子数 90 和 91 处残差之和，等于双中子壳隙从 89 到 90 变化量的一半，即 −191.626 keV。两个壳隙指标的中点是 89.5。虚线位于两个格子的边界。中英文稿都只修改图 11 的图注，保留全部原图。

[Checks](../../../review/20261220_current/validation.txt) · [Detailed reports and unresolved evidence](../../../review/20261220_current/README.md) · [SHA-256](SHA256SUMS)
