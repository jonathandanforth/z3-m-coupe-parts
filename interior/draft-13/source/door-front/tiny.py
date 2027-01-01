"""Draft 13.7: small parts on the back of the panel follow its new back: studs and glue dots move straight out by the change, the front clip bracket's feet are trimmed to the shell."""
import sys; sys.path[1:1]=['work/w/build']
from build123d import *; import numpy as np, trimesh, doorstretch as S; from surfmesh import fmesh; from scipy.sparse.csgraph import connected_components as cc; from scipy.sparse import coo_matrix
A='work/w/c13/'; old=trimesh.load(A+'out136/door_panel_main.stl'); new=trimesh.load(A+'new/door_panel_main.stl')
def back(m,P):
    o=np.c_[np.full(len(P),760.),P]; l,i,_=m.ray.intersects_location(o,np.tile([-1.,0,0],(len(P),1)),multiple_hits=False); r=np.full(len(P),np.nan); r[i]=l[:,0]; return r
which=sys.argv[1]
if which in('door_panel_studs','door_panel_dots'):
    s=import_step(A+f'all/{which}.step'); L=s.solids(); c=np.array([tuple(q.center()) for q in L]); pick=c[:,1]<1292
    of=np.array([(0,0),(3,0),(-3,0),(0,3),(0,-3)]); d=np.nanmedian([back(new,c[:,1:]+o)-back(old,c[:,1:]+o) for o in of],axis=0); d=np.where(np.isfinite(d)&pick&(np.abs(d)>.08),d,0); print(which,len(L),'moved',int((d!=0).sum()),'by',d.min().round(2),'to',d.max().round(2))
    Q=[Pos(float(x),0,0)*q for q,x in zip(L,d)]; C=Compound(children=Q); C.label=which; export_step(C,A+f'new/{which}.step')
    m=trimesh.load(A+f'all/{which}.stl'); e=m.edges_unique; k,l=cc(coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),shape=(len(m.vertices),)*2),directed=False); v=np.array(m.vertices); ce=np.array([(v[l==j].min(0)+v[l==j].max(0))/2 for j in range(k)]); n=np.linalg.norm(c[None,:,1:]-ce[:,None,1:],axis=2).argmin(1); print('pieces',k,'farthest match',np.linalg.norm(c[n,1:]-ce[:,1:],axis=1).max().round(2)); v[:,0]+=d[n][l]; g=trimesh.Trimesh(v,m.faces,process=False); print(g.is_watertight); g.export(A+f'new/{which}.stl')
else:
    from doorbase import *; from slab import slab; A='work/w/c13/'
    L=import_step(A+'all/door_clip_brackets.step').solids(); cut=CAR(slab(np.full_like(F.Y,600.),F.MAIN+3.3,YS,ZS)&bx(590,700,895,1000,372,640)).transform_geometry(S.M); R=[]; print('cutter',cut.is_valid,cut.bounding_box())
    for q in L:
        b=q.bounding_box()
        if b.max.Y<1000: r=max((q-cut).solids(),key=lambda t:t.volume); print('bracket at',q.center(),r.is_valid,round(q.volume),'->',round(r.volume)); q=r
        R.append(q)
    C=Compound(children=R); C.label='door_clip_brackets'; export_step(C,A+'new/door_clip_brackets.step')
    for t,a in((.06,.25),(.08,.3),(.1,.3),(.05,.2)):
        g=fmesh(import_step(A+'new/door_clip_brackets.step'),t,a)
        if g.is_watertight: break
    print(g.is_watertight,len(g.faces)); g.export(A+'new/door_clip_brackets.stl')
