"""One current fact check in four editable/readable formats. Run after recalculate.py."""
from pathlib import Path
import pandas as pd, subprocess as sp, re,sys,os
from docx import Document
from docx.shared import Mm,Pt,RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
import fitz
P=Path(__file__).resolve().parent
os.chdir(P)
C=pd.read_csv('citation_checks.csv')
T=pd.read_csv('filter_checks.csv')
M=pd.read_csv('closure_checks.csv')
pages=[r"""# Fact check of the current OES paper

**20 December 2026 • Parity-resolved nuclear mass filters**

The current English and Chinese sources at e5b58e2 contain 14 figures, 23 tables, 100 bibliography entries and 318 citation uses each. The verification concerns the paper in Literature. The earlier v3 report, V4.5, UQ and Submission have different scopes. Their test counts do not certify the current manuscript.

## Decision before submission

**Correct Figure 11.** Both archived captions advance the gap interval by one neutron. The current technical report corrects the interval and labels the half-integer box centres. The archived journal packages still contain the original artwork and captions.

**Keep the two mass comparisons separate.** The 2,592-mass result measures a 2026 calibration. The 146-nucleus result uses frozen 2020 coefficients. LD5 and LD9 have smaller global mass errors in different proportions than their local filter errors. The local neutron increment comparison remains inconclusive overall.

**Retain the reference limitations.** The manuscript and the claim register agree on every key and source line. Thirteen passages in ten sources still require the original text. One additional occurrence is only partially supported by its individual citation. These are separate from numerical validation.

## What was repeated

The independent replay constructs filters from mass excesses, re-estimates the two liquid-drop models, repeats the matched-chain bootstrap, and compares all 29 groups of filter results. It checks the 360 mass inputs of Fig. 14, the nine-mass contrast, alternative inputs, and the linkage from citations to the current text.

The Fig. 11 verification separately inspects the vector paths and propagates the saved AMDC blocks. Results for other covariance matrices, historical model tables, original experimental publications and reference passages retain their stated provenance. The replay does not repeat the underlying AME adjustment or establish independent prediction dates.

**Files.** The numerical record is in results.txt. The per-group data are in filter_checks.csv, closure_checks.csv and exponents.csv. The 318 entries in citation_checks.csv give the evidence scope and source URLs. The paper's own figure and table numbering is used throughout.""",
r"""# Figures 1 to 5 and Tables I to IV

## Kernel definitions and input selection

A central proton number of at least eight and non-extrapolated inputs define the filter sample. The separate mass-fit cut applies to every fitted nucleus. Treating these two masks as identical loses legitimate filter results. An evaluated mass can incorporate indirect constraints from the mass network.

For fixed proton number, use the mass excess $m_N$ in keV. The three-point indicator and its two-neutron increment are

$$\Delta^{(3)}_n(N)=\frac{(-1)^N}{2}(m_{N+1}-2m_N+m_{N-1}),\qquad R^{\mathrm{OES}}_n(N)=\Delta^{(3)}_n(N)-\Delta^{(3)}_n(N-2).$$

**Figure 1.** Subtraction cancels the shared $m_{N-1}$ coefficient. The resulting four nonzero coefficients have squared sum 2.5. Independent equal errors of 5 keV would therefore give 7.91 keV. A common mass offset cancels. This error example is analytical.

**Figure 2.** The archived 40 global scores give WS4 the largest point estimate on each of ten observables. The centred score divides the residual sum of squares by the spread around the sample mean. A negative score means predicting that mean does better. This check compares the stored scores. It does not establish pairwise significance or re-read the four raw mass-model distributions.

**Figure 3.** A mass has integer coordinates. The sum and average of adjacent residuals use a half-integer label. In particular, assigning a half-step field to an integer nuclide changes the interpretation without changing the array values. The K coordinate has an additional offset from the gap midpoint, detailed below.

**Figures 4 and 5.** The chain plots support comparisons at common measured positions. Reconstructed neutron counts are 2,379 two-neutron separation energies, 2,170 gaps, 2,356 three-point indicators and 2,151 increments. Counts differ because each observable requires a different set of masses. Agreement with the counts is a numerical control. The interpretation of individual regional features as deformation remains conditional on structural evidence.

Table IV uses synthetic input perturbations. Its response amplitudes are properties of the filters. An observed small mass error alone cannot identify the cause of a nuclear structure signal.""",
r"""# Figure 6 and Tables V to VII

## Matched windows across shell closures

The same chain contributes both the upper and lower average. The lower window starts at $M-4$ for the mirrored definition and at $M-5$ for the alternative. Both use four values. The upper window starts at $M+3$. Below, changes and simultaneous 95% intervals are in keV. The alternative column shows the original unadjusted point estimate on its own matched sample.

@CLOSURE

The fixed seed 20261218 and 100,000 chain draws reproduce the published intervals for the neutron closures. The simultaneous percentile tails use $0.025/7$ and $1-0.025/7$ for seven comparisons. The small isotone samples make the proton estimates sensitive to individual chains, particularly at $Z=28$.

**A useful falsification check.** At $N=28$ the alternative window gives 223 keV for six chains. The mirrored version gives 126 keV for seven. The simultaneous interval includes zero. A general claim of recovery at every closure would exceed the evidence. At $N=126$ the increase across the two windows survives even though the upper mean alone has a simultaneous interval of $[-36,92]$ keV.

## Figure 7 and Tables VIII to IX

There are 1,525 adjacent pairs and 1,395 overlaps with a following pair. Keeping the two parity sequences separate gives sample standard deviations of 118.365 and 156.708 keV, ratio 1.32394. The signed scale $\mathrm{sgn}(D)\sqrt{|D|}$ with $D=2(\sigma_O^2-\sigma_E^2)/3$ is 83.85 keV. This statistic does not establish a unique pairing mechanism.

For $(K,\bar A)=(E-O,(E+O)/2)$ the measured Pearson coefficient is $-0.2852$. The archived pair values give $+0.3079$ for WS4, $-0.3606$ for HFB-27, $+0.1021$ for FRDM-2012 and $-0.5122$ for BSkG4. The globally highest-scoring model therefore reverses the parity ordering. Pairwise resampling would ignore repeated increments.""",
r"""# Figures 8 to 10 and Tables X to XIII

## Odd-proton suppression and the two cores

The nine-input contrast is the neutron three-point indicator at $Z$ minus the average at $Z-1$ and $Z+1$. The two orientations share the same nine masses. Exchanging the axes changes the parity factor. The replay compared both central values and the neutron diagonal standard uncertainty for all 1,970 eligible positions with the archived contrast table.

Among 1,006 odd-$Z$ positions, 1,002 are negative. The four positive estimates are in $^{15}$F and $^{182,183,184}$Tl. These exceptions require state-specific interpretation. A sign frequency alone cannot isolate a particular interaction.

The change of contrast over two neutron numbers uses combined weights. For diagonal errors use $u_d^2=\sum_i w_i^2u_i^2$. The upper bound $u_{\max}=\sum_i |w_i|u_i$ follows from the covariance inequality. It is an upper bound on a standard deviation, not an observed standard deviation.

| Nucleus | Change (keV) | Diagonal (keV) | Upper bound (keV) |
|:---|---:|---:|---:|
| 136 Sb | 52.82 | 10.61 | 26.27 |
| 137 Sb | 115.12 | 37.38 | 67.22 |
| 212 Bi | 124.87 | 1.72 | 4.01 |
| 213 Bi | 136.19 | 5.94 | 10.13 |
| 214 Bi | 155.22 | 12.08 | 20.60 |
| 215 Bi | 104.00 | 15.45 | 28.60 |

For the second Sb point, the ratio falls from 3.08 to 1.71 if the upper bound is used. Even the least separated Bi point remains above 3.6 on this conservative scale.

## Alternative mass inputs

All 18 records in mass_sources.csv reproduce the recorded mass changes and quadrature sums using AME2026 and the archived experimental entries. The $^{204}$Pt difference is $+116.274$ keV with quadrature uncertainty 11.906 keV. Shared inputs can change a significance estimate.

Substituting only the six JYFLTRAP Ba entries gives $-170.37$, $-108.78$, $+19.42$ and $+55.90$ keV at 90.5 through 93.5. The zero crossing falls between 91.5 and 92.5. The next page uses the unmodified evaluation.""",
r"""# Figure 11 and Table XVIII

@PLATE

**Correct interval.** The residual indices at 90.5 are 90 and 91. The gap indices are 89 and 90. The six masses span 87 through 92. At fixed $Z$, the plotted quantity is

$$K(N+1/2)=\tfrac12[\delta_{2n}(N)-\delta_{2n}(N-1)].$$

All 130 coloured positions agree with the six-mass calculation within $10^{-6}$ keV. The 13 hatched positions lack complete non-extrapolated inputs. The extrema are $-494.792$ and $+508.4715$ keV. The original ticks at 500 keV in magnitude were inside the actual scale, which extends to 520 keV on each side.

**Geometry check.** Each original language version passed checks of 260 projected end faces, 130 colour fills, 20 section markers and error bars and three vertical guides. The replacement additionally passes a readback of all 130 printed integers and 11 centre ticks. The old caption would reverse 41 signs in 117 matched comparisons.

**Ba and Sm.** The first right-hand column gives $-191.626\pm8.425$ and $+280.270\pm1.505$ keV with diagonal errors. The corresponding Sm covariance uncertainty is 0.752 keV. Ba lacks complete covariance here. Combining both adjacent columns first gives a change between the gaps at 88 and 90 of $-416.518$ keV in Ba and $+13.655$ keV in Sm.""",
r"""# Figures 12 to 14 and Tables XIV to XXIII

## Model ranking and changes between evaluations

The 40 score entries span ten observables and four models. The WS4 point ranking does not survive every local test. In particular, the parity correlation has the opposite sign to the measured one. A global residual score is sensitive to the population of nuclei and to how the baseline mean is defined.

Rechecking the mass differences in Table XIX gives four dominant inputs for the nine changes above the three-unit threshold. The contributions are three each for $^{67}$Fe and $^{243}$Np, two for $^{145}$Tb and one for $^{30}$Ar. Correlation between mass evaluations precludes interpreting this screening statistic as a calibrated independent Gaussian significance.

The two strict candidates in Table XX are $^{68}$Co and $^{80}$Y. The recorded value for $^{68}$As is 1.996. Rounding to 2.00 before applying the cut would misclassify it. These rankings come from the paper's screen. The full model and assignment screen was not rerun here.

## Covariance and the local endpoint

Of 2,151 neutron increments, 425 have full covariance and 2,136 enter the liquid-drop comparison. Their intersection contains 424. The ratio of medians and the median of ratios differ. The former is 0.982 and the latter is 0.992 in the archived calculation. These estimates concern the propagated measurement uncertainty. They do not measure error in the fitted model.

The 60 endpoint changes use 360 mass inputs across 11, 17, 21 and 11 isotopic chains at 28, 50, 82 and 126. Every position, coefficient, mass, standard uncertainty, weighted sum, diagonal error and correlation-independent upper bound was rechecked. Only six endpoint rows have a stored full uncertainty.

For Sn at 82 the two triplets contain masses 129 through 131 and 133 through 135. The $^{132}$Sn mass cancels. The measured $-513.2945$ keV has diagonal uncertainty 4.0567 keV and upper bound 8.706 keV. A smaller uncertainty on $^{132}$Sn alone cannot change this endpoint result.

The historical coefficients in Table XXIII remain comparisons at fixed parameters. They were not included in the independent refit.""",
r"""# Liquid-drop calibration and transfer

**Reconstruction.** The calculation uses scaled columns and a singular-value least-squares solver at fixed exponent. Both design matrices have full column rank. The normalized condition numbers on AME2026 are 128.34 and 1,331.25. The latter cautions against interpreting an individual coefficient in isolation.

| Evaluation and selection | Count | LD5 rms (MeV) | LD9 rms (MeV) |
|:---|---:|---:|---:|
| AME2020 calibration | 2457 | 3.07847 | 2.41744 |
| AME2026 calibration | 2592 | 3.17826 | 2.44570 |
| Frozen AME2020 on added nuclei | 146 | 4.62028 | 2.91827 |

The mass tables yield 148 additions. AME2026 Part I reports 142 in prose. The existing figure audit matched 148 red markers, with no identifiable set of six exclusions. The mass fit omits $^{9}$N and $^{18}$Mg. The common four-model comparison additionally omits $^{28}$O. A table count, a model fit and four-model coverage thus answer different questions.

## Exponent sensitivity

In AME2026 the mass-minimizing exponents are 0.47024 and 0.39703 for LD5 and LD9. Ten contiguous proton-number blocks give 0.55207 and 0.42309. The AME2020 LD9 block calculation gives 0.36496. The production comparison retains 0.5 and 0.36496. In the coefficient archive these fits are called Fixed and Curvature.

## Independent paired bootstrap

The same chains were drawn for both models 20,000 times at fixed coefficients using seed 91001. Entries are LD9 minus LD5 rms errors in keV. Each interval is marginal.

| Observable | Count | Change | 95% interval |
|:---|---:|---:|---:|
| Neutron increment | 2136 | −5.33 | [−34.39, 25.12] |
| Even subset | 1057 | −40.26 | [−74.77, −11.48] |
| Odd subset | 1079 | +46.53 | [−0.73, 96.41] |
| Transverse change C | 1758 | +22.43 | [−23.80, 71.54] |

Only the even interval excludes zero. The test addresses chain composition at fixed fits. It does not correct for selecting a result across many filters or for dependence between overlapping chains."""] 
def table(head,rows):
 return '\n'.join(['| '+' | '.join(head)+' |','|'+'|'.join([':---']+['---:']*(len(head)-1))+'|']+['| '+' | '.join(map(str,row))+' |' for row in rows])
