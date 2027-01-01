s=open('project/dash/lidB.py').read()
a=s.index("def surf(off):"); b=s.index("def fix(")
s=s[:a]+'''from scipy.interpolate import make_interp_spline
from OCP.Geom import Geom_BSplineSurface
from OCP.TColStd import TColStd_Array1OfReal,TColStd_Array1OfInteger
def knots(t):
    u,m=np.unique(t.round(9),return_counts=True); K=TColStd_Array1OfReal(1,len(u)); M=TColStd_Array1OfInteger(1,len(u))
    for i,(x,y) in enumerate(zip(u,m)): K.SetValue(i+1,float(x)); M.SetValue(i+1,int(y))
    return K,M
sx=make_interp_spline(xs,ZZ,k=3); sy=make_interp_spline(ys,sx.c.T,k=3); CZ=sy.c.T; tx_,ty_=sx.t,sy.t; gx_=np.array([tx_[i+1:i+4].mean() for i in range(len(xs))]); gy_=np.array([ty_[i+1:i+4].mean() for i in range(len(ys))])
def surf(off):
    A=TColgp_Array2OfPnt(1,len(xs),1,len(ys))
    for i in range(len(xs)):
        for j in range(len(ys)): A.SetValue(i+1,j+1,gp_Pnt(float(gx_[i]),float(gy_[j]),float(CZ[i,j])+off))
    ku,mu=knots(tx_); kv,mv=knots(ty_); return Face(BRepBuilderAPI_MakeFace(Geom_BSplineSurface(A,ku,kv,mu,mv,3,3),1e-6).Face())
'''+s[b:]
open('project/dash/lidB.py','w').write(s)
