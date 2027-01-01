import sys,trimesh;sys.path.insert(0,'project/w/cad3/sheets')
from sdfkit import decimate
import inspect
print(inspect.signature(decimate))
for n in sys.argv[1:]:
    f='work/n45/'+n+'.stl';m=trimesh.load(f)
    if len(m.faces)>=19900:d=decimate(m,19000);d.export(f);d=trimesh.load(f);print(n,len(m.faces),len(d.faces),d.is_watertight,round(d.volume/m.volume,4))
