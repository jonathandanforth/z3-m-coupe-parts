"""4.6.7: firewall on an even net: surface, outline and openings of 4.6 at their places, true round holes, and a seat square to the steering column where the
interior model's lower column bearing is screwed on (column axis measured from the steering wheel in five photos, draft 13.11). Height map: a = X, b = Z, T = -Y (front face)."""
import sys,os
sys.path[:0]=['project/w/s2','project/w/s4','project/w/s2/t46','engine-bay/source/draft-4.6']
from apron464 import *
import apron464 as A
from field46 import tps
import rear4 as R4
from press import poly
AX=np.array([341.0-305.5,1286.5-610,802.6-552]);AX/=np.linalg.norm(AX);P0=np.array([305.5,610,562.])        # bay heights
TW=2.4;PC=P0+AX*(-14.1-.15-TW)                                                            # middle of the seat, front face
RS,RB_=47.,30.                                                                            # flat seat, run-out
E1=np.cross(AX,[1,0,0]);E1/=np.linalg.norm(E1);E2=np.cross(AX,E1);SCR=[PC+39*(E1*np.cos(t)+E2*np.sin(t)) for t in np.radians((89.,-151.,-31.1))]
_cap={}
class Stop(Exception):pass
def _mk(n,z,dom,outer,holes,t,cr,**k):_cap.update(z=z,outer=outer,holes=holes,t=t);raise Stop
_c0=R4.circ;R4.circ=lambda x,y,r:('C',x,y,r)
SO=R4.SO;_fy=R4.fy
def fy_(x,z):return _fy(x,z)+2.*(1-SO((R4.segd(x,z,-312,615,-287,605)-17)/5))-2.6*(1-SO((np.hypot(x-290,z-551)-37)/6))                     # takes the old ring out again
R4.fy=fy_;R4.make=_mk;os.environ.pop('MESH',None)
try:R4.firewall()
except Stop:pass
HP=1.25;px=np.arange(-708,708.1,HP);py=np.arange(405,845,HP);PX,PY=np.meshgrid(px,py)
def field():
    x0=np.arange(-716,717,1.5);z0=np.arange(400,830,1.5);X0,Z0=np.meshgrid(x0,z0);T=GF(_cap["z"](X0,Z0),1.6/1.5,mode="nearest")
    Pw=np.c_[X0.ravel(),-T.ravel()*1.,Z0.ravel()];d=tps(Pw);D=[RB(z0,x0,d[:,i].reshape(X0.shape),s=0) for i in range(3)];ti=RB(z0,x0,T,s=0);a,b=PX.copy(),PY.copy()
    for _ in range(10):a,b=PX-D[0].ev(b,a),PY-D[2].ev(b,a)
    Q=ti.ev(b,a)-D[1].ev(b,a);mv=lambda o:(lambda o:np.c_[o[:,0]+D[0].ev(o[:,1],o[:,0]),o[:,1]+D[2].ev(o[:,1],o[:,0])])(np.array(o,float))
    hs=[]
    for h in _cap['holes']:
        if h[0]=='C':c=mv([h[1:3]])[0];hs.append(('C',*c,h[3]))
        else:hs.append(('P',mv(poly(h,e=.01,mx=3))))
    return Q,mv(poly(_cap['outer'],e=.01,mx=3)),hs,D
def seat(T):
    """flat round seat square to the column, run out softly into the wall"""
    yp=PC[1]-((PX-PC[0])*AX[0]+(PY-PC[2])*AX[2])/AX[1];r=np.sqrt((PX-PC[0])**2+(PY-PC[2])**2+(yp-PC[1])**2);c=((PX-PC[0])*57+(PY-PC[2])*132)/np.maximum(np.hypot(PX-PC[0],PY-PC[2]),1)/143.8;w=1-sm((r-RS)/(RB_-15*sm((c-.35)/.45)));return T*(1-w)-yp*w
def acseat(T):
    """flat seat behind the plate of the two air conditioning pipes"""
    d=np.hypot(np.maximum(abs(PX+290)-22,0),np.maximum(abs(PY-633.5)-17,0))-8;w=1-sm(d/9);return T*(1-w)+(-548.32)*w
def grid(a,b):A.xs,A.ys=a,b;A.X,A.Y=np.meshgrid(a,b)
def ccw(p):return p if np.sum(p[:,0]*np.roll(p[:,1],-1)-np.roll(p[:,0],-1)*p[:,1])>0 else p[::-1]
def nrm(f,x,z,d=2.):gx=(f.ev(z,x+d)-f.ev(z,x-d))/2/d;gz=(f.ev(z+d,x)-f.ev(z-d,x))/2/d;n=np.array([-gx,-gz,1.]);return n/np.linalg.norm(n)
def build(pins=(),cut=None):
    T,o,hs,D=field();T=acseat(seat(T));T=GF(T,.5/HP,mode='nearest');grid(px,py);U=under(T,TW);k=man(slab(T,U));c=M.CrossSection([ccw(o)]);k=k^c.extrude(3000).translate((0,0,-1500));f=RB(py,px,T,s=0)
    for h in hs:
        if h[0]=='P':
            c=M.CrossSection([ccw(h[1])]);g=h[1].mean(0)
            if np.hypot(g[0]+290,g[1]-633)<25:c=c.offset(1.3,M.JoinType.Round,2.,64)
            k=k-c.extrude(3000).translate((0,0,-1500));continue
        _,x,z,r=h
        if abs(x-290)<20 and abs(z-573)<20 and r==29:continue
        if r<2.2:r+=.15
        k=k-cyl((x,z,float(f.ev(z,x))),nrm(f,x,z),r,16.,96 if r>12 else 64)
    for x,z,r in pins:k=k-cyl((x,z,float(f.ev(z,x))),nrm(f,x,z),r,9.,64)
    if cut is not None:k=k-M.CrossSection([ccw(np.vstack([cut,[[720,900],[-720,900]]]))]).extrude(3000).translate((0,0,-1500))
    w=lambda p:np.array([p[0],p[2],-p[1]]);k=k-cyl(w(PC),w(AX),29.,16.,128)
    for s in SCR:k=k-cyl(w(s),w(AX),3.3,12.,64)
    return k,f,hs,o
def world(k):
    k=max(k.decompose(),key=lambda q:q.volume());m=unman(k);v=m.vertices.copy();m.vertices=np.c_[v[:,0],-v[:,2],v[:,1]]
    if m.volume<0:m.invert()
    return m
if __name__=='__main__':
    k,f,hs,o=build();d=k.decompose();print(k.status(),k.num_tri(),[round(q.volume()) for q in d],'genus',k.genus());k=max(d,key=lambda q:q.volume());m=unman(k);v=m.vertices.copy();m.vertices=np.c_[v[:,0],-v[:,2],v[:,1]]
    if m.volume<0:m.invert()
    m.export('work/raw_FW.stl');print(m.bounds.round(1).tolist())
    t=trimesh.load('project/w/d3/light/firewall.stl');print('old bounds',t.bounds.round(1).tolist());p,i=trimesh.sample.sample_surface(t,9000,seed=1);n=t.face_normals[i];q=n[:,1]<-.6;p=p[q];e=p[:,1]+f.ev(p[:,2],p[:,0]);far=np.hypot(p[:,0]-300,p[:,2]-565)>95;print('front face, old minus new in Y',np.percentile(e[far],[1,5,50,95,99]).round(2))
    for h in hs:print(h[0],np.round(h[1:] if h[0]=='C' else np.r_[h[1].mean(0),np.ptp(h[1],0)],1))
