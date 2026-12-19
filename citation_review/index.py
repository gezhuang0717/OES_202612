"""Run after review.py from Literature/evidence/full_text. Requires openpyxl."""
import csv,collections,re
from pathlib import Path
import sys
sys.path=[p for p in sys.path if Path(p).resolve()!=Path.cwd()]
from openpyxl import Workbook,load_workbook
from openpyxl.styles import Font,PatternFill,Alignment
from openpyxl.utils import get_column_letter
d=Path('../work/Literature/evidence') if Path('../work').exists() else Path('..')
def read(p):return list(csv.DictReader(open(p,encoding='utf-8-sig')))
src=read(d/'sources.csv')
review=read('source_review.csv')
uses=read('citation_review.csv')
counts=collections.Counter(r['ref'] for r in uses)
extra={7:'https://pubmed.ncbi.nlm.nih.gov/16712152/',49:'https://journals.aps.org/prl/pdf/10.1103/PhysRevLett.95.119903',13:'https://research.chalmers.se/en/publication/553515',84:'https://doi.org/10.1007/978-3-642-61852-9'}
data={n:'https://github.com/IAEA-NDS/RIPL-4/blob/9fab0be/masses/mass-'+k+'.dat' for n,k in [(62,'ws4'),(63,'hfb27'),(64,'frdm12')]}
links=[];table=['|Ref.|Publication or resource|Links|Uses|Source review|','|---:|---|---|---:|---|']
def url(u):return u.replace('(','%28').replace(')','%29').replace(' ','%20')
for n,(s,r) in enumerate(zip(src,review,strict=True),1):
 assert s['key']==r['key'] and int(s['number'])==n and int(s['uses'])==counts[str(n)]
 u=s['primary_url']
 urls=list(dict.fromkeys(x.strip() for x in [u,s['secondary_url'],r['url'],extra.get(n,''),data.get(n,'')] if x.strip()))
 assert all(x.startswith('https://') and ' ' not in x for x in urls),urls
 a=dict(ref=n,key=s['key'],title=s['title'],uses=s['uses'],status=r['status'],primary_url=u,secondary_url=s['secondary_url'],review_url=r['url'],additional_url=extra.get(n,''),table_url=data.get(n,''),scope=r['checked_scope'] or 'Original passage required')
 links.append(a)
 md=' · '.join('['+('DOI' if 'doi.org/' in x else 'Data' if x in data.values() else 'PDF' if '.pdf' in x.lower() or '/pdf/' in x else 'Source' if x==u else 'Record '+str(i))+']('+url(x)+')' for i,x in enumerate(urls,1))
 table.append('|{}|{}|{}|{}|{}|'.format(n,s['title'].replace('|','&#124;'),md,s['uses'],r['status']))
assert len(links)==100 and len(uses)==318
openrefs=[str(a['ref']) for a in links if a['status']=='unresolved']
audit=[]
def spans(l):
 t=(d.parent/l/('OES_'+l+'.tex')).read_text()
 for m in re.finditer(r'\\cite\{([^}]+)\}',t):
  before=' '.join(t[:m.start()].split()[-90:])
  before=re.split(r'(?<=[。！？])|(?<=[.?!]) (?=[A-Z])',before)[-1]
  for k in m[1].split(','):yield k.strip(),before[-420:]+m[0]
