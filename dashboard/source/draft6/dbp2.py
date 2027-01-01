import os,re; os.environ['ONLY']='nothing'
s=open('build_par.py').read(); i=s.index("fa, fs = frame_(p, vP"); exec(s[:i])
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
fig,a=plt.subplots(figsize=(16,8))
for g in [OP]+hP: a.plot(*g.exterior.xy,'.-',ms=3,lw=.6)
for g in hP: print(g.is_valid,len(g.exterior.coords),np.round(g.bounds))
pl=Plane(vP,(0,1,0)); a.set_aspect('equal'); fig.savefig('work/ph/dbp.png',dpi=110)

from shapely.geometry import Polygon as Po
def T(nm,poly):
    t=time.time(); pr=prism(p,poly,900,1650); c=common(pS,pr); m=main(c); print(nm,'expect~',round(poly.area*3*1.25/1e3),[round(vol(x)/1e3,1) for x in m],[BRepCheck_Analyzer(x).IsValid() for x in m],round(time.time()-t),flush=True)
print(vol(pS)/1e3,BRepCheck_Analyzer(pS).IsValid())
T('outline',OP)
for i,h in enumerate(hP): T(f'hole {i}',OP.difference(h))
for i,h in enumerate(hP): T(f'solo {i}',Po(h.exterior))
