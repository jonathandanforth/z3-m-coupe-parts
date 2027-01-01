"""Draft 13.9: windshield pillar trim without the jog near its lower end (one section there had been pulled in by 6 mm in a single step; now the change runs evenly along the trim)"""
import sys; sys.path.insert(0,'work/w/build'); import numpy as np
s=open('work/w/build/wraps.py').read(); s=s[:s.index("add('a_pillar_trim'")]; a="ext=(2.5,-2 if y<940 else 4)"; assert a in s
old=s; s=s.replace(a,"ext=(2.5,float(np.interp(y,[853,YJ-2],[-2,4])))")
def run(t): g={'__name__':'w'}; exec(compile(t,'w','exec'),g); return g['one'](g['ap'])
from build123d import *; from surfmesh import fmesh
o=run(old); e=import_step('work/w/c13/all/a_pillar_trim.step'); print('old drawing',o.bounding_box(),round(o.volume)); print('filed      ',e.bounding_box(),round(e.volume))
n='a_pillar_trim'; D='work/w/c13/new/'; c=run(s); c.label=n; export_step(c,D+n+'.step'); b=import_step(D+n+'.step'); m=fmesh(b,.06,.2); m.export(D+n+'.stl'); print(n,[q.is_valid for q in b.solids()],m.is_watertight,len(m.faces),round(m.volume),m.bounds.round(1).tolist())
