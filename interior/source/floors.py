"""Floor carpets, tunnel carpet, mats: laid on the underbody's lower floor pan of 29 December; soft cove from the floor up to the tunnel as in two photos of the
footwells of a 1999 M Coupe with a matched camera (b02 driver, b17 passenger). Height check: heel pad corners seen in two photos lie at Z 196 on average."""
import tunnel3 as T3, math, numpy as np
from sill import gridsolid
ZF=190.                                                              # top of the carpet; pan at 174 (184 beside the tunnel)
def rnd(P,r,n=6):
    P=np.array(P,float); o=[P[0]]
    for a,b,c,q in zip(P[:-2],P[1:-1],P[2:],r):
        u=(a-b)/np.linalg.norm(a-b); v=(c-b)/np.linalg.norm(c-b); th=math.acos(np.clip(u@v,-1,1))
        if math.pi-th<1e-3: o.append(b); continue
        t=min(q/math.tan(th/2),.46*np.linalg.norm(a-b),.46*np.linalg.norm(c-b)); q=t*math.tan(th/2); w=(u+v)/np.linalg.norm(u+v); C=b+w*q/math.sin(th/2); p0,p1=b+u*t-C,b+v*t-C; a0=math.atan2(p0[1],p0[0]); da=math.atan2(p1[1],p1[0])-a0; da=(da+math.pi)%(2*math.pi)-math.pi
        o+=[C+q*np.array([math.cos(a0+da*k),math.sin(a0+da*k)]) for k in np.linspace(0,1,n)]
    return np.array(o+[P[-1]])
WY=lambda z:1842+.6477*(z-232)-8.                                    # carpet top on the sloped steel wall behind the seats (underbody model, 29 December, evening)
YC=float(WY(ZF))
TOE=[(574,480),(576.2,416),(706.6,ZF)]
PATH=rnd(TOE+[(YC,ZF),(float(WY(621.)),621.)],(45,70,30))
def dense(P,step=26.):
    o=[P[0]]
    for a,b in zip(P[:-1],P[1:]):
        n=max(1,int(np.ceil(np.linalg.norm(b-a)/step))); o+=[a+(b-a)*k/n for k in range(1,n+1)]
    return np.array(o)
PATH0=PATH; PATH=dense(PATH); _d=np.gradient(PATH,axis=0); _d/=np.linalg.norm(_d,axis=1)[:,None]; NP=np.c_[-_d[:,1],_d[:,0]]   # towards the cabin
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(min(1.,max(0.,(x-a)/(b-a))))
XO=655.
def hump(y,z=190.):                                                  # extra height over the exhaust pipe, passenger side: level with the steel's hump (Z 257) from the toe board on, a straight ramp at the rear end (underbody, 29 December)
    r=min(1.,max(0.,(1203.-y)/222.)); f=264.-z; f=0. if f<=-6 else f if f>=6 else (f+6)**2/24
    return min(74.,f)*r if y>620 else 0.
def humpl(y): return 25.*sm(790,852,y)*sm(1300,1195,y) if y>720 else 0.                                            # over the fuel filter's pocket, driver's side (underbody: steel at Z 209, X 249-333, Y 845-1195); long soft ramps, in photo b02 the mat looks level there
def section(y,z,right,N=34):                                          # top line from the sill inward: list of (x, extra height)
    fl=lambda v:T3.W(min(max(y,612.),1836.),v)
    if y>YC+1 or z>T3.H(min(max(y,612),1836))-34:                    # wall, platform, upper toe board: straight across to the tunnel or the middle piece
        xe=max(109.8,fl(z)) if z<405 else 109.8
        P=np.array([(XO,0.),(xe,0.)]); e=11.*sm(306,332,z)*sm(546,520,z) if right and y>YC+1 else 0.               # lies over the fuel pump cover on the wall, passenger side
        if e>.1: P=np.array([(XO,0.),(445.,0.),(420.,e),(180.,e),(max(160.,xe+2),0.),(xe,0.)])
    else:
        h=hump(y,z) if right else humpl(y); zt=max(T3.seam(y),z+30.,z+h+12 if h>1 else 0); Q=[(XO,0.)]
        if h>1: Q+=[(485.,0.),(345. if right else 352.,h),(fl(z+h)+0.,h)]
        else: Q+=[(fl(z),0.)]
        Q+=[(fl(zt),zt-z)]; q=np.array(Q); d=np.linalg.norm(np.diff(q,axis=0),axis=1)
        if d[-1]<4: q=np.r_[q[:-2],[(fl(zt),zt-z)]] if len(q)>3 else q
        P=rnd(q,(160,120,60)[:len(q)-2] if h>1 else (72,),9)
    s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; L=s[-1]
    t=np.unique(np.r_[np.linspace(0,L,N)]); return np.c_[np.interp(t,s,P[:,0]),np.interp(t,s,P[:,1])]
