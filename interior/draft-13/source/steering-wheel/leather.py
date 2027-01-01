"""Steering wheel leather, draft 13.11: rim with its two side arms and the lower spoke as ONE smooth closed surface, cut at the two leather joints. Wheel axes: x to the driver's right, y up, z toward the driver. For looks only: never print steering parts."""
import sys; sys.path.insert(0,'work/w/build')
import numpy as np, math
from scipy.interpolate import PchipInterpolator as PI, splprep, splev
from scipy.ndimage import gaussian_filter1d as gf
from shapely.geometry import Polygon as SP, Point, LineString
import shapely
SIG=7.
R0,RA,RZ=173.3,14.2,16.6
RIN=R0-RA
SU=[(154.8,36.4),(155.4,30.8),(153.2,25.2),(148.9,21.0),(144,19.3),(138.5,18.9),(131.9,20.1),(124.5,22.6),(118,22.5),(113.8,17),(112.5,8),(112.5,-6),(112.5,-20),(113.6,-30),(117,-35.8),(122.5,-35.6),(127.5,-33.4),(134.3,-31.1),(140.3,-30.4),(146.2,-31.4),(150.6,-34.4),(153.4,-38.6),(154.3,-43.6)]
LO=[(65.5,-145.0),(60.8,-145.9),(55,-146.2),(50.5,-145.9),(45.5,-144.8),(41.3,-142.9),(38.2,-140),(36.7,-136.5),(36.9,-132),(38.6,-126.5),(42.0,-118.4),(46.8,-110),(51.5,-101),(53,-93.5),(49,-88.5),(40,-87.5),(20,-87.5),(0,-87.5)]
circ=lambda a:(RIN*math.cos(math.radians(a)),RIN*math.sin(math.radians(a)))
aU=math.degrees(math.atan2(36.4,154.8)); aL=math.degrees(math.atan2(-43.6,154.3)); aJ=math.degrees(math.atan2(-145.0,65.5))
P=[]; K=[]       # points of the inner edge with the crown angle each one's section starts from; right half, from straight up to straight down
def arc(a0,a1,n,ends=(0,1)):
    for a in np.linspace(a0,a1,n)[ends[0]:n-ends[1]]: P.append(circ(a)); K.append(a)
arc(90,aU,14)
kS=[13.3,11.0,9.0,7.3,6.0,5.0,4.0,3.1,2.3,1.2,0.2,-1.0,-2.3,-3.5,-4.7,-5.9,-7.0,-8.3,-9.5,-11,-12.6,-14.1,-15.8]
P+=SU; K+=kS
arc(aL,aJ,10,(1,1))
kL=[-65.6,-68.2,-71,-73,-75,-76.8,-78.5,-79.8,-80.8,-81.7,-82.6,-83.4,-84.2,-85,-85.9,-86.9,-88.4,-90]
P+=LO; K+=kL
P=np.array(P); K=np.array(K); n=len(P)
Q=np.r_[P,(P*[-1,1])[-2:0:-1]]; KK=np.r_[K,(-180-K)[-2:0:-1]]; 
cl=np.r_[Q,Q[:1]]; L=np.r_[0,np.cumsum(np.hypot(*np.diff(cl,axis=0).T))]
t,_=splprep(cl.T,u=L,s=len(cl)*.02,per=True,k=3)
S=np.linspace(0,L[-1],6001)[:-1]; E=np.array(splev(S,t)).T; ph=PI(np.r_[L[-4:-1]-L[-1],L,L[1:4]+L[-1]],np.r_[KK[-3:]+360,KK,KK[0]-360,KK[1:4]-360])(S); 
d_=ph-(90-360*S/L[-1]); ph=gf(d_,45,mode='wrap')+(90-360*S/L[-1])
_T=np.gradient(np.r_[E[-3:],E,E[:3]],axis=0)[3:-3]; _T/=np.linalg.norm(_T,axis=1)[:,None]; NV=np.c_[-_T[:,1],_T[:,0]]; NV*=np.sign((NV[0]*E[0]).sum()); NV=np.c_[[gf(NV[:,i],SIG/(L[-1]/len(S)),mode='wrap') for i in(0,1)]].T; NV/=np.linalg.norm(NV,axis=1)[:,None]
edge=SP(E); print('edge moved max',max(edge.exterior.distance(Point(p)) for p in P).__round__(2),'length',round(L[-1]))
def grid(ns,nt):
    """sections close together at the arms, wide apart on the plain rim"""
    LL=np.hypot(R0*np.cos(np.radians(ph))-E[:,0],R0*np.sin(np.radians(ph))-E[:,1]); w=gf(1+3.2*np.clip((LL-RA-.3)/5,0,1),160,mode='wrap'); cw=np.r_[0,np.cumsum(w)]; q=np.interp(np.linspace(0,cw[-1],ns,endpoint=False),cw,np.arange(len(S)+1))
    I_=lambda A:np.c_[[np.interp(q,np.arange(len(S)+1),np.r_[A[:,i],A[0,i]]) for i in(0,1)]].T; e=I_(E); nv=I_(NV); p=np.interp(q,np.arange(len(S)+1),np.r_[ph,ph[0]-360]); return e,p,np.interp(q,np.arange(len(S)+1),np.r_[LL,LL[0]]),nv
