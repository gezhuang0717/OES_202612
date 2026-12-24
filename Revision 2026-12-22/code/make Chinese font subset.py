"""Subset Noto Serif CJK SC (SIL Open Font License) to the characters used in OES_ZH.tex, as fonts/MassPaperSC-*.otf.
Needs fonttools and the Debian/Ubuntu package fonts-noto-cjk. Run after "4 build manuscript.py"."""
from pathlib import Path
from fontTools.ttLib import TTCollection
from fontTools import subset
D=Path(__file__).resolve().parents[1]/'manuscript/ZH';t=set((D/'OES_ZH.tex').read_text(encoding='utf8'))|set(map(chr,range(32,127)))
for w in ('Regular','Bold'):
    f=TTCollection(f'/usr/share/fonts/opentype/noto/NotoSerifCJK-{w}.ttc').fonts[2];o=subset.Options(layout_features=['*'],name_IDs=['*'],notdef_outline=True);s=subset.Subsetter(o);s.populate(unicodes=[ord(c) for c in t if ord(c)>31]);s.subset(f)
    for n in f['name'].names:
        r={1:'Mass Paper SC',2:w,3:f'MassPaperSC-{w}',4:f'Mass Paper SC {w}',6:f'MassPaperSC-{w}',16:'Mass Paper SC',17:w}.get(n.nameID)
        if r:n.string=r
    if 'CFF ' in f:f['CFF '].cff.fontNames[0]=f'MassPaperSC-{w}'
    f.save(D/f'fonts/MassPaperSC-{w}.otf');print(w,len(f.getBestCmap()))
