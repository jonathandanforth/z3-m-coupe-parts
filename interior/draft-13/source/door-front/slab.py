"""Closed body between two smooth depth fields: two B-spline faces and four ruled sides, sewn. One cut with the outline's prism then gives the part (half-space cuts one after the other failed silently on flat fields)."""
import sys; sys.path[1:1]=["work/w/build"]
from base import *
from hf import surf
import numpy as np
def slab(X1,X2,ys,zs,least=.3):
    X2=np.maximum(X2,X1+least); a=surf(X1,ys,zs); b=surf(X2,ys,zs)
    c=lambda X,i,j:Vector(float(X[i,j]),float(ys[i]),float(zs[j]))
    def side(f,test): return [e for e in f.edges() if test(e)][0]
    T=[lambda e:abs(e.center().Y-ys[0])<1e-3,lambda e:abs(e.center().Y-ys[-1])<1e-3,lambda e:abs(e.center().Z-zs[0])<1e-3,lambda e:abs(e.center().Z-zs[-1])<1e-3]
    F_=[a,b]+[Face.make_surface_from_curves(side(a,t),side(b,t)) for t in T]
    from nanocct.BRepBuilderAPI import BRepBuilderAPI_Sewing
    s=Shell(F_); k=Solid(s)
    if k.volume<0: k=Solid(Shell([-f for f in F_]))
    return k
if __name__=='__main__':
    import doorfield as F
    k=slab(F.PADF,F.FLOOR-.15,F.YS,F.ZS); print(k.is_valid,k.volume,((np.maximum(F.FLOOR-.15,F.PADF+.3)-F.PADF)).mean()*(F.YS[-1]-F.YS[0])*(F.ZS[-1]-F.ZS[0]))