cs=[]
for (ax,m),g in M.groupby(['axis','M']):
 a,b=list(g.itertuples())
 cs.append([ax+' '+str(m),b.chains,round(b.mean),f'[{b.simultaneous_low:.0f}, {b.simultaneous_high:.0f}]',round(a.mean)])
pages[2]=pages[2].replace('@CLOSURE',table(['Closure','Chains','Mirrored','Simultaneous','Alternative'],cs))
pages.append('''# All filter groups

The counts refer to non-extrapolated mass combinations at central $Z$ of at least eight. Fit counts require all needed model masses. Errors are unweighted rms in keV. All 29 counts, all 29 fit counts and all 58 model rms values match the archived summary within $10^{-5}$ keV. The maximum absolute discrepancy is below $3\\\\times 10^{-8}$ keV.

'''+table(['Axis and filter','Count','Fit count','LD5','LD9'],[[q.axis+' / '+q.filter,q.n,q.n_fit,f'{q.LD5:.2f}',f'{q.LD9:.2f}'] for q in T.itertuples()])+'''

The total of 57,662 rows includes overlapping windows, both axes, and sign-related quantities. R and Roes have identical rms because they differ by a parity sign. CD denotes the transverse contrast and C its two-step change. End denotes the six-mass endpoint. V1 and Vpn use steps of one and two, respectively.''')
pages.append(r"""# Reference checks and remaining evidence

The English and Chinese TeX sources each contain 318 uses of 100 distinct references. Matching the citation key, bibliography position and line number against every row gives 318 of 318 matches per language. This tests identification. It cannot certify that an original publication supports a particular inference.

## Original passages still needed

"""+table(['Reference key','Ref.','Uses','English lines','Chinese lines'],[[g.key.iloc[0],n,len(g),', '.join(map(str,g.EN_line)),', '.join(map(str,g.ZH_line))] for n,g in C[C.review=='Original passage required'].groupby('ref')])+r"""

The ten references account for thirteen uses. Radon, Bollen and Fu concern instrumental examples. Rinta concerns Zr measurements. The original Cakirli and Brenner passages matter for interpreting the proton-neutron interaction. The Cakirli erratum corrects the published uncertainties by a factor of four while retaining the central values. Garvey concerns the mass relations. The two books cover the mass formula or blocking. The LDM66 entry needs the journal discussion of macroscopic and shell contributions.

An additional occurrence of Otsuka2020 at English line 43 and Chinese line 54 has partial support. The register assigns the specific silicon example to Ref. 20. Keep the two citations attached to the appropriate claims.

## Evidence boundary

The accompanying CSV records each occurrence, the original register status, evidence scope and URL. No new external full-text clearance is inferred here. The original line numbers refer to the 19 December manuscript. The one-column technical report has its own pagination.

For reproduction run recalculate.py first, then the separate Figure 11 scripts described in README.md. Repeating the original full adjustment, mass-model imports or every historical bootstrap requires the independent project packages linked there.""")
stem='factcheck_report_current_en'
md='\n\n---\n\n'.join(pages).replace('@PLATE','![Numbered half-integer cells](figures/K90.png)')
Path(stem+'.md').write_text(md)
def cv(txt,out):
 return sp.check_output(['pandoc','-f','markdown','-t',out,'--wrap=none'],input=txt.encode())
