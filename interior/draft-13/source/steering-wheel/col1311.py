"""Draft 13.11: steering column square to the wheel's new place; covers, stalks and lock moved to where two open-door photos show them. Old interior axes."""
import sys; sys.path.insert(0,'work/w/build')
import io,contextlib,os
with contextlib.redirect_stdout(io.StringIO()):
    from base import *; from controls import c0,c1
from surfmesh import fmesh
B0=(Align.CENTER,Align.CENTER,Align.MIN); ALL='work/w/c13/all/'; N='work/w/b1311/new/'
LEAN,YAW=20.3,3.0; W0=(351.8,1286.5,777.6)
def WL(le=LEAN,ya=YAW,c=W0): l,y=math.radians(le),math.radians(ya); return Plane(origin=c,x_dir=(-math.cos(y),math.sin(y),0),z_dir=(math.sin(y)*math.cos(l),math.cos(y)*math.cos(l),math.sin(l))).location
K=Plane(origin=tuple(c0),x_dir=(-1,0,0),z_dir=tuple((c1-c0).normalized())).location; K2=WL()*Pos(0,0,-286)
DX,DY,DZ,RO=4.,8.,-10.,-.8
MA=K2*Pos(DX,DY,DZ)*Rot(0,0,RO)*K.inverse(); MB=lambda dz=DZ:K2*Pos(0,0,dz)*K.inverse()
val=lambda s:s.is_valid if isinstance(s.is_valid,bool) else s.is_valid(); rd=lambda n:import_step(ALL+n+'.step').solids()
def save(n,ss,t=((.05,.2),(.04,.17),(.06,.25),(.03,.15),(.08,.3))):
    ss=[q for s in (ss if isinstance(ss,(list,tuple,ShapeList)) else [ss]) for q in s.solids()]; c=Compound(children=ss) if len(ss)>1 else ss[0]; export_step(c,N+n+'.step')
    for a,b in t:
        m=fmesh(c,a,b); q=m.copy(); q.merge_vertices(digits_vertex=5)
        if q.is_watertight: m=q; break
    m.export(N+n+'.stl'); b=c.bounding_box(); print(f'{n:32s} n={len(ss)} valid={all(val(q) for q in ss)} {sum(q.volume for q in ss)/1e3:.2f} cm3 X{b.min.X:.0f}..{b.max.X:.0f} Y{b.min.Y:.0f}..{b.max.Y:.0f} Z{b.min.Z:.0f}..{b.max.Z:.0f} tight={m.is_watertight}',flush=True)
def near(a,z0,z1,off=0): return
if __name__=='__main__':
    import numpy as np,trimesh
    w=np.linalg.inv
    def M4(L): t=L.to_tuple() if hasattr(L,'to_tuple') else None; T=L.wrapped.Transformation(); return np.array([[T.Value(i,j) for j in range(1,5)] for i in range(1,4)]+[[0,0,0,1]])
    np.save('MA.npy',M4(MA)); np.save('MB.npy',M4(MB())); np.save('WL.npy',M4(WL())); print(M4(MA).round(4).tolist())
    for n in('steering_column_cover_upper','steering_column_cover_lower'):
        P=trimesh.transform_points(trimesh.load(ALL+n+'.stl').vertices,w(M4(WL()))@M4(MA)); q=P[P[:,2]>P[:,2].max()-3]; print(n,'rear rim x',q[:,0].min().round(1),q[:,0].max().round(1),'y',q[:,1].min().round(1),q[:,1].max().round(1),'z',P[:,2].max().round(1),'all',P.min(0).round(0),P.max(0).round(0))
    wl=w(M4(WL())); 
    for Y in(610,384): n=M4(WL())[:3,2]; p=np.array(W0)+n*((Y-W0[1])/n[1]); print('axis at Y',Y,'old axes',p.round(1),'real',(p+[-10.8,0,25]).round(1))