from scipy.interpolate import CubicSpline as CS
el=lambda l:RZ*math.sqrt(1-(l/RA)**2)
def prof(pts,sg=1):       # height over the radius: follows the rim's own round from the crown inward, then runs on smoothly to the given points
    a=[(R0-l,sg*el(l)) for l in(9.2,7.5,5.5,3.5,1.5)]+[(R0,sg*RZ),(R0+1.5,sg*el(1.5))]; A=np.array(sorted(pts+a)); f=CS(A[:,0],A[:,1]); return f
side_t=prof([(95,-9.8),(112,-8.6),(124,-6.6),(134,-3.7),(144,.2),(152,4.0),(157.5,7.3)]); low_t=prof([(75,-12),(88,-11),(100,-9),(112,-5.6),(123,-2),(131,1.3),(138,4.0),(148,7.4),(156.5,10.0)])
side_b=CS(*np.array([(95,-25),(112,-23.8),(128,-22),(142,-19.6),(156,-17.4),(165,-16.7),(R0,-RZ),(176,-16.5)]).T); low_b=CS(*np.array([(75,-41),(88,-39),(100,-36),(112,-32),(128,-25.5),(142,-20.6),(155,-17.6),(165,-16.7),(R0,-RZ),(176,-16.5)]).T)
smooth=lambda x:(lambda c:c*c*c*(10-15*c+6*c*c))(np.clip(x,0,1))
REACH=lambda l:min(.5*l,17.)
def winslow(e,p,nr=22,it=6000):   # plan grid between crown and inner edge that never folds (Winslow); the crown ends slide until the lines leave it squarely
    c=R0*np.c_[np.cos(np.radians(p)),np.sin(np.radians(p))]; u=np.linspace(0,1,nr)[None,:,None]; X=c[:,None]*(1-u)+e[:,None]*u
    for k in range(it):
        N,S_=np.roll(X,-1,0),np.roll(X,1,0); xs=(N-S_)[:,1:-1]/2; xt=(X[:,2:]-X[:,:-2])/2; al=(xt**2).sum(2,keepdims=True); ga=(xs**2).sum(2,keepdims=True); be=(xs*xt).sum(2,keepdims=True); xst=(N[:,2:]-N[:,:-2]-S_[:,2:]+S_[:,:-2])/4
        Y=(al*(N+S_)[:,1:-1]+ga*(X[:,2:]+X[:,:-2])-2*be*xst)/(2*(al+ga)); D=Y-X[:,1:-1]; X[:,1:-1]+=.9*D; m=X[:,1]; X[:,0]=.9*X[:,0]+.1*R0*m/np.linalg.norm(m,axis=1)[:,None]; X[:,0]*=(R0/np.linalg.norm(X[:,0],axis=1))[:,None]
        if k%1500==0 or k==it-1: print('  winslow',k,np.abs(D).max().round(4))
    return X
def WF(q):        # 0 on the plain rim, 1 on an arm; a field over the plan, so that neighbouring sections always agree
    r=math.hypot(*q); a=math.degrees(math.atan2(q[1],abs(q[0]))); lo=90+a
    wa=max(float(smooth((22.8-lo)/15.)) if lo<35 else 0., float(smooth((15.5-a)/12.)*smooth((a+20.)/13.)))
    return 1-(1-wa)*float(smooth((r-147.)/(RIN-147.)))
