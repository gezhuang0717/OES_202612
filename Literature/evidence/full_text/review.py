"""Generate page locators from numbered full-text extractions (pdftotext -layout).
These are candidate pages, distinct from explicit numerical checks in numbers.py."""
import csv,re,hashlib,collections
from pathlib import Path
src=Path('../work/Literature/evidence') if Path('../work').exists() else Path('..')
S=list(csv.DictReader(open(src/'sources.csv')))
claims=list(csv.DictReader(open(src/'claims.csv')))
anchors="""4 JYFLTRAP
6 52Ca
8 -64656.69(95)
9 364.73(19)
11 dripline
12 ZrNb
14 least-squares
15 mass excess
16 isomer
17 142 nuclides
18 2026Er.A
19 isomer
20 magic numbers
21 shell evolution
22 about 3 MeV
23 N=32
24 peaks at 52Ca
25 weak shell
26 minimum at Z=32
27 131Cd
28 131Cd
29 132Cd
30 -18023.27
32 98Kr
33 deformation
34 lawrencium
36 blocking
37 single-particle
38 single-particle
39 odd-even
40 three-point
41 isospin
42 odd-even
43 Table II
44 staggering
45 staggering
46 pairing
51 (1)
53 Wigner
54 pairing
55 bifurcation
56 69As
57 anomalously high
61 chaos
62 2353
64 AME2003
65 fitting protocol
66 BSkG5
67 accuracy
68 predictions
69 separation energies
70 model averaging
71 drip line
72 radial basis
73 neural network
74 machine learning
75 machine learning
76 principal component
78 ground state
79 isomer
80 quadrupole
81 increase in two-neutron
82 Kernmassen
85 (19)
86 isomer
87 bootstrap
89 shape-staggering
90 -54379(68)
91 -64886.4(13)
92 -43406(21)
93 SEMIEMPIRICAL FORMULAE
95 surface
98 15.7827"""
A=dict(x.split(' ',1) for x in anchors.splitlines())
special={1:'Review sections on Experimental Storage Ring and ISOLTRAP. Partial text only.',10:'Proton separation energy for As-65 is -90(85) keV in the accepted manuscript.',77:'PI-ICR spectra resolve the ground state and isomer. The effect on local differences is a deduction from the filters.',96:'Liquid-drop slide gives all five coefficients including 11.18 MeV for pairing.',97:'Page 1 gives the five coefficients and pairing prescription.',99:'Repository identified. Exact mass-file version requires separate provenance.',100:'Chart page and author identified. The URL was checked in the manuscripts.'}
checks={8:'Table I, Ag-95, Ag-96, Ag-96m and Ag-97 mass-excess uncertainties 1.4, 0.95, 1.5 and 1.4 keV.',9:'Dy-159 electron capture Q value 364.73(19) keV is a difference.',17:'Page 21 reports 142 and 1442. Fig. 2 contains 148 new-mass data markers, all matched. The Zr-80 input is 26Er.A and Pt-204 has input 26Fe.C.',18:'Reference register pp. 467–468 lists 2026Er.A and 2026Fe.C as private communications. Tabulated excess digits are checked separately in the machine-readable AME file.',22:'Reported drop in the K separation energy about 3 MeV.',24:'Page 4 places the isotonic maximum at Ca-52.',25:'Weak shell effect at N=32 in Ti.',26:'Minimum reported at Z=32.',30:'Supplementary Table 3. Five mass excesses and uncertainties matched.',62:'2353 measured masses, N and Z at least 8, AME2012.',90:'Table I, Sb-137 and Sb-138, -60037(20) and -54379(68) keV.',91:'Table I. Six Ba mass excesses and uncertainties matched.',92:'Table I. Seven Cs and Ba mass excesses and uncertainties matched.',98:'Equation (7), p. 2. Shell term omitted by the present analysis.'}
links={1:'https://harvest.aps.org/v2/journals/articles/10.1103/RevModPhys.75.1021/fulltext',10:'https://link.aps.org/accepted/10.1103/PhysRevLett.106.112501',77:'https://par.nsf.gov/servlets/purl/10274521'}
special[88]='Section on Z near 82 and Fig. 9 discuss shape coexistence in neutron-deficient Hg and Pb. The OES interpretation is a hypothesis of the present study.'
links[88]='https://eclass.uoa.gr/modules/document/file.php/PHYS221/%CE%94%CE%B9%CE%B1%CE%BB%CE%AD%CE%BE%CE%B5%CE%B9%CF%82-%CE%98%CE%9C/heyde2011.pdf'
special[99]='WS4, HFB-27 and FRDM(2012) mass tables matched the IAEA-NDS/RIPL-4 blobs at 9fab0be.'
# Original copies
A.update({'1': 'ISOLTRAP', '2': 'short-lived', '35': 'indicators', '47': 'odd Z', '48': '(6)', '52': 'Wigner', '58': 'δV1n−1p', '59': 'independent-par', '63': 'foregoing model'})
checks.update({1: 'Liquid-drop terms in the introduction, Fig. 2 and adjacent neutron and proton shell-gap definitions, and the ISOLTRAP and storage-ring sections.', 2: 'Abstract and Fig. 2 cover short-lived ion measurements in storage rings and Penning traps.', 35: 'Section 2.2 develops indicators of periodicities. The explicit three-, four- and five-point formulas are supported by Ref. 36.', 47: 'Printed p. 228 discusses the extra interaction of the unpaired proton and neutron at odd Z. The regional size of the reduction is a separate calculation.', 48: 'Eq. (6) at midpoint (Z-1,N-1) equals four times the present per-pair value at (Z,N). Compare Ref. 51, Eq. (1).', 52: 'The abstract and opening analysis discuss the enhanced even-even N=Z double differences in terms of SU(4). Ref. 53 addresses the Wigner energy.', 58: 'Page 1 defines the unit-step interaction with the same mass sign and discusses staggering and Garvey–Kelson residuals. The nine-point identity is derived here.', 59: 'Printed p. 197 starts the independent-particle derivation of the local mass relation. The later mass table remains a separate source.', 63: 'Results, Table I and Ref. [11] identify HFB-27*, BSk27* and 2353 masses from AME2012. The RIPL-4 HFB27 readme cites this paper.'})
special.pop(1,None)
special[3]='PDF pp. 4–5 (printed pp. 48–49), including Sec. 2.2.1, describe online Penning traps and TOF-ICR for short-lived nuclides.'
links[3]='https://www.annualreviews.org/content/journals/10.1146/annurev-nucl-102711-094939?crawler=true&mimetype=application%2Fpdf'
def norm(x):return re.sub(r'[\s−–-]','',x.casefold())
context={int(line.split()[0]):line.strip().split(' ',1)[1] for line in Path('notes').read_text().splitlines()}
rows={}
for r in S:
 n=int(r['number']);p=Path(str(n)+'.txt');a=A.get(str(n),'');pages=[];url=links.get(n,r['primary_url']);status='unresolved';note=special.get(n,checks.get(n,''));digest=''
 if p.exists():
  url=p.with_suffix('.url').read_text().strip();digest=hashlib.sha256(p.read_bytes()).hexdigest()
  pages=[i for i,t in enumerate(p.read_text().split('\f'),1) if a and norm(a) in norm(t)]
  status='passage checked' if n in checks else 'text located; review pending'
 elif n in special:status='web resource' if n in (99,100) else 'passage checked'
 if n in context and pages:status='context checked';note=context[n]
 if n==3:pages=[4,5];a="short-lived"
 rows[str(n)]=[n,r['key'],r['uses'],status,note,url,a,' '.join(map(str,pages[:8])),digest]
 if p.exists() and not pages:print(n,a)
def write(name,head,body):
 with open(name+'.csv','w',encoding='utf-8-sig',newline='') as f:w=csv.writer(f);w.writerow(head);w.writerows(body)
write('source_review','ref key uses status checked_scope url search_anchor first_matching_PDF_pages text_sha256'.split(),rows.values())
uses=[]
for i,c in enumerate(claims,1):
 n=c['number'];r=rows[n];line=int(c['EN_line']);s=(src.parent/'EN/OES_EN.tex').read_text().splitlines()[line-1]
 role='source for derived results' if r[0] in (14,15,16,17,18,19,62,63,64,65,86) and line>300 else 'literature claim'
 uses.append([i,n,c['key'],line,c['ZH_line'],role,r[3],r[4],r[5],r[7],c['EN_context'],c['ZH_context']])
assert len(uses)==318 and len(rows)==100
write('citation_review','id ref key EN_line ZH_line role source_status checked_scope url candidate_pages EN_context ZH_context'.split(),uses)
print(collections.Counter(r[3] for r in rows.values()),collections.Counter(r[6] for r in uses))
