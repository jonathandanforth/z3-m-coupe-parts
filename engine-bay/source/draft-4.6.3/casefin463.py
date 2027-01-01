import sys,os;sys.path[:0]=['project/w/s3','project/w/cad3/sheets','work']
import trimesh
from lo import lo
from headfin_mm import mm
from sdfkit import man,unman
from dec63 import closed,good
K=man(trimesh.load('work/p463/case_raw.stl'));v0=K.volume()
for n in('lower-timing-case-bolts','engine-block','oil-pan-gasket','oil-pan','oil-pan-bolts','heater-return-pipe','timing-chain-main','timing-chain-tensioner-rail','timing-chain-guide','crank-seal-front','water-pump','water-pump-nuts','crank-sensor','oil-filter-housing','filter-bracket-bolt-1','head-gasket'):
    f='work/p463/stl/%s.stl'%n
    try:t=trimesh.load(f) if os.path.exists(f) else lo(n)
    except Exception:print('none',n);continue
    c=mm(t);x=K^c;v=x.volume()
    if v>1:
        b=x.bounding_box();print(n,round(v),[round(a) for a in b])
        if n!='head-gasket':K=K-c
d=sorted(K.decompose(),key=lambda x:-x.volume());print([round(x.volume()/1e3,2) for x in d[:4]],round(v0/1e3,1));t=closed(d[0]);t.export('work/p463/case_full.stl');print(t.is_watertight,len(t.faces))