for c,(k,en),(j,zh) in zip(uses,spans('EN'),spans('ZH'),strict=True):
 assert k==j==c['key']
 n=int(c['ref']);l=int(c['EN_line']);s=links[n-1]
 decision='Sentence review pending'
 proof=c['checked_scope']
 if str(n) in openrefs:decision='Original passage required'
 if n in (8,9,10,22,24,25,26,88,90,96,97,98) or (n,l) in [(17,39),(17,70),(17,1225),(41,112)]:
  decision='Specific source evidence checked'
 if n==41 and l==112:proof='Page 1, near-stability average. 12/sqrt(144) = 1 MeV.'
 if n==19 and l==1040:decision='Six evaluated spin/parity entries checked'
 if n in (30,91,92) and l in (1217,1232):decision='Input rows checked in numbers.csv'
 if n in (99,100):decision='Web resource'
 if n in data:proof+=' Data file matched at IAEA-NDS/RIPL-4 commit 9fab0be. This check covers the mass table only.'
 if n==13:proof='Institutional abstract only.'
 if n==84:proof='Contents identify Sec. 6.3.4 on blocking. The required text was unavailable.'
 if n in (14,15,16,17,18,19,86) and decision=='Sentence review pending':
  decision='Evaluation identified, derived result separate'
  if l==374:
   decision='AME2026 row counts checked'
   proof='3723 rows after the 36-line header, 2687 without an extrapolation marker in the mass-excess fields. This is a data-file count.'
  if (n,l) in [(18,70),(18,1225)]:
   decision='Evaluation provenance checked'
   proof='AME2026 Part II pp. 467–468 lists 2026Er.A and 2026Fe.C. The private correspondence was unavailable.'
  if l==397:decision='Covariance evidence'
 if n in (62,64,65):
  decision='Model identified, derived result separate' if l==77 else 'Input file checked, derived result separate'
  if n==65:proof+=' Local 2025-BSkG4.txt SHA-256 matches the data manifest (nucleardatapy 1.0.2). No independent upstream file comparison.'
 if n in (4,6,11,12,23,27,28,29,30,32,33,34,36,37,38,39,40,42,43,44,45,46,51,53,54,55,56,57,61,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,85,87,89,93,95) and decision=='Sentence review pending':
  decision='Related passage only, exact wording pending'
 if (n,l) in [(6,43),(11,35),(23,43),(29,45),(34,55),(36,61),(40,61),(43,64),(45,63),(46,64),(57,71),(81,81),(89,715)] or n in (67,68,72,73,74,75,76):
  decision='Specific source evidence checked'
 if (n,l)==(36,61):proof='Conclusion identifies the five-point difference as the preferred robust empirical definition in that analysis.'
 if (n,l)==(40,61):proof='Abstract gives [B(N)+B(N-2)-2B(N-1)]/2 at fixed Z, centered at N-1.'
 if (n,l)==(34,55):proof='Abstract explicitly associates the lawrencium mass measurements with the deformed N=152 gap.'
 if (n,l)==(45,63):proof='Abstract reports reproduction of the experimental trend in the Sn-132 region.'
 if (n,l)==(46,64):proof='Abstract reports weaker neutron pairing than predicted in the studied region.'
 if n==37 and l in (173,435,629):
  decision='Specific source evidence checked'
  proof='Eq. (5) gives one quarter of (1+parity) times the spacing, hence half the spacing at even N in that approximation.'
 # Judgments apply to this citation and the specific clause, not the entire paragraph.
 if n in (1,2,4,6,12,27,28,29,30,32,33,35,36,37,38,39,40,41,42,43,44,47,48,51,52,53,54,55,56,58,59,61,66,69,70,71,77,78,79,80,81,82,85,87,91,93,95) and decision in ('Sentence review pending','Related passage only, exact wording pending'):
  decision='Specific source evidence checked'
 if n in (1,2,3,4,6) and l==35:
  decision='Method in grouped citation'
  proof={3:c['checked_scope'],1:'ISOLTRAP and storage-ring sections. The MR-TOF example comes from Ref. 6.',2:'Abstract and Fig. 2 support Penning traps and storage rings for short-lived ions.',4:'JYFLTRAP and PI-ICR support the Penning-trap clause.',6:'Page 1 identifies the ISOLTRAP multi-reflection spectrometer used for calcium.'}[n]
 if n==1 and l==33:proof='Opening liquid-drop discussion covers smooth mass contributions. The local filters are the present analysis.'
 if n in (1,20,21) and l==41:
  decision='Context for shell interpretation'
  proof={1:'Fig. 2 defines the neutron and proton shell gaps from two-particle separation energies.',20:'Discussion of the N=20 gap explicitly balances promotion energy against correlation energy.',21:'Review discusses changes of single-particle gaps and correlations. The stated difference is algebra from the manuscript.'}[n]
 if n in (20,21) and l==43:
  decision='Regional evidence' if n==20 else 'Partial support'
  proof='Discussion of increased collectivity in Mg-32 and low first 2+ energy in Si-42.' if n==20 else 'The Mg-32 inversion and N=20 gap are discussed. Specific Si-42 support comes from Ref. 20.'
 if n in (1,29) and l in (438,479):proof='Two-neutron shell-gap definition. The 2-step mass coefficients follow by subtracting the separation energies. Benchmark scores are computed here.'
 if n==12:proof='Experimental section describes the MRTOF-MS measurement around Mo-84. Ref. 13 concerns argon.'
 if n==30 and l==1225:proof='Supplementary Table 3 on PDF page 26 gives Pt-204 at -18023.27(6.92) keV. The comparison to AME2026 is calculated here.'
 if n==30 and l==45:proof='The Pt and Au measurements extend the mass data below Pb. The shell-gap analysis is a use of those data.'
 if n==32:proof='Kr-98 measurement and SCCM discussion support persistence of correlations. This is a structure interpretation.'
 if n==35 and l==432:decision='Historical context';proof='Section 2.2 treats periodicity indicators. Ref. 36 explicitly treats the three orders. Their normalizations are given here.'
 if n==36 and l!=61:proof='BCS and spherical blocking are discussed in the original work. The lower bound in the manuscript assumes a fixed gap and fixed field.' if l==111 else 'Three-, four- and five-point formulas are treated explicitly. Table statistics, weight norms and noise gains are calculated here.'
 if n==37 and l not in (173,435,629):proof='Discussion around Eq. (5) separates the single-particle contribution to staggering from pairing. The sample and fit are independent of this reference.'
 if n==38:proof='Binding-energy filters for pairing and effective single-particle spacings are derived for model systems. Their separation has model assumptions.'
 if n==39:proof='Self-consistent odd-system calculations discuss pairing and additional mean-field contributions to staggering.'
 if n==40 and l==116:proof='The discussion of shell effects and centering motivates testing OES near shell closures. The level-density argument is qualitative.'
 if n==41 and l==61:proof='The isospin analysis compares data with FRLDM and HFB predictions.'
 if n==42:proof='The study compares OES with self-consistent calculations. The polarization discussion concerns static and time-odd effects.' 
 if n==43:proof='Table II separates even-Z and odd-Z groups. The discussion of Eqs. (13) and (14) treats the offset in neutron staggering.'
 if n==44:proof='The Sn, Te and Xe comparison and Figs. 4–5 discuss the N=82 drop and its Z dependence. The later shell-model work is Ref. 45.'
 if n==47 and l==932:decision='Mechanism in grouped citation';proof='Page 228 identifies the unpaired proton-neutron term. The global fit is in Ref. 43.'
 if n==48 and l in (442,480):decision='Convention and algebra checked'
 if n==51:proof='Eq. (1) uses the one-quarter normalization of the binding-energy difference. The article compares the indicator with density-functional predictions.'
 if n==52 and l==120:decision='Mechanism in grouped citation';proof='Enhanced double differences for N=Z are discussed via SU(4). The explicit Wigner cusp is in Ref. 53.'
 if n==53:proof='The Wigner cusp at N=Z is identified in the introduction. This attribution alone does not distinguish the microscopic mechanisms.'
 if n==54:proof='The abstract specifies the even-even N unequal to Z monopole result and additional isoscalar monopole and isovector pairing terms at equality.'
 if n==55:proof='The paper reports a bifurcation between even-even and odd-odd double differences near N=Z. Its pairing interpretation is model dependent.'
 if n==56:proof='The As, Se and Br measurements compare the strength on N=Z with that away from the line near A=70.'
 if n==58 and l in (280,931):decision='Convention and algebra checked';proof='First page defines the four-mass interaction. Its forward mixed difference gives the manuscript contrast by direct expansion. The nine-point identity belongs to this analysis.'
 if n==61:proof='Garvey–Kelson residuals are used to bound a possible chaotic component. The interpretation depends on the assumptions of the mass relations.'
 if n==66 and l==1521:decision='Proposed extension';proof='BSkG5 is identified as the later model. Its inclusion is a proposed test only.'
 if n in (77,78,79):decision='Experimental example plus inference';proof+=' A change of one mass shifts each linear filter by its coefficient times the mass change.'
 if n==85:decision='Convention and algebra checked';proof='Eq. (19) uses binding energies with factor (-1)^A/4. Substitution of mass excess gives C_delta,n = (-1)^(Z+1) delta_np. See identities.py.'
 if n==91 and l==1282:proof='Abstract reports a monotonic S2n decline in Ba with a steeper slope from N=93. The negative Sm gap is a separate AME2026 result.'
 if n==93:proof='Section 30 discusses the semiempirical formula, with numerical application in Table IX.'
 if n==17 and l==397:decision='Specific source evidence checked';proof='Part I after Eq. (5) identifies inverse-normal-matrix elements as variances and covariances. Part II Table B and Sec. 4 refer to additional AMDC data. Coverage is checked by mass pair.'
 if n in (62,63,64,65) and l==1108:
  decision='Calibration passage checked'
  proof={62:'WS4 results use 2353 measured masses with N,Z at least 8 in AME2012.',63:'PDF p. 3, Results and Ref. [11] identify 2353 masses and the 2012 evaluation. The paper calls the model HFB-27*.',64:'The authors distinguish adjustment to AME2003 from comparison with AME2012.',65:'The fit discussion identifies the BSkG3 protocol. The 2457-mass comparison cites Wang et al. (2021), their Ref. 39.'}[n]
 if n==63 and l!=1108:
  decision='Model identified, derived result separate' if l==77 else 'Input file checked, derived result separate'
  proof='Goriely et al., Results and Table I use HFB-27* and BSk27*. RIPL-4 uses HFB27 and cites the same PRC paper. The local table matches the IAEA blob at 9fab0be.'
 if n in (14,15,16,17,18,19,86) and decision.startswith('Evaluation identified'):
  proof={14:'AME2020 evaluation procedure.',15:'AME2020 mass excesses and extrapolation flags.',16:'NUBASE2020 ground-state entries and state properties.',17:'AME2026 adjustment and mass covariance information.',18:'AME2026 Part II Table I, atomic mass excesses and flags.',19:'NUBASE2026 ground-state and isomer entries.',86:'NUBASE2016 historical coverage and state assignments.'}[n]
  if l in (39,375,376,1584):decision='Evaluation scope checked'
  if l not in (39,375,376,1584):proof+=' The cited source supplies inputs. Numerical results at this location are calculated by the authors.'
 if str(n) in openrefs:
  decision='Original passage required'
  proof={3:'Review record for Penning traps. Independent support from Refs. 1, 2 and 4.',5:'Schottky mass measurements. Ref. 2 independently covers the storage-ring method.',7:'Abstract reports 280 eV for Ca-38. Ref. 8 independently supports keV mass precision.',13:'Institutional abstract identifies the multireflection method for Ar-48 to Ar-50.',31:'The article abstract identifies Zr-96 through Zr-104 at JYFLTRAP. Sign of the difference follows from the mass data.',49:'The abstract describes the 2003 mass survey and average proton-neutron interactions. Ref. 51 verifies the convention.',50:'Abstract describes the mass-surface survey. The abstract connects similar orbitals to stronger interactions. Quantitative limits require the article.',60:'The abstract describes two independent relations and a least-squares fit. Ref. 59 supports the independent-particle construction.',83:'Volume I bibliographic record only. Refs. 82 and 36 cover the smooth mass formula and blocking respectively.',84:'Contents identify Sec. 6.3.4 on blocking. The BCS inequality is algebra for a fixed gap.',94:'The Berkeley report cover was accessible. The journal passage on macroscopic and shell terms remains unverified.'}[n]
 assert proof.strip(), (n,l)
 if n==49:
  proof='Published erratum, first paragraph, confirms the AME2003 extraction and unchanged average interaction values. Published uncertainties were fourfold too large. Original article still required.'
  if l==119:proof+=' The per-pair convention follows independently from Ref. 51 Eq. (1).'
 if n==50 and l==119:proof='Abstract relates strong interactions to spatially similar valence orbitals. This is a qualitative interpretation. The smooth mass trend is separate.'
 if n==31:proof='Article abstract and Rinta-Antila thesis, JYU Research Report 14/2006, abstract, confirm direct Zr-96 through Zr-104 measurements. N=59 signs independently recalculated in n59.csv. Journal full text outstanding.'
 if n==83 and l==111:proof='The book passage on blocking was unavailable. Ref. 36 discusses blocking. E_k at fixed gap is at least the gap since the squared energy offset is nonnegative.'
 if n==83 and l==89:proof='Book record only. The liquid-drop terms are discussed in Refs. 1 and 82. The coefficients in this work are independently fitted.'
 if n==17 and l==1296:
  decision='Input status verified'
  proof='AME2026 I Table I, Fe-67 versus Kr-84, 20Ca08. Flag B excludes the datum. The evaluation does not identify a changed ground-state assignment as the cause.'
  c['role']='Evaluation input status'
 if n==17 and l==1392:decision='Figure and table compared';proof='Fig. 2 has 148 red data markers. Page 21 states 142. See coverage148.' 
 audit.append(dict(id=c['id'],ref=n,key=k,EN_line=l,ZH_line=c['ZH_line'],review=decision,role=c['role'],evidence_scope=proof.strip(),primary_url=s['primary_url'],review_url=s['secondary_url'] if n==49 else c['url'],table_url=data.get(n,''),candidate_pages=c['candidate_pages'],EN_excerpt=en,ZH_excerpt=zh))
