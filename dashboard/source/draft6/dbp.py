import os,re; os.environ['ONLY']='nothing'
s=open('build_par.py').read(); i=s.index("fa, fs = frame_(p, vP"); exec(s[:i])
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
fig,a=plt.subplots(figsize=(16,8))
for g in [OP]+hP: a.plot(*g.exterior.xy,'.-',ms=3,lw=.6)
for g in hP: print(g.is_valid,len(g.exterior.coords),np.round(g.bounds))
pl=Plane(vP,(0,1,0)); a.set_aspect('equal'); fig.savefig('work/ph/dbp.png',dpi=110)
fa,fs=frame_(p,vP,(-36,74)); print('frame',[round(vol(x)) for x in fa+fs],[BRepCheck_Analyzer(x).IsValid() for x in fa+fs])
t=time.time(); H=unary_union(hP); print('holes',H.geom_type,len(getattr(H,'geoms',[1])))
pr=prism(p,OP.difference(H),900,1650); print('prism',time.time()-t,[round(vol(x)) for x in pr],[BRepCheck_Analyzer(x).IsValid() for x in pr],flush=True)
c=common(pS,pr); print('common',time.time()-t,[round(vol(x)) for x in main(c)],flush=True)
BRepTools.Write_s(main(c)[0],'pbase.brep')
for K,L in((BRepAlgoAPI_Fuse,fa),(BRepAlgoAPI_Cut,fs)):
    for x in L:
        r=main(bop(K,[main(c)[0]],[x])); print(K.__name__,round(time.time()-t),[round(vol(y)) for y in r],flush=True)
