# Solid model from the two height maps plus exact cylinders for boss, pins and hole
import numpy as np,cadquery as cq,time,sys
from scipy.interpolate import RectBivariateSpline
from scipy.ndimage import gaussian_filter
from OCP.Geom import Geom_BSplineSurface
from OCP.TColgp import TColgp_Array2OfPnt
from OCP.TColStd import TColStd_Array1OfReal,TColStd_Array1OfInteger
from OCP.gp import gp_Pnt,gp_Vec
from OCP.BRepBuilderAPI import BRepBuilderAPI_MakeFace
from OCP.BRepPrimAPI import BRepPrimAPI_MakePrism
T0=time.time();log=lambda *a:print(round(time.time()-T0,1),*a,flush=True)
z=np.load('h1.npz');x,y=z['x'],z['y'];G=z['G'];OL=np.load('outline.npy')
def surf(H,st=2):
  H=gaussian_filter(H,1.5)
  xs,ys=x[::st],y[::st];s=RectBivariateSpline(xs,ys,H[::st,::st].T,kx=3,ky=3);tx,ty=s.get_knots();c=s.get_coeffs().reshape(len(tx)-4,len(ty)-4)
  gx=(tx[1:-3]+tx[2:-2]+tx[3:-1])/3;gy=(ty[1:-3]+ty[2:-2]+ty[3:-1])/3
  P=TColgp_Array2OfPnt(1,len(gx),1,len(gy))
  for i in range(len(gx)):
    for j in range(len(gy)): P.SetValue(i+1,j+1,gp_Pnt(float(gx[i]),float(gy[j]),float(c[i,j])))
  def kn(t):
    u,m=np.unique(t,return_counts=True);K=TColStd_Array1OfReal(1,len(u));M=TColStd_Array1OfInteger(1,len(u))
    for i,(a,b) in enumerate(zip(u,m)): K.SetValue(i+1,float(a));M.SetValue(i+1,int(b))
    return K,M
  K1,M1=kn(tx);K2,M2=kn(ty);return Geom_BSplineSurface(P,K1,K2,M1,M2,3,3),s
def below(H):
  g,s=surf(H);f=BRepBuilderAPI_MakeFace(g,1e-6).Face();return cq.Shape.cast(BRepPrimAPI_MakePrism(f,gp_Vec(0,0,-130)).Shape()),s
LO=float(z['HF'].min())
bB,sB=below(z['HB']);bF,sF=below(z['HF']);log('surfaces')
pl=cq.Plane(origin=tuple(map(float,G[2]*-90)),xDir=tuple(map(float,G[0])),normal=tuple(map(float,G[2])))
prism=cq.Workplane(pl).spline([tuple(map(float,p)) for p in OL[::3]],periodic=True).close().extrude(190).val();log('prism')
body=prism.intersect(bB);log('back',body.Volume())
CB=(-2.,4.2)
def cyl(c,r0,r1,w0,w1):
  if r0==r1: return cq.Solid.makeCylinder(r0,w1-w0,cq.Vector(c[0],c[1],w0),cq.Vector(0,0,1))
  return cq.Solid.makeCone(r0,r1,w1-w0,cq.Vector(c[0],c[1],w0),cq.Vector(0,0,1))
boss=cq.Workplane(obj=cyl(CB,10.6,10.,-14,21)).faces('>Z').edges().fillet(1.2).val()
def pin(c,w0,w1,hole):
  p=cq.Workplane(obj=cyl(c,3.25,2.8,w0,w1)).faces('>Z').edges().chamfer(.6)
  for k in range(4):
    a=np.radians(45+90*k);p=p.cut(cq.Workplane(obj=cyl((c[0]+4.05*np.cos(a),c[1]+4.05*np.sin(a)),1.9,1.9,w0+3.2,w1+1)))
  if hole: p=p.cut(cq.Workplane(obj=cyl(c,1.2,1.2,w1-6,w1+1)))
  return p.val()
b0=[float(sB(*c)[0,0]) for c in ((-25.,8.5),(30.,9.))];print('pin base',b0)
pins=[pin((-25.,8.5),b0[0]-6,9.2,False),pin((30.,9.),b0[1]-6,37.5,True)]
tx=[]
body=body.fuse(boss,*pins,*tx);log('boss+pins',body.Volume())
body=body.cut(bF);log('front',body.Volume(),len(body.Solids()))
well=cyl(CB,8.3,7.2,-10,18.)
hole=cyl(CB,3.,3.,10,30)
import pickle
cq.exporters.export(cq.Workplane(obj=body),'body0.brep') if 0 else body.exportBrep('body0.brep')
body=body.cut(hole);
z2=body
wl=cq.Workplane(obj=well).val();body=body.cut(wl);log('well',body.Volume(),len(body.Solids()),body.isValid())
S=max(body.Solids(),key=lambda s:s.Volume());S.exportBrep('body1.brep');b=S.BoundingBox();print(b.xlen,b.ylen,b.zlen,len(S.Faces()))

import trimesh
v,f=S.tessellate(.03,.35);m=trimesh.Trimesh([p.toTuple() for p in v],f);m.merge_vertices();log('mesh',len(f),m.is_watertight,m.volume/1000);m.export('body1.stl')