text=r'''\documentclass[a4paper,11pt]{article}
\usepackage[margin=20mm,top=21mm,bottom=20mm]{geometry}
\usepackage{fontspec,amsmath,amssymb,graphicx,booktabs,longtable,array,calc,fancyhdr,titlesec,xcolor,hyperref}
\definecolor{blueink}{HTML}{143F63}
\titleformat{\section}{\Large\bfseries\sffamily\color{blueink}}{}{0em}{}
\titleformat{\subsection}{\large\bfseries\sffamily\color{blueink}}{}{0em}{}
\pagestyle{fancy}\fancyhf{}
\fancyhead[L]{\small\sffamily Nuclear mass filters \quad Fact check}
\fancyhead[R]{\small\sffamily 20 December 2026}
\fancyfoot[C]{\thepage}
\setlength{\headheight}{14pt}
\setlength{\parskip}{5pt}\setlength{\parindent}{0pt}
\setlength{\emergencystretch}{3em}
\begin{document}
'''
tex=[]
for page in pages:
 a=cv(page,'latex').decode().replace('@PLATE',r'\begin{center}\includegraphics[width=.94\linewidth]{figures/K90.pdf}\end{center}')
 a=re.sub(r'\\(sub)?section\{',lambda m:m[0][:-1]+'*{',a)
 a=a.replace(r'\begin{longtable}',r'\begingroup\small\setlength{\parskip}{1pt}\begin{longtable}').replace(r'\end{longtable}',r'\end{longtable}\endgroup')
 tex.append(a)
