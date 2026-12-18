"""Make editable reading copies. REVTeX PDF is the typeset reference."""
from pathlib import Path
import re,subprocess as sp,os
for lang in ['EN','ZH']:
 os.chdir(lang)
 for p in Path('.').glob('*.tex'):
  src=p.read_text();aux=p.with_suffix('.aux').read_text()
  labels=dict(re.findall(r'\\newlabel{([^}]+)}{{([^}]*)}',aux))
  refs=dict(re.findall(r'\\bibcite{([^}]+)}{{(\d+)}',aux))
  src=src.replace('\\\\\nodd--even',' odd--even').replace('\\\\\nAME2026',' AME2026')
  title=re.search(r'\\title{(.*?)}',src,re.S)[1].replace('\\\\',' ').replace('\n',' ')
  src=re.sub(r'\\(?:eqref|ref){([^}]+)}',lambda m:'('+labels[m[1]]+')' if m[0].startswith('\\eq') else labels[m[1]],src)
  src=re.sub(r'\\cite{([^}]+)}',lambda m:'['+', '.join(refs.get(k.strip(),k) for k in m[1].split(','))+']',src)
  src=re.sub(r'\\bibitem{([^}]+)}',lambda m:'\n\n['+refs.get(m[1],m[1])+'] ',src)
  src=re.sub(r'\\begin{thebibliography}{.*?}',lambda m:'\\section*{'+('References' if lang=='EN' else '参考文献')+'}',src).replace('\\end{thebibliography}','')
  src=src.replace('\\begin{abstract}','\\section*{'+('Abstract' if lang=='EN' else '摘要')+'}').replace('\\end{abstract}','')
  counters={'figure':0,'table':0}
  def caption(m):
   kind=m[1];counters[kind]+=1
   num=counters[kind]
   if kind=='table':num='I II III IV V VI VII VIII IX X XI XII XIII XIV XV XVI XVII XVIII XIX XX XXI XXII XXIII XXIV XXV'.split()[num-1]
   label={'figure':['Figure','图'],'table':['Table','表']}[kind][lang=='ZH']
   return m[0].replace('\\caption{','\n\n\\textbf{'+label+' '+str(num)+'.} {')
  src=re.sub(r'\\begin{(figure|table)\*?}.*?\\caption{',caption,src,flags=re.S)
  for tag in ['figure','figure*','table','table*','widetext']:
   src=re.sub(r'\\begin{'+re.escape(tag)+r'}(?:\[.*?\])?','\n\n',src).replace('\\end{'+tag+'}','\n\n')
  src=src.replace('\\caption{','\n\n\\noindent{')
  def pic(m):
   f=Path('figures')/(m[1].split('.')[0]+'.pdf')
   img=f.with_suffix('.png')
   if not img.exists():sp.run(['pdftocairo','-scale-to','1150','-png','-singlefile',str(f),str(f.with_suffix(''))],check=True)
   return '\n\n\\includegraphics[width=5.8in]{'+str(img)+'}\n\n'
  src=re.sub(r'\\includegraphics\[.*?\]{([^}]+)}',pic,src)
  src=re.sub(r'\\label{.*?}','',src).replace('\\nonumber','').replace('\\rm ',r'\mathrm ').replace('\\pagebreak[3]','')
  src="Department of Physics, University of Jyväskylä, P.O. Box 35, FI-40014 Jyväskylä, Finland\n\n"+("Correspondence" if lang=="EN" else "通讯作者")+" "+r"\href{mailto:zhuang.z.ge@jyu.fi}{zhuang.z.ge@jyu.fi}"+"\n\n"+src
  for ext in ['md','docx','html']:
   args=['pandoc','-f','latex','-o',str(p.with_suffix('.'+ext)),'-M','title='+title]
   if 'OES' in p.name:args+=['-M','author='+('Zhuang Ge' if lang=='EN' else '葛壮（Zhuang Ge）')]
   if ext=='html':args+=['--standalone','--embed-resources','--mathml']
   if ext=='md':args+=['-s','-t','markdown','--wrap=none']
   sp.run(args,input=src.encode(),check=True)
 os.chdir('..')
