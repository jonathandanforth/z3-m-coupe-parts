import sys;sys.path[:0]=['project/w/cad3','project/w/cad3/sheets','project/w/s2']
import trimesh,p3_zu,cadquery as cq
from p3_zu import *
s=open('project/w/cad3/p3_zu.py').read();i=s.index("@part('ac-hose-condenser'");i=s.index('def _():',i);j=s.find('\n@part',i);j=len(s) if j<0 else j;s=s[i:j].replace('def _():','def hose():',1)
o='(-314,-446,330),(-314,-439.5,560),(-314,-439.5,640),(-274,-439.5,640)';assert o in s
s=s.replace(o,'(-316,-487,318),(-314,-487,500),(-314,-452,600),(-306,-439.5,640),(-274,-439.5,640)');g=vars(p3_zu).copy();exec(s,g);w=g['hose']();v=w.val();print(v.isValid(),round(v.Volume()/1e3,1))
cq.exporters.export(w,'work/n45/step/ac-hose-condenser.step');cq.exporters.export(w,'work/ahc.stl',tolerance=.05,angularTolerance=.12)
from sdfkit import save
save(trimesh.load('work/ahc.stl'),'ac-hose-condenser',12000)
