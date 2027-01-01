"""Outer lens surface y=f(x,z) of each lamp, taken from the car body model as one smooth sheet. mm, car axes, left lamp."""
import numpy as np,os
from numpy.polynomial import chebyshev as C
class Surf:
    def __init__(s,name,deg,XR,ZR,sgn):
        s.name,s.deg,s.XR,s.ZR,s.sgn=name,deg,XR,ZR,sgn; F=f'work/w/{name}_surf.npy'
        if os.path.exists(F): s.c=np.load(F); return
        from cam import ygrid
        x,z,y=ygrid(name,np.arange(XR[0]+1,XR[1],2.),np.arange(ZR[0]+1,ZR[1],2.)); k=~np.isnan(y); x,z,y=x[k],z[k],y[k]
        A=C.chebvander2d(*s.n(x,z),deg); w=np.ones(len(x)); lam=1e-6*len(x)
        for _ in range(8):
            c=np.linalg.solve((A*w[:,None]).T@A+lam*np.diag(np.add.outer(np.arange(deg[0]+1)**3,np.arange(deg[1]+1)**3).ravel()),(A*w[:,None]).T@y); r=y-A@c; w=1/(1+(r/.5)**2)
        s.c=c.reshape(deg[0]+1,deg[1]+1); np.save(F,s.c); print(name,'fit rms',r.std().round(3),'p99',np.percentile(abs(r),99).round(2),'max',abs(r).max().round(2),x[abs(r).argmax()],z[abs(r).argmax()])
    def n(s,x,z): return (2*(np.asarray(x,float)-s.XR[0])/(s.XR[1]-s.XR[0])-1,2*(np.asarray(z,float)-s.ZR[0])/(s.ZR[1]-s.ZR[0])-1)
    def cl(s,x,z): x,z=np.asarray(x,float),np.asarray(z,float); return np.clip(x,*s.XR),np.clip(z,*s.ZR)
    def y(s,x,z):   # past the edge of the lamp the surface runs on straight
        a,b=s.cl(x,z); gx,gz=s.grad0(a,b); return C.chebval2d(*s.n(a,b),s.c)+gx*(x-a)+gz*(z-b)+(s.dy(x,z) if s.dy else 0.)
    dy=None   # later correction of the car body, added on top
    def grad(s,x,z):
        gx,gz=s.grad0(x,z)
        if s.dy: h=.05; x,z=np.asarray(x,float),np.asarray(z,float); gx=gx+(s.dy(x+h,z)-s.dy(x-h,z))/(2*h); gz=gz+(s.dy(x,z+h)-s.dy(x,z-h))/(2*h)
        return gx,gz
    def grad0(s,x,z):
        x,z=s.cl(x,z)
        a,b=s.n(x,z); return C.chebval2d(a,b,C.chebder(s.c,axis=0))*2/(s.XR[1]-s.XR[0]),C.chebval2d(a,b,C.chebder(s.c,axis=1))*2/(s.ZR[1]-s.ZR[0])
    def P(s,x,z,d=0.,dy=0.):
        "point d mm inside the lens skin (square to it), then dy mm further into the car"
        x,z=np.asarray(x,float),np.asarray(z,float); y=s.y(x,z); gx,gz=s.grad(x,z); L=np.sqrt(1+gx**2+gz**2); k=np.asarray(d)/L*(-s.sgn)
        return np.stack([x-gx*k,y+k-s.sgn*np.asarray(dy),z-gz*k],-1)
HL=Surf('headlamp',(9,4),(286,718),(509,615),-1)
TL=Surf('tail_lamp',(11,5),(381,722),(571,761),1)
def s5(u): u=np.clip(u,0,1); return u**3*(10-15*u+6*u*u)
# the rear corner was moved back up to 27 mm on 2026-12-29 (master car, for-lights-2026-12-29/README.md)
TL.dy=lambda x,z: 27*s5((np.abs(x)-490)/190)*(1-s5((np.abs(x)-705)/135))*s5((np.asarray(z)-425)/165)*(1-s5((np.asarray(z)-735)/90))
_d2=TL.dy
# 2026-12-29 draft 3: the lidar looks through the red lens and reads it too deep. Five rear photos and the owner's own photo from above agree
# that the middle and lower part stands 7 to 10 mm further rearward and the top edge about 4 mm further forward.
from scipy.interpolate import PchipInterpolator as _P
_dz=_P([540,574,600,650,683,702,722,742,760,800],[5.,6.5,7.5,8.5,5.,2.5,-1.5,-4.,-4.,-4.])
TL.dy=lambda x,z: _d2(x,z)+_dz(np.clip(np.asarray(z,float),540,800))+3.*s5((np.abs(x)-640)/70)*(1-s5((np.asarray(z)-690)/50))
# outer top quarter: the old sheet hollowed in there. the owner's photo from above and the scan of 28 December show the lens standing almost straight.
import copy as _c
_TB=_c.copy(TL); _d3=TL.dy; _TB.dy=_d3
def _d4(x,z):
    x,z=np.broadcast_arrays(np.abs(np.asarray(x,float)),np.asarray(z,float)); zz=np.maximum(z,640.); t=_TB.y(x,np.full(z.shape,640.))-7.*((zz-640)/110)**2; b=s5((x-590)/70)*(.65+.35*s5((z-715)/30))*s5((z-640)/40)
    return _d3(x,z)+b*(t-_TB.y(x,z))
TL.dy=_d4
# outer third: the owner's photo from above shows both lamps' outer corners standing fuller than the scans (which look through the red lens). The rim keeps its place; the face just inside it comes rearward.
_d5=TL.dy
_xo=_P([540,560,590,620,650,680,710,740,755,800],[722.,722.,722.,717.,706.9,695.2,679.9,653.2,620.,600.])
def _d6(x,z):
    x,z=np.broadcast_arrays(np.abs(np.asarray(x,float)),np.asarray(z,float)); d=_xo(np.clip(z,540,800))-x
    return _d5(x,z)+(1-s5((z-690)/45))*(4.+9.*s5((d+2)/14))*(1-s5((d-25)/75))
TL.dy=_d6
