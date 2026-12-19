# AME2026 coverage by nuclide

[Excel](AME148.xlsx) · [CSV](AME148.csv) · [Script](check.py) · [Validation](validation.txt)

[Part I, p. 21](https://amdc.impcas.ac.cn/masstables/Ame2026/Huang_2026_Chinese_Phys._C_50_120002.pdf#page=21) reports 142. [Figure 2, p. 20](https://amdc.impcas.ac.cn/masstables/Ame2026/Huang_2026_Chinese_Phys._C_50_120002.pdf#page=20) contains 148 distinct red circles excluding the legend. Mapping the vector centers onto the neutron and proton grid gives exactly the 148 newly non-extrapolated ground-state entries (140 previously estimated and eight absent). No coordinate is unique to either set. The prose provides no list of 142 from which six exceptions could be identified. The origin of the numerical difference remains open.

The spreadsheet links each row to the figure and the printed Part II and NUBASE2026 tables. ME and u denote mass excess and its quoted uncertainty in keV. Blank AME2020 fields indicate absence. Agreement at printed precision is a consistency check across evaluations sharing inputs. It does not establish independent measurements. Requiring N and Z of at least eight removes ⁹N and ¹⁸Mg. BSkG4 lacks ²⁸O, leaving 145 of the 146 for model comparison.

## Reproduction

From coverage148, download [Part I](https://amdc.impcas.ac.cn/masstables/Ame2026/Huang_2026_Chinese_Phys._C_50_120002.pdf), [Part II](https://amdc.impcas.ac.cn/masstables/Ame2026/Huang_2026_Chinese_Phys._C_50_120003.pdf) and [NUBASE2026](https://amdc.impcas.ac.cn/masstables/Ame2026/Kondev_2026_Chinese_Phys._C_50_120001.pdf) into source as 17.pdf, 18.pdf and 19.pdf respectively. Use the repository LD2026/input directory or first run python verify.py restored at the archive root. Install Poppler (pdftotext), then run

```sh
(cd source && sha256sum -c ../inputs.sha256)
python -m pip install PyMuPDF openpyxl
python check.py source
```

## 中文

AME2026 第一部分第 21 页正文给出 142，图 2 去除图例后有 148 个不同的红圈。逐点核对后，全部坐标均与质量表新增的非外推条目一致，其中 140 个在 AME2020 中为外推值，8 个未收录。正文未列出 142 个核素的清单，无法确定所谓的六个例外或数字差异的成因。第二部分与 NUBASE2026 的基态质量过剩及其不确定度均在刊载精度内相符。要求中子数和质子数均至少为 8 后，剔除 ⁹N 和 ¹⁸Mg，剩余 146 个。BSkG4 缺少 ²⁸O，共同样本为 145 个。
