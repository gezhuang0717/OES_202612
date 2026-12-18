---
title: "The liquid drop and the structure it misses"
subtitle: "Nuclear masses  /  AME and NUBASE 2020–2026"
date: "18 December 2026   •   OES research series"
---

# Which fit should we use?

**For a smooth mass reference, use the curvature model.** Its frozen 2020 fit reduces RMS error from 4.620 to 2.918 MeV on the 146 nuclei newly covered in 2026. For a compact textbook reference, retain the five-term fit. Optimizing its pairing exponent alone changes the 2020 validation error by just 0.00026 MeV.

![The 2020 selection experiment. A shows the pooled error from ten contiguous proton-number blocks. B compares this error with predictions on new coverage. Each orange bar uses a fit to all eligible AME2020 nuclei.](figures/selection.png)

**The choice depends on the observable.** The eight-term Extended fit has a lower mean absolute error on new coverage, 2.283 versus 2.313 MeV. The 24 keV RMS advantage of adding curvature is small compared with the residual scale. No significant difference between those two models is claimed.

For the OES paper, retain both references. The improved global fit leaves larger odd-neutron residuals in the same-parity increment. A mass RMS ranking alone would conceal that result.

\newpage

# Data and physical conventions

The input tables contain ground-state atomic mass excesses. The data cut excludes estimates marked with a hash and requires both $N$ and $Z$ to be at least eight. Each edition uses its own hydrogen and neutron mass excesses. With mass excesses in keV the atomic binding proxy in MeV is

$$B=[Z\,ME({}^{1}\mathrm H)+N\,ME(n)-ME(Z,N)]/1000.$$

This convention retains atomic electron binding effects. No additional electron correction was fitted. A positive residual $B_{\mathrm{fit}}-B$ means overbinding. The predicted atomic mass excess has the opposite residual sign.

| Table | Ground states | Nonestimated | Fitted | Curvature RMS (MeV) |
|:---|---:|---:|---:|---:|
| AME20 | 3558 | 2550 | 2457 | 2.41744 |
| NUBASE20 | 3558 | 2550 | 2457 | 2.41747 |
| AME26 | 3723 | 2687 | 2592 | 2.44570 |
| NUBASE26 | 3723 | 2687 | 2592 | 2.44573 |

NUBASE ground states were identified by state index zero. Nonnumeric records marked non-existent were skipped. The two tables in each edition match in keys and estimate flags. Their maximum absolute mass-excess difference is 5 keV. They share inputs, so the four fits cross-check the tables without counting a nucleus twice in any fit.

## What changed between editions?

On the **2,446 common nuclei**, separate fits at the same exponent give 2.41921 MeV in 2020 and 2.41601 MeV in 2026. The small decrease contrasts with the increase on the full sets. The samples differ by 146 additions and 11 removals. A difference of global RMS values conflates revisions and changing coverage.

The 146-nucleus benchmark means absent or estimated in the 2020 selection and eligible in 2026. It is an edition-based test. It does not establish a first measurement date or independence of the two evaluations. The paper's separate four-model coverage restriction is absent here.

\newpage

# From five terms to nine

Write $A=N+Z$, $I=(N-Z)/A$ and $P=[(-1)^N+(-1)^Z]/2$. The five-term reference uses

$$B_5=a_v A-a_s A^{2/3}-a_c Z(Z-1)A^{-1/3}-a_a A I^2+a_p P A^{-p}.$$

The successive extensions add the following terms in order.

$$B_9-B_5=a_{ss} A^{2/3} I^2-a_W |I|+a_d Z^2/A-a_k A^{1/3}.$$

The volume and surface terms approximate saturation and missing neighbours. Coulomb repulsion reduces binding. The asymmetry cost changes with surface fraction, while the Wigner term permits a cusp at equal neutron and proton numbers. The final two basis functions allow a Coulomb correction and curvature. Their fitted coefficients can absorb other smooth effects.

| Specification | $p$ | Block RMS | New RMS | New MAE |
|:---|---:|---:|---:|---:|
| Fixed | 0.5000 | 3.3570 | 4.6203 | 3.0566 |
| LD5 | 0.4465 | 3.3568 | 4.6264 | 3.0618 |
| Z2 | 0.4470 | 3.3313 | 4.6728 | 3.1148 |
| Surface | 0.3796 | 2.9423 | 3.8052 | 2.7611 |
| Wigner | 0.5470 | 2.7907 | 3.4361 | 2.7215 |
| Extended | 0.4574 | 2.7211 | 2.9420 | 2.2827 |
| Curvature | 0.3650 | 2.6630 | 2.9183 | 2.3131 |

