# Figure 11 fact check

**Fact-check report v3 • Update of 20 December 2026**

**Decision.** Correct the interval in both captions before submission. The computed values, box centres and scale pass. The English caption on p. 28 and Chinese caption on p. 26 of the current paper both assign the change to the following gap pair. The same error occurs in the TeX files inside both submission ZIPs at e5b58e2.

## The regression test missing from v3

The earlier D2 test verifies an algebraic identity. A layout test can verify mark placement. Neither test checks whether the caption names the two operands correctly. For future releases require the stated endpoints to agree with the endpoints in the saved cell table.

$$x=N+1/2,\qquad K(x)=[\delta_{2n}(N)-\delta_{2n}(N-1)]/2.$$

**Correct wording.** Positive $K$ indicates an increase in the two-neutron gap from $N-1$ to $N$. The dashed line at $x=90$ separates the boxes centred at 89.5 and 90.5. The first box to its right compares the gaps at 89 and 90.

## Independent tests on the current edition

**Mass calculation • pass.** Requiring six non-extrapolated masses selects 130 of 143 positions. All 130 half-differences and their six-mass sums agree with K.csv within $10^{-6}$ keV. The largest absolute discrepancy between the gap calculation and the saved value is below $2\times10^{-11}$ keV.

**Uncertainties • pass within coverage.** Recomputed all 130 diagonal uncertainties, 44 complete covariance uncertainties, 13 even-gap differences and seven complete covariance uncertainties for those differences. All agree within $10^{-6}$ keV using the archived inputs. Missing covariance elements were left unknown.

**Vector artwork • pass.** In each language, checked 260 projected end faces, 130 coloured cells, 13 missing positions, 20 section markers and error bars, and three guides. The coordinate tolerance for projected faces and section points was 0.001 PDF point. The cell-centre tolerance was $10^{-5}$ axis unit. RGB component tolerance was $10^{-6}$. The attached figure matches the Chinese PDF byte for byte.

**Caption • fail.** Where the next box is available, a literal reading reverses the central sign in 41 of 117 cases. The largest discrepancy is 790.6 keV for Pm at 89.5. These comparisons overlap and carry no independent-trial interpretation.

@@

# Visual and numerical controls

@FIG

**Candidate plate.** The ticks now identify box centres. Labels give rounded keV. Colour limits are $-520$ and $+520$ keV. All 130 central estimates fall inside the scale. Hatching denotes unavailable inputs. The plotted uncertainties in the Ba and Sm sections are diagonal standard uncertainties.

## Acceptance examples for a rebuilt submission

At $x=90.5$, Ba must show $-191.626\pm8.425$ keV and Sm $+280.270\pm1.505$ keV before rounding. At $x=91.5$ the corresponding values are $-80.0235$ and $+166.701$ keV. At $x=90$ there is no box centre. The guide must fall between the two adjacent columns.

The baseline check used the unmodified AME2026 table in LD2026/input, the K and gap tables and covariance blocks in OES3D/N90, and the English and Chinese submission archives in downloads/submission. Run audit.py, shift\_test.py and plot.py from this review directory. Keep the candidate figure and its matching caption together.

## Scope and outstanding evidence

The 17 December v3 record follows unchanged in scientific scope. Its 107 of 108 passes per evaluation and its figure checks refer to that version. This update tests Fig. 11 in the 19 December manuscript. The current citation register still lists 13 occurrences across ten references awaiting original passages. No new reference clearance or submission build is claimed here.
