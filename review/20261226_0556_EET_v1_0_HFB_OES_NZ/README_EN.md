# HFB mass tables and two manuscript reviews

**Review v1.0** · 2026-12-26 05:56 EET (UTC+02:00) · 03:56 UTC · [Folder index](README.md) · [File list](File_list.csv) · [Restore external inputs](RESTORE_EN.md)

26 December 2026 · [中文版](README_ZH.md) · [Eight-page guide](docs/HFB_OES_Review_EN_ZH.pdf) · [Offline viewer](quickcheck/HFB_check.html)

**Replace the old website HFB-17 input and recalculate affected exports. Keep both active HFB-27 calculations.** The website patch and the two manuscript revisions are archived for the author. All original manuscript and website records remain in their previous locations. No website deployment or new shell-model diagonalization took place.

## Author review order

1. Open the viewer locally. Start with the ¹³²Sn neutron OES increment. The historical, restored HFB-17, HFB-24 and RIPL-4 HFB-27 values are 1,231, 1,370, 1,225 and 1,075.5 keV. Switch to ¹⁰⁰Sn mass excess for a +1,627 keV change. Confirm that HFB-17 has no ²⁵⁵Db value. The dropdown covers 15 nuclei × 29 quantities. A missing measurement or theory prediction stays blank.
2. Review [the table audit](source/Provenance_EN.md) and [input manifest](source/table_sources.json). The [25 December handoff](https://github.com/gezhuang0717/OES_202612/blob/d7da0a7b610e316b661a9ac06f13584e1cd0ac9d/HANDOFF.md) diagnosed 99.8% agreement on measured masses. Checking all 9,985 rows revealed the Z = 110 transition. Keep 8,388 finite BSk17 masses from O2scl cross-checked against LISE++ and retain the separate 8,392-row HFB-24 distribution. Its masses agree with three other copies. The original ULB server was unavailable. The raw HFB-24 hash in the old site metadata is inherited. The numerical checks do not prove the assembly history.
3. Read the [OES critique](papers/OES/OES_review_EN.md) with the [illustrated OES proposal](papers/OES/illustrated/OES_EN_illustrated.pdf). Check Secs. VI–VII and S33. Retain the restricted ratio 1.403 and show the stricter 1.480 sensitivity beside it. Qualify the odd-energy interpretation. Separate valley depth from asymmetry. Rank experimental targets by closest-pair separation as well as range. The 100 keV screen is illustrative. New sensitivity calculations are reported in the review, separate from the manuscript’s archived results.
4. Read the [N ≈ Z critique](papers/NZ/NZ_review_EN.md) with the [illustrated proposal](papers/NZ/validation/NZ_EN_preview.pdf). Check Secs. V C and X B, the α-linked errors, Fig. S7 and extrapolation flags. The two ratio ranges belong to different quantities. Keep −56.577 ± 0.113 MeV for ¹⁰⁰Sn conditional on the adopted weights and independence. The decision on scope, authorship, disclosure wording and public distribution remains with the author.
5. Before any future release, complete the [outstanding primary-passage checks](papers/OES/inputs/outstanding.csv), inspect the full proofs and regenerate any older HFB-17-dependent downloads and private figures. The two manuscript HFB-27 columns reproduce all 8,507 and 5,545 available RIPL-4 predictions exactly. No HFB-17 or HFB-24 column enters either active comparison. Keep the unrounded RIPL-4 selection distinct from the 8,386-row rounded website HFB-27 option.

## What changed and where

| Item | Files and scope |
|---|---|
| Baselines | [Website 15f76f5](https://github.com/gezhuang0717/gezhuang0717.github.io/tree/15f76f5cfd70edb64ba6af0d02d29468722a25f1) and [OES d7da0a7](https://github.com/gezhuang0717/OES_202612/tree/d7da0a7b610e316b661a9ac06f13584e1cd0ac9d). Frozen website originals are in records/original. All 25 changed manuscript originals are in records/papers with their blob IDs. The handoff file is historical. |
| Website | [21-path patch](corrections/website.patch) and [file hashes](corrections/website_changes.csv). The offline website subset is sufficient for the mass builder. A full checkout is required to build the actual site. Original data, corrected source metadata, aggregate JSON, lazy payloads, help, popup, CSV export and comparison controls are separated. A stale input or swapped model fails the build. The browser checks metadata and, where Web Crypto is available, payload hashes. |
| Examples | Default manuscript chain examples restore unflagged AME2026 only. “Compare on chain” adds HFB-17 and HFB-24 explicitly. Atlas Fig. S31 identifies RIPL-4. S33 keeps the original range map and links a separate [911-row screen](website/static/oes/paper/data/S33_precision.csv). The two new model overlays are optional. The 18 future 3D concepts in the handoff are outside this correction. |
| Manuscripts | [12-file OES patch](papers/OES/OES_sources.patch) and [13-file N ≈ Z patch](papers/NZ/nz_source.patch) edit the generators and source texts. The OES illustrated proofs use 44 verified substitutions with the original 48 graphics per edition. Earlier text-only previews intentionally omit graphics. N ≈ Z includes regenerated figures, 21 PDF assets, TeX, fonts, corrected tables and validation logs. |
| Data | [Identity](results/identity.csv), [row-level crosswalk](results/mass_ledger.csv), [impact](results/impact.csv), [matched values](results/measured_grid.csv), [examples](results/examples.csv), [boundary diagnostics](results/drip.csv), [filter inputs for JS verification](results/filter_reference.csv). Blank values represent unavailable data. All energies in these CSVs are in keV. |

## Physical conventions and numerical checks

At fixed Z use neutral-atom mass excess in energy units. The conventional three-point indicator is Δₙ⁽³⁾(N) = (−1)ᴺ [m(N+1) − 2m(N) + m(N−1)]/2. Subtract the same indicator two neutrons earlier to obtain the same-parity increment. The coefficient at N−1 cancels. Combine repeated masses before testing availability or propagating errors. The proton formula interchanges Z and N. The plotted midpoint of adjacent increments, N+½, differs from the center N−½ of the six input masses. The code in analysis/impact.py defines all 29 observables independently of the JS implementation.

A shift is restored HFB-17 minus legacy. The model-only sample requires both predictions. The matched sample requires those two plus adopted HFB-24 and unflagged AME2026, at the anchor and every nonzero input. It differs from the paper's four-model sample. RMS uses the raw square mean without centering. A sign reversal requires a strictly negative product. For mass excess 1,862/2,592 shifts exceed 100 keV and RMS is 362.320 keV. For neutron OES increments RMS is 408.318 keV and 638/2,136 reverse sign. At ¹³²Sn the shift is +139 keV. The corrected increment is 93.56 keV above AME2026. A tabulation tolerance cannot be used as a model error bar.

For the AME example errors the independent estimate uses the sum of squared weighted uncertainties. The partial AMDC value uses wᵀCw for covered masses and adds independent terms for uncovered inputs, setting unknown cross terms to zero. Read covered and inputs together. This assumption can miss correlations. Theory uncertainties stay unspecified. The experimental values are from frozen AME data, without re-evaluating the underlying measurements.

The last positive separation energy must be followed by a nonpositive entry at the next integer. Fixed coordinate is Z for neutron emission and N for proton emission. Among chains bracketed in both versions, the boundary changes for 23/63 Sₙ, 37/77 S₂ₙ, 28/132 Sₚ and 33/145 S₂ₚ. These diagnostics depend on coverage and parity. They are model comparisons, without an experimental drip-line claim.

## Run locally

From the extracted folder use Python 3.12 and Git for the first command. The rerun also needs Node.js (tested v24), NumPy, h5py, pytest and SciPy. It copies working files to temporary directories. Do not run with assertions disabled.

```bash
python verify.py
python restore_inputs.py
python -m pip install numpy==2.3.5 scipy==1.17.0 h5py==3.16.0 pytest
python verify.py --rerun
```

[SHA256.csv](SHA256.csv) excludes itself. Verification checks file bytes and all three patches forward and backward in fresh temporary trees. The offline rerun checks five provenance tests, exact raw cross-checks, rebuilt payloads, 20 packaged Python and two packaged Node tests, the impact tables, 16 JS filters, OES and N ≈ Z numerical tests. The broader checkout regression logs cover 28 Python and 65 JS tests, including the packaged tests. The JS/Python comparison verifies 239,915 finite results and 79,637 expected gaps to 10⁻⁷ keV. The maximum absolute difference was 2.33 × 10⁻¹⁰ keV. N ≈ Z passed 181 checks using 40 stored shell-model outputs. Rerunning the complete original manuscript pipelines requires the full projects.

Rebuild the analysis figures and guide in a disposable copy since graphic output metadata may change. The supplied [figures](figures/) are SVG, PDF and 480 dpi PNG. Use Noto Sans CJK SC, Matplotlib, pandas and fontTools. Browser checks require Playwright and Chromium. The PDF smoke test uses PyMuPDF.

```bash
python analysis/plots.py
python quickcheck/build.py
python quickcheck/test_browser.py
python docs/guide.py
python tests/proofs.py
```

For a local full-site build, use a clean copy of the exact website revision, its pinned Congo theme, and Hugo Extended 0.166. Set BUNDLE to this extracted directory and run the following in the disposable site checkout only. No command publishes content.

```bash
git apply --check "$BUNDLE/corrections/website.patch"
git apply "$BUNDLE/corrections/website.patch"
python tools/make_mass_models.py
hugo --minify --configDir sites/congo --themesDir themes --destination public --baseURL https://gezhuang0717.github.io/
python tools/CoN_PT_install.py --build-tree --root public --base-url https://gezhuang0717.github.io/
python "$BUNDLE/tests/browser.py" public
python "$BUNDLE/tests/atlas.py" public
```

Each browser script can take an optional path to Chromium after its other arguments. It serves only local files. The English desktop and 390 px Chinese mobile checks covered repeated model selection, three examples, CSV export and resetting, plus three atlas views. Peer sites had the same starting blobs or absent paths in [the comparison](corrections/peer_comparison.json). No peer-site runtime, live JYU, production cache, alternate operating system or deployment was tested.

See the [OES build record](papers/OES/illustrated/README.md) and [N ≈ Z build record](papers/NZ/validation/NZ_build.txt). Both OES vertical overflows were corrected by a 0.15 percentage point change to the width of Fig. 11 in the local English proof. Review remaining spacing and PDF bookmark warnings. All 207 illustrated manuscript pages and eight guide pages rendered. Visual review was sampled. Authors should proofread the final pagination and review unverified passages before submission.