Errors are in MeV. Z2 replaces the Coulomb numerator in LD5 with $Z^2$. The four extensions return to $Z(Z-1)$. The primary objective is unweighted squared error per nucleus. Inverse experimental variance would give a few high-precision masses excessive influence in a model with MeV-scale discrepancies.

At fixed $p$, solve $Xb\simeq B$ by least squares. For each variable-exponent specification, scan 21 points from zero to one and refine by bounded scalar minimization. Pool the squared held-out errors across ten disjoint ranges of sorted $Z$. Select the lowest observed RMS and freeze the choice before predicting the added nuclei. The validation score used for selection can be optimistic.

\newpage

# Coefficients and uncertainty

The primary comparison holds $p=0.36495604$ fixed in the curvature fits. All entries below are in MeV. The interval is the 2.5–97.5 percentile range from 1,000 whole-isotopic-chain bootstrap fits of AME2026.

| Term | AME20 | AME26 | 2026 interval |
|:---|---:|---:|---:|
| Volume | 16.37415 | 16.36822 | 15.884 to 16.859 |
| Surface | 23.74332 | 23.73027 | 20.643 to 26.835 |
| Coulomb | 0.73994 | 0.74030 | 0.721 to 0.761 |
| Symmetry | 32.08917 | 31.87561 | 30.028 to 33.813 |
| Pairing | 6.63830 | 6.37197 | 4.925 to 7.888 |
| Surface symmetry | 58.33572 | 57.07771 | 47.639 to 66.945 |
| Wigner | 57.36575 | 55.39927 | 41.606 to 69.945 |
| Coulomb correction | 1.36459 | 1.40807 | 1.120 to 1.763 |
| Curvature | −9.67814 | −9.57103 | −14.839 to −4.327 |

The fitted $a_k$ is negative under the displayed minus sign. Its contribution increases binding. The column-normalized design condition number rises from 128 for Fixed to 1,331 for Curvature. Interpret these as effective coefficients. The bootstrap reflects chain sampling conditional on model and exponent. It omits re-selection, AMDC mass covariance and structural model uncertainty.

## Practical five-term reference

For AME2026 with $p=1/2$, the coefficients in equation order are **15.49315, 17.10059, 0.700655, 22.70636 and 12.04159 MeV**. For AME2020 they are 15.56565, 17.34069, 0.705178, 22.87917 and 12.41851 MeV.

When all parameters including $p$ minimize the full AME2026 training RMS, LD5 gives $p=0.47024$ and RMS 3.17820 MeV. Curvature gives $p=0.39703$ and 2.44563 MeV. The latter improves the frozen-exponent refit by only 0.07 keV in RMS. The free-exponent coefficients are in the separate profile table. Pair amplitudes are meaningful only with their corresponding exponents.

\newpage

# Local tests for the OES paper

![AME2026 residuals after refitting the curvature model. Each square denotes one eligible nucleus. Red indicates overbinding. Dotted lines mark neutron numbers 20, 28, 50, 82 and 126. Colour saturates at ±8 MeV.](figures/residuals.png)

For each chain evaluate the same linear differences on fitted and observed binding, then take RMS over complete stencils. Signs drop out of the RMS, so the curvature residual and its parity-aligned version have identical RMS. Parity refers to the stored neutron label.

| Observable | Even / odd counts | Fixed, even / odd | Curvature, even / odd |
|:---|---:|---:|---:|
| Three-point OES | 1156 / 1185 | 411 / 355 | 327 / 333 |
| OES increment | 1057 / 1079 | 394 / 222 | 354 / 268 |
| Two-neutron separation | 1202 / 1162 | 1348 / 1286 | 1060 / 1033 |
| Two-neutron gap | 1100 / 1055 | 1160 / 904 | 1001 / 852 |

All errors are in keV. The odd-label increment worsens by 46.5 keV even though the even-label increment improves by 40.3 keV. These are **model errors** on complete stencils, distinct from the paper's empirical spread in adjacent pairs away from closures. Overlap between neighbouring stencils prevents independent-point inference.

For a manuscript comparison, use the smooth model as a reference and plot the residuals by parity. A remaining pattern cannot uniquely identify pairing, shell effects or deformation. The present fit contains no explicit shell corrections.
