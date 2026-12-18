"""Rebuild SC subsets after editing. Set NOTO_DIR to the Noto CJK collection directory."""
from pathlib import Path
import os
from fontTools import subset
from fontTools.ttLib import TTFont
src=Path('OES_ZH.tex').read_text()+'年月日中文图表附录参考文献奇偶质量差'
for style in ['Regular','Bold']:
 base=Path(os.environ.get('NOTO_DIR','/usr/share/fonts/opentype/noto'))
 f=TTFont(base/f'NotoSerifCJK-{style}.ttc',fontNumber=2)
 assert 'SC' in f['name'].getDebugName(1)
 opt=subset.Options();opt.name_IDs=['*'];opt.name_languages=['*']
 ss=subset.Subsetter(options=opt);ss.populate(text=src);ss.subset(f)
 family='Mass Paper SC'
 ps='MassPaperSC-'+style
 for n in f['name'].names:
  v={1:family,2:style,3:ps,4:family+' '+style,6:ps,16:family,17:style}.get(n.nameID)
  if v:n.string=v.encode(n.getEncoding())
 cff=f['CFF '].cff;top=cff.topDictIndex[0];top.FamilyName=family;top.FullName=family+' '+style;cff.fontNames=[ps]
 f.save('fonts/'+ps+'.otf')
