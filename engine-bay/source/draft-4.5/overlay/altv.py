import sys;sys.path.insert(0,'work')
from vq import *
import rcam,trimesh
def go(cam,out,box,s,pn,new=(),gain=1.6,mg=1.15,drop=('radiator','fan-','engine-fan','upper-radiator','timing-cover-x','front-panel','warning','air-duct','stock-airbox','growl','condenser-x','oil-label','electric','upper-hose','lower-radiator','cooling-fan','aux')):
    rcam.D='project/w/d3/light/';o=[]
    for m,c,n in rcam.table():
        if n.startswith(tuple(drop)):continue
        if n in new:m=pv.wrap(trimesh.load('work/n45/fine/'+n+'.stl'))
        o.append((m,c,n))
    L=list(panels(cam,'work/web/alt.png',box,s,gain,M=meshes(o),mg=mg)[:3]);lay([L[i] for i in pn],out)
if __name__=='__main__':a=sys.argv;go(a[1],a[2],tuple(map(int,a[3].split(','))),float(a[4]),list(map(int,a[5].split(','))),a[6].split(',') if len(a)>6 else ())
