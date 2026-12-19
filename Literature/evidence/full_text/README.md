# Citation review | 引文核查

The review covers 317 citation occurrences in 100 records. The same source can support multiple statements. Status applies to the scope in the checked_scope field. It does not certify every statement in the surrounding paragraph.

- [Source review](source_review.csv) lists 19 references with specific passage checks, 59 with contextual checks, two web resources and 20 unresolved for full-text verification. Source access includes author manuscripts and preprints. Page numbers refer to the linked PDF version where available.
- [Citation review](citation_review.csv) links the 317 uses to both manuscripts. Numbers in candidate_pages locate the first eight matches at most. A keyword match by itself is not evidence for a claim. The two context fields include nearby text to make the original occurrence locatable.
- [Figure 10 numerical check](numbers.csv) compares 18 reported mass excesses and their uncertainties with GSI Supplementary Table 3, JYFLTRAP Table I and TITAN Table I. The script tests contemporaneous numeric strings on the same extracted line. Row identities follow the source-table order and the manuscript mass_sources.csv.
- [Additional numerical anchors](anchors.txt) include AME2026 revision counts, evaluation codes, experimental Q values and quoted mass excesses. The AME2026 private-communication codes document the evaluators' inputs. The underlying correspondence was not reviewed.
- Sources 62–65 identify model families. The new benchmark scores and bootstrap intervals are computed results. Their validation is in check_scores.py and the pass logs. The original model articles do not report those scores.
- The [Röpke lecture](https://events.ift.uni.wroc.pl/event/68/sessions/30/attachments/111/175/Roepke3Karpacz2021.pdf) was identified by its Bethe-Weizsaecker formula and five numerical coefficients. Table XXIII uses first-author surnames. Royer and Gautier are both credited. The pairing term is given in Eq. (5) of Ref. 98. The shell term in Eq. (7) is excluded in the manuscript calculation.

## Recheck

Use Python 3 and Poppler. From this directory use pdftotext -layout on lawfully accessed source PDFs, naming the extracted text by unpadded reference number, such as 30.txt. Save the specific PDF address in 30.url. The text hashes identify the local extractions. Extraction versions can change text hashes and line breaks. Third-party articles are not redistributed. Run python numbers.py for the table tests. Run python review.py with the full set of text files for the local extraction index. The notes file contains the contextual review. Web passages require manual review.

## Limitations

Full-text verification remains unresolved for references 2, 3, 5, 7, 13, 31, 35, 47, 48, 49, 50, 52, 58, 59, 60, 63, 83, 84, 88 and 94. Access to an abstract, a publisher record, a different edition, or a later paper discussing the original was insufficient. Repeated uses still need sentence-specific review. Reference 1 was partially accessible. The two web entries describe a repository and an interactive chart.

中文说明：共索引 100 项来源和 317 处引文。19 项核对了具体段落，59 项核对了相关内容，2 项为网络资源，20 项仍缺少可核验的原文。来源层面的核对不等于每次引述均已独立验证。候选页码仅作定位。图 10 的 18 组质量过剩及不确定度与原表逐项比对。AME2026 中的私人通信仅核对了评价文献记录。论文中的模型评分和自助抽样区间由本研究计算。
