# Review v1.0 / 审阅版本 v1.0

Opened 2026-12-26 05:56 EET (Europe/Helsinki, UTC+02:00). The timestamp in the directory is the start of archiving. Git records the later commit time. The previous research package was completed at 05:39:05 EET. This review version does not supersede either manuscript. The author decides when to adopt each correction.

本版本于赫尔辛基时间 2026 年 12 月 26 日 05:56 开始归档。目录时间为归档起始时间，实际提交时间以 Git 为准。原始研究包于 05:39:05 完成。本次评阅稿不替代两篇原稿，由作者决定是否采纳各项更正。

| Item / 项目 | Evidence / 证据 |
|---|---|
| OES sources / 论文基线 | [d7da0a7](https://github.com/gezhuang0717/OES_202612/tree/d7da0a7b610e316b661a9ac06f13584e1cd0ac9d) · [25 original blob IDs / 25 个原件编号](records/paper_sources.json) |
| Website / 网站基线 | [15f76f5](https://github.com/gezhuang0717/gezhuang0717.github.io/tree/15f76f5cfd70edb64ba6af0d02d29468722a25f1) · [21 paths / 21 个路径](corrections/website_changes.csv) |
| Checks / 测试 | [Source and numerical rerun / 来源和独立复核](tests/offline.log) · [JS](tests/node.log) · [Python](tests/python.log) · [Browser / 网页](tests/browser.log) · [Atlas / 图集](tests/atlas.log) |
| Proofs / 评阅稿 | [OES](papers/OES/illustrated/README.md) · [N ≈ Z](papers/NZ/validation/NZ_build.txt) · [181 checks / 181 项核查](papers/NZ/validation/nz_paper_checks.txt) |
| Identity / 完整性 | [SHA256.csv](SHA256.csv) excludes itself. File lists exclude their own CSV and Excel and the final digest manifest. 完整性清单不含自身。文件目录不含自身两种格式及最终哈希清单。 |

The first local proof recorded two English overflows. A layout-only change on page 30 resolved both. [Proof comparison](papers/OES/illustrated/layout_check.log). Remaining work includes [original literature passages](papers/OES/inputs/outstanding.csv), final spacing and bookmark checks, and author decisions on interpretation and scope. No new KSHELL calculation, website deployment, external operating-system verification or live acceptance. No PR or branch change. The archive follows the main-only folder convention. For recovery use the pinned baseline, or reverse the source patches in a separate clean checkout. Preserve the active sources.

第一版英文稿两处纵向溢出已通过调整第 30 页排版消除，见[比对记录](papers/OES/illustrated/layout_check.log)。尚需核对[文献原文](papers/OES/inputs/outstanding.csv)、间距及书签，并由作者决定解释和范围。未重新进行 KSHELL 计算、网站部署、跨操作系统验证或线上验收。未改动其他分支或拉取请求。版本按约定存放于 main 的独立目录。如需恢复，请使用上述固定基线或在独立干净副本中逆向应用补丁，保留现有原稿。
