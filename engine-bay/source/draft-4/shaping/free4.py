"""smallest shift that lifts a part off the redrawn sheets.  free4.py part.. [go]"""
import sys,numpy as np,trimesh,manifold3d as M,glob,os,json
from ov import mk,D
S={n:mk(n)[0] for n in('front-panel','front-apron','front-apron-right')}
d0=np.array([(0,0,1),(1,0,.4),(-1,0,.4),(0,-1,.3),(0,1,.3),(1,0,1),(-1,0,1),(0,-1,1),(-1,-1,1),(1,-1,1),(-1,-1,.4),(1,-1,.4),(0,-1,0),(1,0,0),(-1,0,0)],float);d0/=np.linalg.norm(d0,axis=1)[:,None]
R={}
for n in [a for a in sys.argv[1:] if a!='go']:
    m,b=mk(n);v0=sum((m^s).volume() for s in S.values())/1e3;best=None
    for h in(0,.8,1.6,2.5,3.5,5,6.5,8,10,12):
        c=sorted((sum((m.translate(tuple(map(float,k*h)))^s).volume() for s in S.values())/1e3,tuple((k*h).round(2).tolist())) for k in d0)
        if c[0][0]<max(.06,.04*v0) or h==12:best=c[0];break
    R[n]=best[1];print(n,'overlap',round(v0,2),'->',round(best[0],3),'shift',best[1],flush=True)
if 'go' in sys.argv:
    from shift import shift
    for n,v in R.items():
        if any(v):shift(n,v)
    f='free4.json';o=json.load(open(f)) if os.path.exists(f) else {};o.update(R);json.dump(o,open(f,'w'))
