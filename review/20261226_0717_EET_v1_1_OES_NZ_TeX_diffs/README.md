# OES and N ≈ Z • manuscript comparisons v1.1

**26 December 2026, 07:17:59 Helsinki (EET) / 05:17:59 UTC** · [中文](README_ZH.md) · [Decisions for the author](Decisions_EN.md) · [File index](File_list.csv)

The 25 December snapshot isolates the changes made in [review v1.0](https://github.com/gezhuang0717/OES_202612/tree/b568879d0c32c50bedf63aaca45ecee1b07009e0/review/20261226_0556_EET_v1_0_HFB_OES_NZ). The earlier comparisons include changes already present at the start of review. **Red means deletion. Blue means insertion.** This release adds comparisons and a separate S9 proof. The project originals, source templates and proposal v1.0 are unchanged. Author approval is pending.

| Paper and starting point | Marked PDF | Marked TeX | Exact changes |
|---|---|---|---|
| OES · immediately before review, 22 Dec title page in the 25 Dec snapshot | [84 pages](OES/EN/OES_preedit_EN.pdf) | [TeX](OES/EN/OES_preedit_EN.tex) | [17 changes and reasons](comparison/OES_changes_EN.md) |
| OES · [arXiv 2612.31895v1](https://arxiv.org/abs/2612.31895v1) | [88 pages](OES/EN/OES_arxiv_EN.pdf) | [TeX](OES/EN/OES_arxiv_EN.tex) | [Full diff](comparison/OES_arXiv_v1_to_OES_review_26Dec_EN.diff) |
| N ≈ Z · 25 Dec draft 2 | [27 pages](NZ/NZ_EN_vs_20261225.pdf) | [TeX](NZ/NZ_EN_vs_20261225.tex) | [23 replacements and two additions](comparison/NZ_changes_EN.md) |
| N ≈ Z · 24 Dec draft 1 | [38 pages](NZ/NZ_EN_vs_20261224.pdf) | [TeX](NZ/NZ_EN_vs_20261224.tex) | [Full diff](comparison/NZ_draft1_24Dec_to_NZ_review_26Dec_EN.diff) |

[OES source ZIP](OES_TeX_v1_1.zip) · [N ≈ Z source ZIP](NZ_TeX_v1_1.zip) · [All source pairs](comparison/README.md) · [84 entries in EN and ZH](comparison/changes.csv) · [Original snapshots](sources/README.md)

## Two separate questions

**What changed between the earlier baseline and 25 December?** The [archived arXiv TeX](OES/arXiv_2612.31895v1.tar.gz) matches all 177,059 bytes of the direct arXiv v1 source. [OES historical changes](comparison/OES_arXiv_v1_to_OES_preedit_25Dec_EN.diff) include the paired Student intervals [55,226], [69,187], [54,273] keV replacing [79,197], [84,173], [86,238]. The depths stay 140, 128 and 164 keV. The restricted 1,480-pair result 1.40 [1.23,1.60] was already present. The 1,525-pair result stays 1.32 with upper limit 1.61 in v1 and 1.60 in the later S2 table. The valley relation and odd–odd double difference were added, smooth binding moved to S3, and [the figures](OES/OES_figure_history.pdf) grew from 14 to 48. The original 14 rendered differently at 144 dpi in the later draft. A rendering change can be typographic. The tables increased from 23 to 28 and references from 100 to 112.

The [24 to 25 December N ≈ Z changes](comparison/NZ_draft1_24Dec_to_NZ_preedit_25Dec_EN.diff) expanded the mass analysis to decay rates, Gamow–Teller energies, the mass evaluation and shell-model checks. The draft grew from 9 to 12 main sections, 13 to 21 figures, one to three tables and 36 to 68 citations. No separate arXiv version of N ≈ Z was authenticated. The 24 December repository version provides the earlier comparison. The Chinese OES companion from the 20 December submission folder also has an exact historical source diff.

**What did the review change?** Both languages have 17 changed OES lines and 23 replacement lines plus two RIPL-4 bibliography insertions in N ≈ Z. The display equations, manuscript table environments and image calls in each pre-edit and reviewed pair match byte for byte. Inline formula interpretations, references, prose, numerical labels and caption changes appear in the registers above. N ≈ Z has 70 bibliography entries after review. The most important numerical correction is E₂/E₁ = 2.96–3.19. External sensitivity tables for ¹⁰⁰Sn also changed. The authors’ active HFB-27 calculations did not use the website’s mixed HFB-17 file. Neither HFB-17 nor HFB-24 was substituted into these manuscripts.

## Figures and reproduction

[OES figures and hashes](OES/figure_history.csv) · [N ≈ Z graphics audit](NZ/figure_checks.csv) · [S9 unit proof](S9/NZ_S9_EN_ZH_proof.pdf) · [S9 source patch](S9/NZ_S9_label.patch)

The marked N ≈ Z papers intentionally retain the unit clipping found in the generated review Fig. S9(e). The separate fix moves the label and leaves all 259 vector drawings unchanged. [S7](NZ/figures/Fig_S7.pdf) indicates the mirror-derived inputs. For OES the caption changes use the same 48 PDF assets per language. The marked copies adjust page layout, CJK fonts and certain display widths. Review-only tests and author choices are [listed separately](Decisions_EN.md).

Download the source ZIP of the desired paper. Use Python 3.10+ and Git to run **python comparison/check.py**. It verifies all source identities and applies every unified patch in both directions. The original editable source patches target [the pre-edit checkout](https://github.com/gezhuang0717/OES_202612/tree/d7da0a7b610e316b661a9ac06f13584e1cd0ac9d) in a disposable copy. The clean source snapshots retain their historical manuscript dates. The exact patches are authoritative for source recovery. The marked PDFs are reading copies. See the [OES build guide](OES/README.md), [N ≈ Z build guide](NZ/README.md), [OES validation](OES/validation.log), [N ≈ Z validation](NZ/CHECKS.md), [patch tests](comparison/patch_checks.csv), [archive verification](verification.txt) and [checksums](SHA256SUMS_MASTER). No new experimental evaluation or shell-model diagonalization was performed.