Path(stem+'.tex').write_text(text+'\n\\clearpage\n'.join(tex)+'\n\\end{document}\n')
d=Document()
s=d.sections[0];s.page_width=Mm(210);s.page_height=Mm(297);s.left_margin=s.right_margin=Mm(20);s.top_margin=s.bottom_margin=Mm(19)
s.header.paragraphs[0].text='NUCLEAR MASS FILTERS      /      FACT CHECK                                       20 DECEMBER 2026'
s.header.paragraphs[0].runs[0].font.size=Pt(9)
field=OxmlElement('w:fldSimple');field.set(qn('w:instr'),'PAGE');s.footer.paragraphs[0]._p.append(field)
d.styles['Normal'].font.size=Pt(10.5);d.styles['Normal'].font.name='Cambria'
d.styles['Normal'].paragraph_format.space_after=Pt(6)
d.styles['Normal'].paragraph_format.line_spacing=1.07
import io,copy
for i,page in enumerate(pages):
 if i:d.add_page_break()
 tmp=Document(io.BytesIO(cv(page,'docx')))
 for el in tmp._element.body:
  if el.tag==qn('w:tbl'):
   d._element.body.insert(-1,copy.deepcopy(el));t=d.tables[-1];t.style='Table Grid'
   for j,row in enumerate(t.rows):
    for cell in row.cells:
     for p in cell.paragraphs:
      p.style='Normal';p.paragraph_format.space_after=Pt(1)
      for r in p.runs:r.font.size=Pt(9.5);r.bold=not j
     if not j:
      shade=OxmlElement('w:shd');shade.set(qn('w:fill'),'E2EDF5');cell._tc.get_or_add_tcPr().append(shade)
  if el.tag!=qn('w:p'):continue
  t=''.join(x.text or '' for x in el.iter(qn('w:t')))
  if t=='@PLATE':
   d.add_picture(io.BytesIO(fitz.open('figures/K90.pdf')[0].get_pixmap(matrix=fitz.Matrix(2,2)).tobytes()),width=Mm(166));continue
  q=d.add_paragraph()
  for node in el:
   if node.tag!=qn('w:pPr'):q._p.append(copy.deepcopy(node))
  st=el.find('.//'+qn('w:pStyle'))
  if st is not None and 'Heading' in st.get(qn('w:val')):
   for r in q.runs:r.font.name='Calibri';r.font.size=Pt(16 if st.get(qn('w:val'))=='Heading1' else 12);r.font.color.rgb=RGBColor(15,65,101);r.bold=True
d.save(stem+'.docx')