wb=Workbook();wb.remove(wb.active)
for title,rows in [('reference_links',links),('claim_audit',audit),('outstanding',[x for x in audit if str(x['ref']) in openrefs])]:
 with open(title+'.csv','w',encoding='utf-8-sig',newline='') as f:w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
 ws=wb.create_sheet(title);ws.append(list(rows[0]))
 for r in rows:ws.append(list(r.values()))
 ws.freeze_panes='C2';ws.auto_filter.ref=ws.dimensions
 for cell in ws[1]:
  ws.column_dimensions[cell.column_letter].width=60 if cell.value in ('title','scope','evidence_scope','EN_excerpt','ZH_excerpt') else 14 if cell.value in ('ref','id','uses','EN_line','ZH_line') else 32
  cell.font=Font(color='FFFFFF',bold=True);cell.fill=PatternFill('solid',fgColor='183D60')
 for row in list(ws.rows)[1:]:
  ws.row_dimensions[row[0].row].height=110
  for c in row:
   if str(c.value).startswith('https://'):c.hyperlink=c.value;c.style='Hyperlink'
   c.alignment=Alignment(wrap_text=True,vertical='top')
wb.save('references.xlsx')
for ws in load_workbook('references.xlsx'):
 assert all(c.hyperlink.target==c.value for row in ws for c in row if str(c.value).startswith('https://'))
