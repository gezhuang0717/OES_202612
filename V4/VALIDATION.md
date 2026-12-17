# V4 validation, 17 December 2026

## Scientific checks performed
* 42,375 non-R experimental stencil rows independently verified against original unrounded mass data and diagonal uncertainties, including extrapolation flags.
* 3723 matching rows, 2687 nonextrapolated; official unrounded source identical SHA-256, rounded official file max ME difference 0.000004 keV and marginal error difference 0.000005 keV; flags identical.
* Exact parity covariance identity confirmed for five data/model sets; parity-stratified mixed correlation reproduced.
* 2500 unique-odd-sequence rotations, 28 closure window cases each with 30,000 chain and adjacent-block bootstrap replicates, model scores on common support, candidate contribution table.
* Official 1,112,286-record lower triangle, 1491 diagonals; complete 3249/27602 supported non-R nonextrapolated stencils checked; other 24353 marked missing; no zero imputation. All selected Sb/Bi stencils lack full coverage. The raw mass covariance is not the covariance of every observable or cross-edition difference.
* 6 bilingual figure sets generated as PNG and PDF, scripts retained, CJK glyph warnings corrected.
* Actual TITAN 137/138Sb input and 137Sb influence traced through AME2026 I/II and arXiv:2607.05647.

## Limitations
No direct BSkG5 numerical benchmark; no complete AME secondary response matrix, old/new cross-edition covariance, individual candidate assignment audit, or genuinely blind holdout. This is a retrospective methods/benchmark manuscript. Public data release, author metadata and target-journal review remain pending. The revision report records each point and how V4 responds. The original source reports are archival, not silently modified.

## Document validation
* English and Chinese APS clean .tex compiled using genuine revtex4-2 (APS PRC reprint), Tectonic 0.17.0; output 7 and 6 pages respectively. Both PDFs open, six figure captions each, no unresolved citation markers or overfull boxes in final compilation logs. Underfull-reference/paragraph warnings remain nonfatal; no external bibliography is needed. Chinese is a reference edition.
* PDF vector CJK labels were repaired by using Type 3 glyphs in Chinese PDFs instead of the TTC/CFF Type 42 mismatch; visually checked final embedded Chinese figures. English figures use Type 42. Matplotlib log has no glyph warnings.
* Regular paper PDFs rendered via LibreOffice, 10 EN and 9 ZH pages. Revision reports 5 EN and 4 ZH, clean supplements 2 pages each, archived critical referee report 8 pages. PDF opening, text extraction and page montages verified. The regular Chinese Word-derived PDF has a short final bibliography page; the clean REVTeX version is the typeset reference manuscript.
* Documents available in MD, TEX, DOCX, HTML and PDF; HTML embeds paper figures and uses MathML. Regular PDFs differ in typography from the REVTeX version, not scientific content.
