"""Audit printed numeric tokens, separating A labels of nuclides from numeric results."""
import collections,re
from pathlib import Path
C=collections.Counter
def scan(lang):
 x=(Path(__file__).parent/'preview'/('NZ_'+lang+'.tex')).read_text(encoding='utf-8')
 x=x[x.index('\\begin{abstract}'):].replace('\\leq','<').replace('\\geq','>')
 x=re.sub(r'(?s)\\begin\{thebibliography\}.*?\\end\{thebibliography\}|\\(?:includegraphics|date|documentclass|set\w+|renewcommand|cite|ref|eqref|label)(?:\[[^]]*\])?\{[^}]*\}(?:\{[^}]*\})?','',x)
 count=lambda text:C(re.findall(r'(?<![\w.])-?\d+(?:\.\d+)?',text))
 label=r'\$\^\{(\d+)\}\$([A-Z][a-z]?)'
 return count(x),C(re.findall(label,x)),count(re.sub(label,'',x))
en,zh=scan('EN'),scan('ZH')
for name,a,b in zip(['all numeric tokens','isotope labels (A,element)','tokens with isotope labels removed'],en,zh):
 print(name,'EN count',sum(a.values()),'ZH count',sum(b.values()),'EN extra',dict(a-b),'ZH extra',dict(b-a))