totals=collections.Counter(x['review'] for x in audit)
print(totals)
md="""# Reference links and citation checks | 参考文献与引文核查

[100 sources](reference_links.csv) · [318 citation uses](claim_audit.csv) · [Excel with hyperlinks](references.xlsx) · [Bilingual context](citation_review.csv) · [Source checks](source_review.csv)

Each citation key in a grouped citation counts once. The register pairs the English and Chinese occurrences. A paper may support only part of a sentence. Excerpts are location aids. Review status applies only to the stated evidence. Candidate pages are keyword matches in the available version. Author manuscripts and preprints may differ from the journal version.

The source register groups 29 initial passage checks, 59 contextual checks and two web resources. The occurrence register adds more specific checks where available. The original passages remain unresolved for 10 sources covering 13 occurrences. These references are """+', '.join(openrefs)+""". The link index includes records and abstracts where full texts were unavailable.

中英文稿共 100 项来源，318 处引文按引用键逐项对应。10 项来源涉及 13 处引文，尚未取得所需原文。检索页码仅用于定位。原始数据核对与论文论断核查分别记录。

[Exact identity checks](identities.txt) · [Python source](identities.py) · [IAEA HFB27 documentation](https://github.com/IAEA-NDS/RIPL-4/blob/9fab0be/masses/mass-hfb27.readme)

An input-table check verifies provenance. A source may supply only a method, a nuclide assignment or a measurement. A grouped citation can have distinct roles. Two publications in a group need not independently establish the full sentence.

## December 19 submission audit

The AME2026 authors report 142 newly determined masses. A separate comparison of the two mass tables finds 140 previously extrapolated and eight previously absent entries. The N,Z ≥ 8 fit excludes 9N and 18Mg. BSkG4 does not cover 28O. These three exclusions explain the 148 → 146 → 145 selections. All 148 additions match Fig. 2, with no exceptions in either direction. The reason for the text count of 142 is unknown. Run `python Literature/evidence/coverage.py` from the project root.

The LD9 AM26 Curvature row in UQ/data/history.csv gives 2.4456974617 MeV with bootstrap standard error 0.1249333399108745 MeV. The abstract and Table XXIII now use identical three-decimal precision. AME2026 Part I Table I flags the Fe-67 versus Kr-84 datum B. The evaluated ground-state spin and parity remain tentative in both editions.

## Follow-up on the 13 occurrences

[Outstanding occurrences](outstanding.csv) · [Ref. 49 erratum](https://doi.org/10.1103/PhysRevLett.95.119903) · [AME2026 calculation](n59.csv) · [Reproduction script](n59.py)

The erratum confirms extraction from the 2003 mass table. Its correction divides the plotted uncertainties by four and leaves the central values unchanged. No plotted uncertainty from that paper enters this study. For a four-pair difference divided by four, its variance scales by 1/16, including cross terms. The per-pair standard uncertainty is one half the common input uncertainty for four independent equal-precision masses. These two scaling statements refer to different denominators.

The Rinta-Antila thesis abstract independently confirms the measured zirconium range. At N = 59, the unrounded AME2026 mass excesses give −864(23), +115(9) and +641(2) keV for Zr, Mo and Ru, respectively. Parentheses denote standard uncertainties under diagonal propagation. The CSV uses keV throughout. These are current recalculations, independent of the historical article.

文献 49 的勘误明确指出，原图中的不确定度为正确值的四倍，中心值不变。本文未采用该图的不确定度。文献 31 的测量范围另由作者的学位论文摘要佐证。上述十篇文献的原文核查仍未完成。

## Changes checked against original sources

The review recovered Refs. 2, 3, 35, 47, 48, 52, 58, 59 and 63 and replaced the partial text for Ref. 1 with the complete review. Ref. 48, Eq. (6), is a four-pair difference with midpoint coordinates. The manuscript uses the per-pair convention in Ref. 51, Eq. (1). Ref. 58 defines the unit-step interaction. Ref. 85, Eq. (19), supplies the nine-point convention. The coefficient identities were tested on the full joint basis for all four parity classes.

Ref. 91 reports a steeper decline of the Ba two-neutron separation energy from N = 93. The negative gap at N = 89 concerns Sm in the present analysis. The AME2026 covariance statement now specifies the required mass-pair coverage.

The source registers are keyed to this revision. After changing TeX, recheck line-specific judgments. To rerun from the complete archive, restore the 597 project files to a directory named work next to citation_review before running the scripts.

## Evidence by occurrence

"""+'\n'.join('- '+k+' — '+str(v) for k,v in totals.items())+"""

[Figure 10](numbers.csv) includes 18 mass excesses and standard uncertainties matched to GSI Supplementary Table 3, JYFLTRAP Table I and TITAN Table I. [Numerical anchors](anchors.txt) include AME2026 revision counts and evaluator codes. The private correspondence itself was unavailable.

The HFB-27 input table matches the IAEA repository. The original paper designates the model HFB-27* while the RIPL-4 documentation uses HFB27. The WS4, HFB-27 and FRDM(2012) Git blob identifiers are respectively `5968a64b0b7f858ac254c792e3e540d1556b6d05`, `8051750c62c3bee4f06007f162d9f8f6375a4489` and `368e2eef06110fe57a61f36ace2b0dc6145e09a8`. Model scores and intervals are calculations of this study.

Run `python index.py` in Literature/evidence/full_text with openpyxl to regenerate the links and audit from the saved CSVs and TeX. Repeating the original text searches requires legally obtained numbered text extractions for review.py and numbers.py. Full papers are excluded.

## All 100 references

"""+'\n'.join(table)+'\n'
Path('README.md').write_text(md)