def surface(ns=264,nt=56,say=True):
    e,p,Ls,nv=grid(ns,nt); G=np.zeros((ns,nt,3)); th=np.linspace(0,2*np.pi,nt,endpoint=False); bad=0; X=winslow(e,p); tq=np.linspace(0,1,X.shape[1])
    for i in range(ns):
        c=X[i,0]; ar=np.linspace(0,1,241); y_=CS(tq,X[i])(ar); ln=np.r_[0,np.cumsum(np.hypot(*np.diff(y_,axis=0).T))]; cur=CS(ln/ln[-1],y_) ; l=np.hypot(*(e[i]-c)); low=abs(((math.degrees(math.atan2(c[1],c[0]))+90)+180)%360-180)<32; ft,fb=(low_t,low_b) if low else (side_t,side_b)
        o=c/R0
        for j,a in enumerate(th):        # a=0 inner edge, 90 front crown, 180 outside, 270 back
            ca,sa=math.cos(a),math.sin(a)
            if ca<0: q=c-o*RA*ca; G[i,j]=(*q,RZ*sa); continue
            fa=min(1,RA/ln[-1]); q=cur(fa*ca+(1-fa)*ca**2.3); r=np.hypot(*q); pt=Point(q); w=WF(q); rho=RA*(1-w)+(9. if low else 8.)*w
            if ca<.999 and not (not edge.contains(pt)): bad=max(bad,edge.exterior.distance(pt))
            d=edge.exterior.distance(pt) if ca<.9999 else 0.; d=min(d,rho); h=(1-w)*RZ+w*float(ft(r)); b=-(1-w)*RZ+w*float(fb(r)); m=(h+b)/2; ex=2+.6*w; k=math.sqrt(max(0,1-(1-min(1,d/rho))**ex)); G[i,j]=(*q,m+((h-m) if sa>=0 else (b-m))*k)
    A=G[:,:nt//4+1,:2]; A=np.concatenate([A,A[:1]]); u=np.diff(A,axis=0)[:,:-1]; v=np.diff(A,axis=1)[:-1]; J=u[...,0]*v[...,1]-u[...,1]*v[...,0]; J=J*np.sign(np.median(J)); b_=[(round(float(J[i].min()),2),*A[i,int(J[i].argmin())].round(0).tolist()) for i in range(ns) if J[i].min()<.25]
    if say: print('narrow cells',len(b_),b_[:14])
    if say: print('sections cross the edge by at most',round(bad,2))
    return G
def psolve(G,ax):       # control points of a periodic uniform cubic through the grid
    n=G.shape[ax]; s=[1]*G.ndim; s[ax]=n; k=(4+2*np.cos(2*np.pi*np.arange(n)/n))/6; return np.real(np.fft.ifft(np.fft.fft(G,axis=ax)/k.reshape(s),axis=ax))
def pface(G):
    from nanocct.Geom import Geom_BSplineSurface
    from nanocct.gp import gp_Pnt
    import nanocct.NCollection as NC
    from nanocct.BRepBuilderAPI import BRepBuilderAPI_MakeFace
    from build123d import Face,Solid,Shell
    c=psolve(psolve(G,0),1); n,m=c.shape[:2]
    def mk(c):
        A=NC.NCollection_Array2[gp_Pnt](1,n,1,m)
        for i in range(n):
            for j in range(m): A.SetValue(i+1,j+1,gp_Pnt(*map(float,c[i,j])))
        def kn(N):
            a=NC.NCollection_Array1[float](1,N+1); b=NC.NCollection_Array1[int](1,N+1)
            for i in range(N+1): a.SetValue(i+1,float(i)); b.SetValue(i+1,1)
            return a,b
        a,b=kn(n); d,f=kn(m); return Geom_BSplineSurface(A,a,d,b,f,3,3,True,True)
    s=mk(c); q=s.Value(5.,7.); q=np.array([q.X(),q.Y(),q.Z()]); D=np.linalg.norm(G-q,axis=2); i,j=np.unravel_index(D.argmin(),D.shape); print('shift',i-5,j-7,'miss',D.min().round(5))
    s=mk(np.roll(c,(5-i,7-j),(0,1))) if (i,j)!=(5,7) else s; f=Face(BRepBuilderAPI_MakeFace(s,1e-7).Face()); so=Solid(Shell([f])); return so if so.volume>0 else -so
if __name__=='__main__':
    G=surface(); np.save('leather.npy',G)
    import trimesh
    n,m=G.shape[:2]; I=lambda i,j:(i%n)*m+j%m; F=[t for i in range(n) for j in range(m) for t in((I(i,j),I(i+1,j),I(i+1,j+1)),(I(i,j),I(i+1,j+1),I(i,j+1)))]
    M=trimesh.Trimesh(G.reshape(-1,3),F,process=False); M=M if M.volume>0 else trimesh.Trimesh(G.reshape(-1,3),np.array(F)[:,::-1],process=False); print('mesh',M.is_watertight,round(M.volume)); M.export('leather_grid.stl')