def carpet(right=False,step=26.,N=34):
    A=[];B=[]; pa=dense(PATH0,step); d=np.gradient(pa,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]; np_=np.c_[-d[:,1],d[:,0]]
    for (y,z),n in zip(pa,np_):
        q=section(y,z,right,N); a=np.c_[q[:,0],np.full(len(q),y),z+q[:,1]]; dx=np.gradient(q,axis=0); dx/=np.linalg.norm(dx,axis=1)[:,None]; m=np.c_[-dx[:,1],dx[:,0]]; m*=np.sign(m[:,1:]+1e-9)
        fl_=abs(n[1])>.97 and y<YC+1
        t=np.where(q[:,0]>360,15.2,5.4) if fl_ else np.full(len(q),13. if y<706 else 5.4)
        k=np.clip(q[:,1]/14,0,1); t=t*(1-k)+5.*k                                                                # thin where it climbs the tunnel
        b=a.copy(); b[:,0]-=m[:,0]*t; b[:,1]-=n[0]*m[:,1]*t; b[:,2]-=(n[1]*m[:,1])*t
        A.append(a); B.append(b)
    A=np.array(A);B=np.array(B)
    if right: A[:,:,0]*=-1; B[:,:,0]*=-1
    return A,B
def top(x,y,right=False,_c={}):                                       # height of the carpet's top at a place on the floor
    if right not in _c:
        from scipy.interpolate import LinearNDInterpolator as LI
        A,_=carpet(right); P=A.reshape(-1,3); k=(P[:,1]<YC-2); _c[right]=LI(P[k][:,:2]*[-1 if right else 1,1],P[k][:,2])
    return _c[right](np.abs(x),y)
def lift(A,d):                                                        # the same grid, d mm above the carpet
    n=np.cross(np.gradient(A,axis=0),np.gradient(A,axis=1)); n/=np.linalg.norm(n,axis=2)[:,:,None]; n*=np.sign(n[:,:,2:]+1e-9); return A+n*d
def tri(A,B):
    import trimesh; n,k=A.shape[:2]; G=np.concatenate([A,B[:,::-1]],1); w=2*k; I=np.arange(n*w).reshape(n,w); F=[]
    for i in range(n-1):
        for j in range(w): p,q,r,s=I[i,j],I[i,(j+1)%w],I[i+1,(j+1)%w],I[i+1,j]; F+=[(p,q,r),(p,r,s)]
    for i,f in((0,1),(n-1,-1)):
        for j in range(k-1): p,q,r,s=I[i,j],I[i,j+1],I[i,w-2-j],I[i,w-1-j]; F+=[(p,r,q)[::f],(p,s,r)[::f]]
    m=trimesh.Trimesh(G.reshape(-1,3),F); 
    if m.volume<0: m.invert()
    return m
if __name__=='__main__':
    for r in(0,1): m=tri(*carpet(bool(r))); print(m.is_watertight,len(m.faces),round(m.volume/1e3),m.bounds.round().tolist()); m.export(f'work/w/e1/o/car{r}.stl')
    m=T3.grid(); print('tunnel',m.is_watertight,len(m.faces),m.bounds.round().tolist()); m.export('work/w/e1/o/tun.stl')
