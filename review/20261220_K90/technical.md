# Which interval does a box represent?

**Private technical report v3 • Update of 20 December 2026**

Figure 11 of the current paper assigns the correct numerical values to the plotted boxes. Both captions advance the gap interval by one neutron. At $x=90.5$ the plotted change runs from 89 to 90. The change from 90 to 91 belongs at $x=91.5$. Keep the filter definition and correct the captions. Moving the data would break the connection to the other figures.

## Two midpoints arise from the same calculation

At fixed $Z$, let $m_j$ be the mass excess in keV and $S_j$ the two-neutron separation energy. The neutron rest-mass contribution is constant along the chain and cancels in the difference. Define $g_j$ as the empirical two-neutron shell gap. Then

$$S_j=m_{j-2}-m_j+\mathrm{const.},\qquad g_j=S_j-S_{j+2}=m_{j-2}-2m_j+m_{j+2}.$$

The paper labels the sum of residuals at $N$ and $N+1$ by their midpoint $x$. Substitution of $R_j=S_j-(S_{j-1}+S_{j+1})/2$ gives

$$2K(x)=2(R_N+R_{N+1})=S_N+S_{N+1}-S_{N-1}-S_{N+2}=g_N-g_{N-1}.$$

The two gaps are centred at $N-1$ and $N$. Their midpoint is $N-1/2=x-1$, also the midpoint of the six input masses from $N-3$ through $N+2$. For the box at 90.5, the residual indices are 90 and 91, the gap indices are 89 and 90, and the masses run from 87 through 92. A comparison with spectroscopy must specify which coordinate it uses.

## A sign check in barium

For Ba, $g_{89}=800.913$ and $g_{90}=417.661$ keV. Half their difference is $-191.626$ keV. The gap decreases but stays positive. At the next box the difference is $(257.614-417.661)/2=-80.0235$ keV. Following the old caption there would give $(333.753-257.614)/2=+38.0695$ keV, reversing the sign.

These are the original AME2026 inputs. The JYFLTRAP substitutions discussed in Fig. 10 answer a different question. In particular, the substituted result of about $-170$ keV at 90.5 must be kept separate.

@@

# Reading the corrected plate

@FIG

**Figure 11, proposed replacement.** Local changes of the two-neutron gap in 13 chains from Xe to Dy. The columns in (a) and cells in (b) show $K$ on one linear colour scale. Numbers in (b) give keV rounded to the nearest integer. Hatching marks the 13 incomplete mass sets. Outlines select Ba and Sm for (c) and (d), where the error bars use diagonal mass variances. Dashed lines at $x=90$ mark the boundary between 89.5 and 90.5.

## How large is the indexing error?

With the same 11 columns and 13 chains, 117 cells have a neighbour to the right. Reading the old caption literally substitutes that neighbour for the intended value. This reverses 41 central signs. The largest absolute change is 790.6 keV in Pm at 89.5, from $-304.3795$ to $+486.2205$ keV. The comparisons share masses, so the count is descriptive.

The values run from $-494.792$ keV in Pm at 88.5 to $+508.4715$ keV in Eu at 90.5. The old colour bar stopped labelling ticks at 500 keV in magnitude, although its endpoints were $\pm520$ keV. The new plate labels the endpoints and centres. The original signed heights and colours are retained.

@@

# What the sign change establishes

At 90.5 all six central estimates from Xe through Pr are negative and all seven from Nd through Dy are positive. Pr gives $-46.945\pm22.336$ keV using diagonal uncertainties. The central sign pattern alone cannot locate a sharp boundary in nuclear structure.

## Two adjacent boxes share a gap

For Sm, the successive gaps at 88, 89 and 90 are $4.761$, $-542.124$ and $18.416$ keV. The minimum at 89 produces $K(89.5)=-273.4425$ and $K(90.5)=+280.270$ keV. Adding the two boxes eliminates the common gap. In keV,

$$D=g_{90}-g_{88}=2[K(89.5)+K(90.5)]=-m_{86}+3m_{88}-3m_{90}+m_{92}.$$

For Sm this gives $+13.655\pm3.869$ keV with diagonal variances, or $\pm1.740$ keV with the archived covariance block. The recovered gap is close to its starting value on the scale of the 547 keV excursion, yet the difference from zero is resolved under either error model. For Ba, $D=-416.518\pm18.883$ keV with diagonal errors. The contrast is physical even though the indexing issue is purely descriptive.

## Propagation and coverage

In increasing neutron order the mass coefficients for one box are $w=(-1,1,2,-2,-1,1)/2$. For a mass covariance matrix $C$, use $u^2=w^\mathsf{T}Cw$. The diagonal approximation replaces this expression by $\sum_i w_i^2 u_i^2$. Adjacent boxes reuse masses even in that approximation. Use the four coefficients of $D$ before propagation.

The archived blocks support 44 of 130 individual boxes and seven of 13 even-gap differences. For Sm the uncertainties at 89.5 and 90.5 change from 1.511 and 1.505 to 0.452 and 0.752 keV. For Ba at 90.5 only the diagonal estimate of 8.425 keV is quoted. A blank covariance entry indicates incomplete coverage.

## Scope of the update

The reference is OES\_202612 at commit e5b58e2, English p. 28 and Chinese p. 26. The files centres.csv and shift\_test.csv give the cell and neighbour checks. The accompanying fact check records the tests on both PDFs and submission archives. The extended report of 17 December follows with its own numbering and original results. Its figure numbers and validation totals apply to that earlier manuscript.
