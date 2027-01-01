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

from shapely.geometry import Polygon as Po
def area(sh,poly): return 0
b=main(common(pS,prism(p,OP,900,1650))); print([vol(x)/1e3 for x in b]); b=b[0]; m=BRepMesh_IncrementalMesh(b,.3,False,.2,True); w=StlAPI_Writer(); w.Write(b,'dbp0.stl')
for i,h in enumerate(hP):
    for z in(0,.005,.02):
        t=time.time(); solo=vol(main(common(pS,prism(p,h,900,1650)))[0]); r=main(bop(BRepAlgoAPI_Cut,[b],prism(p,h,900,1650),z)); print(i,z,'want',round((vol(b)-solo)/1e3,1),'got',[round(vol(x)/1e3,1) for x in r],round(time.time()-t),flush=True)
        if abs(vol(r[0])-vol(b)+solo)<600: b=r[0]; break
import trimesh; print('mesh of outline',trimesh.load('dbp0.stl').volume)
