import copy
import hashlib
import json
from pathlib import Path
import pytest
from tools import make_mass_models as m

ROOT = Path(__file__).resolve().parents[1]

@pytest.mark.parametrize('key', ['hfb17','hfb24'])
def test_provenance_tripwires(key,tmp_path):
    p=ROOT/f'tools/data/massmodels/{key}.txt'
    info=json.loads(p.with_name(key+'-source.json').read_text())
    rows=m.read_model(p)
    m.verify_hfb(key,p,rows,info)
    for field in ('doi','raw_sha256','normalized_sha256','url','name','ref','rows','uncertainty'):
        bad=copy.deepcopy(info)
        bad[field]='invalid'
        with pytest.raises(ValueError):
            m.verify_hfb(key,p,rows,bad)
    other='hfb24' if key=='hfb17' else 'hfb17'
    wrong=p.with_name(other+'.txt')
    with pytest.raises(ValueError):
        m.verify_hfb(key,wrong,m.read_model(wrong),dict(info,normalized_sha256=hashlib.sha256(wrong.read_bytes()).hexdigest()))
    with pytest.raises(ValueError):
        m.verify_hfb(key,p,rows[1:],info)

def test_named_nuclei_and_blank():
    def model(key):
        d=json.loads((ROOT/f'static/data/massmodels/{key}.json').read_text())
        assert d['uncertainty'] is None
        return {(z,n):v for z,n,v,b in d['rows']}
    a,b=model('hfb17'),model('hfb24')
    assert len(a)==8388 and len(b)==8392
    assert (105,150) not in a and (105,150) in b
    assert a[8,8]==-2270 and b[8,8]==-2750 and a[50,82]==-76910
    assert a[110,250]==pytest.approx(563090) and b[110,250]==pytest.approx(563450)
    assert a.keys()-b.keys()=={(81,191)}
    assert b.keys()-a.keys()=={(28,n) for n in range(71,75)}|{(105,150)}
