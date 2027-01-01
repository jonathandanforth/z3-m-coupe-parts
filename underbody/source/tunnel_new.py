# ---- 1 January 2027: behind Y 1150 the sheet follows the interior's tunnel from the scan with the console out (interior draft 13), 7 mm under the carpet;
# the driver's side stands further in beside the console (the car model's tunnelsteel.py). Worked out in polar form about (0, Z 300).
from scipy.interpolate import PchipInterpolator as _PI
import tunnel3d13 as T3
_HY=[500,612,1000,1045,1090,1120,1150,1180,1210,1240,1270,1300,1330,1370,1420,1480,1507,1530,1556,1640,1790,1814,1840,1860,1878,1950]; _HZ=[465,465,465,464,455,446,437.5,432,428,424,420,416,413,410,409,408,405,399,394.5,394,394,403,419,426,433,441]
_h=_PI(_HY,_HZ); _r=_PI([500,612,800,1000,1100,1200,1300,1450,1560,1700,1800,1878,1950],[44,44,50,64,66,52,44,42,54,60,60,52,50])
T3.H=lambda y:float(-3*np.logaddexp(-_h(y)/3,-414./3)); T3.RC=lambda y:float(_r(y))
_S=lambda u:np.clip(u,0,1)**2*(3-2*np.clip(u,0,1)); ZC=300.
SHY=[900,2000]; SHX=[0,0]
def _pol(P): P=np.array(P); a=np.arctan2(P[:,1]-ZC,P[:,0]); a=np.where(a<-np.pi/2,a+2*np.pi,a); o=np.argsort(a); return a[o],np.hypot(P[:,0],P[:,1]-ZC)[o]
def _dens(P,n=12): P=np.array(P,float); return np.vstack([P[:-1]+(P[1:]-P[:-1])*u for u in np.linspace(0,1,n,endpoint=False)]+[P[-1:]])
def _old(y):
    r=RS(y); h=H(y); zc=h-r; k=-(W(y,zc+1)-W(y,zc-1))/2; xc=W(y,zc)-r*math.sqrt(1+k*k); a0=math.atan(k); z1=zc+r*math.sin(a0); g=7.; P=[]
    for z in np.linspace(130,z1,70):
        d=-(W(y,z+1)-W(y,z-1))/2; q=math.sqrt(1+d*d); P.append((W(y,z)-g/q,z-g*d/q))
    P+=[(xc+(r-g)*math.cos(a),zc+(r-g)*math.sin(a)) for a in np.linspace(a0,math.pi/2,30)[1:]]
    R=np.array(P); return _pol(np.vstack([R,R*[-1,1],_dens([R[-1],R[-1]*[-1,1]],40)]))
_c={}
def outer(y):
    """dense outline of the sheet's outside at Y, 1 degree steps"""
    y=float(y)
    if y in _c: return _c[y]
    th=np.radians(np.arange(-50,231,1.)); a,r=_old(y); ro=np.interp(th,a,r); k=float(_S((y-1150)/50)*_S((1844-y)/40)) if y>1150 else 0.
    if k>0:
        q=T3.outline(y,7.,205.,(40,40,20)); a,r=_pol(_dens(q,4)); rt=np.interp(th,a,r); w=k*_S((ZC+ro*np.sin(th)-208)/25); ro=ro+(rt-ro)*w
    x=ro*np.cos(th); z=ZC+ro*np.sin(th); s=float(np.interp(y,SHY,SHX))
    x=x-s*_S((x-83)/36)*_S((z-225)/90)*_S((y-965)/35)*_S((1844-y)/30); _c[y]=(x,z); return x,z
AN=[-28,-20,-12,-4,4,11,18,24,29,34,39,44,49,54,60,67,90]; AN=AN+[180-a for a in AN[-2::-1]]
def section(y,g,zb):
    x,z=outer(y); P=np.c_[x,z]; t=np.gradient(P,axis=0); t/=np.linalg.norm(t,axis=1)[:,None]; Q=P+(g-7.)*np.c_[-t[:,1],t[:,0]]; a,r=_pol(Q); an=np.radians(AN); R=np.interp(an,a,r); L=[(R[i]*math.cos(b),ZC+R[i]*math.sin(b)) for i,b in enumerate(an)]
    f=Q[Q[:,0]>0]; f=f[f[:,1]<300]; o=np.argsort(f[:,1]); xr=float(np.interp(zb,f[o,1],f[o,0])); f=Q[Q[:,0]<0]; f=f[f[:,1]<300]; o=np.argsort(f[:,1]); xl=float(np.interp(zb,f[o,1],f[o,0]))
    return [(xr,zb)]+L+[(xl,zb)]
def body(g,y0,y1,zb=195.):
    """space inside the tunnel's face that lies g inside the carpet: 7 is the outside of the steel, 9 its inside"""
    def wire(y):
        L=[V(float(x),float(y),float(z)) for x,z in section(y,g,zb)]
        return Wire.assembleEdges([Edge.makeSpline(L),Edge.makeLine(L[-1],L[0])])
    up=lambda s:s if s.Volume()>0 else Solid(s.wrapped.Reversed())
    a=max(y0,926.); S=[]
    if y0<a: S.append(up(Solid.makeLoft([wire(y0),wire(min(a,y1))],True)))
    b=min(y1,1846.)
    if a<b: S.append(up(Solid.makeLoft([wire(float(y)) for y in np.linspace(a,b,max(3,round((b-a)/23)+1))],False)))
    if b<y1 and b>=1846.: S.append(up(Solid.makeLoft([wire(b),wire(y1)],True)))
    return S[0] if len(S)==1 else S[0].fuse(*S[1:])
