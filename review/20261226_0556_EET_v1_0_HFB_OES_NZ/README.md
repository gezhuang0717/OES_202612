# HFB mass tables and two manuscript reviews · v1.0
# HFB 质量表与两篇论文审阅 · v1.0

**26 Dec 2026 · 05:56 EET, Helsinki · 03:56 UTC** — [English manual](README_EN.md) · [中文手册](README_ZH.md) · [File list / 清单](File_list.csv) · [Excel](File_list.xlsx) · [SHA-256](SHA256.csv)

**For author review.** This archive is separate from the 22 December OES revision and 25 December N ≈ Z draft. It keeps both active RIPL-4 HFB-27 data sets. The site correction is a proposed patch. No website or deployment was changed.

**供作者审阅。** 此版本与 12 月 22 日 OES 修订稿及 12 月 25 日 N ≈ Z 稿分开保存。两篇论文沿用原有 RIPL-4 HFB-27 数据。网站更正以补丁形式保存，未修改网站或部署。

| Open / 内容 | English | 中文 |
|---|---|---|
| Start here / 先读 | [8-page guide, pp. 1–4](docs/HFB_OES_Review_EN_ZH.pdf) | [双语指南，第 5–8 页](docs/HFB_OES_Review_EN_ZH.pdf) |
| 15 nuclei × 29 quantities / 离线核对 | [Save HTML and open locally](quickcheck/HFB_check.html) | [下载后在浏览器打开，可切换中文](quickcheck/HFB_check.html) |
| OES · 48 figures / 图 | [83-page PDF](papers/OES/illustrated/OES_EN_illustrated.pdf) · [review](papers/OES/OES_review_EN.md) | [76 页 PDF](papers/OES/illustrated/OES_ZH_illustrated.pdf) · [审阅](papers/OES/OES_review_ZH.md) |
| N ≈ Z · 21 figures / 图 | [25-page PDF](papers/NZ/validation/NZ_EN_preview.pdf) · [review](papers/NZ/NZ_review_EN.md) | [23 页 PDF](papers/NZ/validation/NZ_ZH_preview.pdf) · [审阅](papers/NZ/NZ_review_ZH.md) |
| Model provenance / 来源 | [Independent audit](source/Provenance_EN.md) | [独立核查](source/Provenance_ZH.md) |
| Reproduction / 复现 | [External inputs](RESTORE_EN.md) · [tests](tests/) | [外部输入](RESTORE_ZH.md) · [测试](tests/) |
| Changes / 修订 | [Website](corrections/website.patch) · [OES](papers/OES/OES_sources.patch) · [N ≈ Z](papers/NZ/nz_source.patch) | [网站清单](corrections/website_changes.csv) · [原始源文件](records/papers/) |

The 9,985-row legacy file agrees within 5 keV with HFB-24 at Z = 8–109 and HFB-27 at Z = 110–124. Retain the distinct 8,392-row HFB-24 edition. For ¹³²Sn the corrected HFB-17 neutron OES increment is 1,370 keV. The archived selection gave 1,231 keV. [Impact by observable](results/impact.csv) · [examples](results/examples.csv) · [row-level comparisons](results/mass_ledger.csv).

旧表共 9,985 行。在 5 keV 容差内，Z = 8–109 对应 HFB-24，Z = 110–124 对应 HFB-27。独立保留 8,392 行 HFB-24。¹³²Sn 的 HFB-17 中子 OES 增量由旧值 1,231 改为 1,370 keV。[各物理量的变化](results/impact.csv) · [核素示例](results/examples.csv) · [逐行比较](results/mass_ledger.csv)。

## Reproduce / 复现

Use a fresh checkout. Run `python verify.py` here to check the published files and reverse all three patches in temporary directories. For the numerical rerun, follow the manual and restore the ten third-party snapshots by URL and SHA-256 or from local copies. Offline restoration was tested. Availability of the live providers may vary. Unflagged AME2026 means a non-extrapolated evaluated mass, which may involve an indirect measurement.

在新副本的本目录中运行 `python verify.py`，即可核验文件并在临时目录中测试三个补丁的应用和撤销。重算前按手册从本地副本或按 URL 与 SHA-256 恢复十个外部文件。离线恢复已验证，外部站点的实时可用性可能变化。无 # 标记的 AME2026 质量为非外推评价值，可以来自间接测量。

[Figure atlas / 图集](Figure_atlas.md) · [Release record / 版本记录](RELEASE.md) · [Tests / 检验](tests/offline.log) · [Original handoff / 交接基线](https://github.com/gezhuang0717/OES_202612/blob/d7da0a7b610e316b661a9ac06f13584e1cd0ac9d/HANDOFF.md)
