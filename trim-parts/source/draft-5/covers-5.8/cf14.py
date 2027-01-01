"""Steering column covers of the owner's car: one shape, five photos. x car left, u toward the driver, v up from the joint."""
import numpy as np,cv2,sys,json
sys.path.insert(0,'project/w')
from scipy.optimize import least_squares
from scipy.interpolate import PchipInterpolator,CubicSpline
# name: start, soft range
G=dict(uF=(-25,15),uFu=(-32,15),uC=(95,10),uR=(118,10),   # lower front, upper front at the joint, crease, rim (at the joint)
 w0=(74,4),w1=(75,4),w2=(76,4),w3=(63,6), kF=(0,.25),kC=(0,.25),kR=(0,.25),
 d0=(45,12),d1=(55,12),d2=(60,12),d3=(40,10), n0=(4,1.2),n1=(3.5,1.2),n2=(2.8,.8),n3=(2.4,.25),
 h1=(62,12),h2=(72,12),h3=(60,10),hF=(42,15), m1=(2.4,.5),m2=(2.3,.4),m3=(2.3,.4),
 xP=(62,10),uP=(-10,15),vP=(28,10),sP=(.3,.12),bU=(88,15),mU=(2.1,.5),
 s0=(12,8),s1=(-14,8),us=(60,20), dx=(8,12),du=(85,12),rx=(38,8),ru=(28,8),
 hb=(10,6),uh=(70,12),uw=(25,8),kCl=(0,.25),kFu=(0,.25), xa=(-22,8),xb=(-44,8),ua=(-15,12),ub=(12,12), Ax=(-68,10),Au=(70,20),Bx=(-74,8),Bu=(85,20),
 cx=(0,1.5),cu=(0,15),cv=(0,8), a0=(6,5),a1=(4,4),aC=(0,3),px=(0,.8),pq=(0,.8),wd=(0,3),we=(0,3), p0x=(0,50),p0y=(0,50),p1x=(0,50),p1y=(0,50),p2x=(0,50),p2y=(0,50), cp=(0,2.5),
 jl=(-45,6),jm=(-40,5),ju=(-42,8),zt=(0,8),ins=(0.,.3),fl=(1.5,3),nR=(3.,.8),vj=(40.,6),hu=(48,8),hv=(-43,6),hr=(23.5,3),hq=(23.5,3),wu0=(82,9),wu1=(101,9),wzt=(15,8),wzb=(-17,8),crz=(-32,8))
N=list(G); g0=np.array([G[k][0] for k in N],float); sd=np.array([G[k][1] for k in N],float); m=len(N)
T=np.linspace(0,np.pi,33); ct,st=np.cos(T),np.sin(T); sg=np.sign(ct); ac=np.abs(ct)+1e-9; as_=np.abs(st)+1e-9
def interp(xs,ys,x): return CubicSpline(xs,ys,bc_type='natural')(x)
class TB:
    def __init__(s,f,a,b): s.x=np.linspace(a,b,121); s.y=f(s.x)
    def __call__(s,u): return np.interp(u,s.x,s.y)
class Sh:
    def __init__(s,p):
        d=dict(zip(N,p)); d['uC']=max(d['uC'],d['uF']+40); d['uR']=max(d['uR'],d['uC']+5); s.__dict__.update(d); s.d=d
        s.xs=np.array([s.uF,(s.uF+s.uC)/2,s.uC,s.uR]); s.w=CubicSpline(s.xs[:3],[s.w0,s.w1,s.w2],bc_type='natural')
        s.dd=CubicSpline(s.xs,[s.d0,s.d1,s.d2,s.d3],bc_type='natural'); s.nn=PchipInterpolator(s.xs,[s.n0,s.n1,s.n2,s.n3],extrapolate=True)
        s.hh=CubicSpline([s.uF,(s.uF+s.uC)/2,s.uC],[s.hF,s.h1,s.h2],bc_type='natural'); s.mm=PchipInterpolator(s.xs[:3],[s.m1,s.m1,s.m2],extrapolate=True)
        a,b=min(s.uF,s.uFu)-5,s.uR+5
        for k in('w','dd','nn','hh','mm'): setattr(s,k,TB(getattr(s,k),a,b))
    def W(s,u): u=np.asarray(u,float); wc=s.w(s.uC); return np.where(u<=s.uC,s.w(u),wc+(s.w3-wc)*(u-s.uC)/(s.uR-s.uC))
    def WR(s,u): return s.W(u)+np.interp(u,[s.uF,s.uC,s.uR],[s.wd,s.we,s.we])+s.hb*np.exp(-((u-s.uh)/max(8,s.uw))**2)
    def K(s,u): return np.interp(u,[s.uFu,s.uC,s.uR],[s.kFu,s.kC,s.kR])
    def KL(s,u): return np.interp(u,[s.uF,s.uC,s.uR],[s.kF,s.kCl,s.kR])
    def low(s,u,t=None):
        c,a=(ac,as_) if t is None else (np.abs(np.cos(t))+1e-9,np.abs(np.sin(t))+1e-9); g=sg if t is None else np.sign(np.cos(t)); n=max(1.6,float(s.nn(u))); V,f,nr,D=s.rp(u)
        x=np.where(g<0,(s.WR(u)+s.fl*f*f)*c**(2/nr),s.W(u)*c**(2/n))*g; v=-np.where(g<0,V+(D-V)*a**(2/nr),float(s.dd(u))*a**(2/n)); return np.c_[x,u+s.KL(u)*v,v]
    def rp(s,u): # right side below the joint line: widest at depth V, rounded from there down
        f=np.clip((s.uR-u)/(s.uR-85.),0,1); f=float(f*f*(3-2*f)); D=float(s.dR(u)); V=min(s.vj*f,D-8.); return V,f,max(1.6,float(s.nn(u)))*(1-f)+s.nR*f,D
    def xr(s,u,v): # right half width at level v<0
        V,f,n,D=s.rp(u); b=-v; w=s.WR(u)
        return w+s.fl*f*f*(1-np.cos(np.pi*b/max(V,1e-6)))/2 if b<=V else (w+s.fl*f*f)*(1-min(.9999,(b-V)/(D-V))**n)**(1/n)
    def up(s,u):
        if u<=s.uC: w,h,n=s.W(u),float(s.hh(u)),float(s.mm(u))
        else: f=(u-s.uC)/(s.uR-s.uC); w=s.W(u); h=s.h2+(s.h3-s.h2)*f; n=s.m2+(s.m3-s.m2)*f
        n=max(1.6,n); x=np.where(sg<0,w+s.WR(u)-s.W(u),w)*sg*ac**(2/n); v=h*as_**(2/n); return np.c_[x,u+s.K(u)*v,v]
    def vlow(s,x,u):
        if x>0: n=max(1.6,float(s.nn(u))); q=min(.9999,abs(x)/s.W(u)); return -float(s.dd(u))*(1-q**n)**(1/n)
        V,f,n,D=s.rp(u); q=min(.9999,abs(x)/(s.WR(u)+s.fl*f*f)); return -(V+(D-V)*(1-q**n)**(1/n))
    def pl(s,x,u): v=s.vlow(x,u); return (x,u+s.KL(u)*v,v)
    def vup(s,x,u): n=np.maximum(1.6,s.mm(u)); q=np.minimum(.9999,np.abs(x)/np.where(np.asarray(x)>0,s.W(u),s.WR(u))); return s.hh(u)*(1-q**n)**(1/n)
    def dR(s,u): return s.dd(u)-np.interp(u,[s.uF,(s.uF+s.uC)/2,s.uC,s.uR],[s.a0,s.a1,s.aC,s.aC])
    def panel(s,u,x=0.): f=np.clip((np.asarray(u)-s.uP)/s.bU,0,1); return s.vP+s.sP*(u-s.uP)+s.pq*1e-3*((u-s.uP)*(u-s.uP-60))+s.px*1e-3*((np.asarray(x)**2-2500)*f+1856*(1-f))
    def ucurve(s,k=41):
        a=np.linspace(0,np.pi,k); c,q=np.cos(a),np.sin(a); r=(np.abs(c/(s.xP+12))**s.mU+np.abs(q/s.bU)**s.mU)**(-1/s.mU)
        def f(R): u=s.uP+R*q; p=s.panel(u,R*c); return s.vup(R*c,u-s.K(u)*p)-p
        lo,hi=np.zeros(k),r.copy(); bad=f(r)<0
        for _ in range(18): M=(lo+hi)/2; g=f(M)>0; lo=np.where(g,M,lo); hi=np.where(g,hi,M)
        r=np.where(bad,lo,r); return np.c_[r*c,s.uP+r*q,s.panel(s.uP+r*q,r*c)]
    def frontu(s): # flank front edge: joint corner to the panel's corner
        c=s.ucurve(3); return c[0],c[-1]
    def curves(s):
        lg=lambda pts:np.array(pts,float); us=np.linspace(s.uF,s.uR,15); P0,P1=s.P=s.frontu(); w=s.W(s.uFu); L=lambda a,b,k=9:np.array(a)+np.linspace(0,1,k)[:,None]*(np.array(b)-np.array(a))
        el=[s.pl(s.dx+s.rx*np.cos(a),min(s.du+s.ru*np.sin(a),s.uR)) for a in np.linspace(0,2*np.pi,37)]
        pt=lambda X:lg([X,X]); return dict(tl=pt((w,s.uFu,0)),tr=pt((-w,s.uFu,0)),cl=pt(P0),cr=pt(P1),fl=pt((s.W(s.uF),s.uF,0)),fr=pt((-s.WR(s.uF),s.uF,0)),el=pt((s.W(s.uC),s.uC,0)),lfront=s.low(s.uF),lrim=s.low(s.uR),joint_l=lg([(s.W(u),u,0) for u in us]),joint_r=lg([(-s.WR(u),u,0) for u in us]),lcrease=s.low(s.uC),pA=lg([s.pl(s.Ax,s.Au)]*2),pB=lg([s.pl(s.Bx,s.Bu)]*2),**{'pk%d'%i:lg([s.pl(x,u)]*2) for i,(x,u) in enumerate([(s.xa,s.ua),(s.xb,s.ua),(s.xb,s.ub),(s.xa,s.ub)])},joint_ul=L((w,s.uFu,0),(s.W(s.uF),s.uF,0),3),joint_ur=L((-w,s.uFu,0),(-s.W(s.uF),s.uF,0),3),
          crease=s.up(s.uC),urim=s.up(s.uR),pfront=L(P0,P1),pcurve=s.ucurve(),ffl=L((w,s.uFu,0),P0),ffr=L((-w,s.uFu,0),P1),
          **s.right(lg,us),sl0=lg([s.pl(s.s0,u) for u in np.linspace(s.uF,s.us,9)]),sl1=lg([s.pl(s.s1,u) for u in np.linspace(s.uF,s.us,9)]),slend=lg([s.pl(x,s.us) for x in np.linspace(s.s1,s.s0,5)]),dimple=lg(el))
    def rs(s,u,z,up=True,d=0.): # right flank at level z
        u=np.asarray(u,float); z=np.asarray(z,float); u,z=np.broadcast_arrays(u,z); o=[]
        for a,b in zip(u,z):
            if b>=0: n=max(1.6,float(s.mm(a))); h=float(s.hh(a)); x=s.WR(a)*(1-min(.999,b/h)**n)**(1/n); k=s.K(a)
            else: x=s.xr(a,b); k=s.KL(a)
            o.append((-(float(x)-d),a+k*b,b))
        return np.array(o)
    def right(s,lg,us):
        l=np.linspace; rf=s.rs(l(s.uF,s.wu0,13),s.jl+(s.jm-s.jl)*l(0,1,13),d=s.ins); al=l(0,2*np.pi,49)
        return dict(hole=s.rs(s.hu+s.hr*np.cos(al),np.maximum(s.hv+s.hr*np.sin(al),-.995*float(s.dR(s.hu)))),hup=s.rs(s.hu+s.hr*np.cos(al[:25]),s.hv+s.hr*np.sin(al[:25])),rjf=rf,rfc=lg([rf[0],rf[0]]),rjr=s.rs(l(s.wu1,s.uR,7),l(0,0,7)),rue=s.rs(l(s.uFu,s.uFu,7),l(s.zt,s.ju,7)),trz=s.rs([s.uFu]*2,[s.zt]*2),
          wtop=s.rs(l(s.wu0,s.wu1,7),l(s.wzt,s.wzt,7)),wrear=s.rs(l(s.wu1,s.wu1,7),l(s.wzt,0,7)),wrl=s.rs(l(s.wu1,s.wu1,7),l(0,s.wzb,7)),wfr=s.rs(l(s.wu0,s.wu0,13),l(s.wzt,-45,13)),led=s.rs(l(s.wu0,s.wu1,7),l(s.wzb,s.wzb,7)),rimr=s.rs(l(s.uR,s.uR,9),l(0,-45,9)),crt=s.rs(l(s.wu0,s.wu1,7),l(s.crz,s.crz,7)),crf=s.rs(l(s.wu0,s.wu0,7),l(s.crz,-50,7)))
    def surf(s,which):
        if which=='low': return np.vstack([s.low(u) for u in np.linspace(s.uF,s.uR,18)])
        fl=np.vstack([s.rs([u]*4,np.linspace(-1,-float(s.rp(u)[0])-1,4)) for u in np.linspace(s.uFu,s.uR,12)])
        q=np.vstack([s.up(u) for u in np.r_[np.linspace(s.uF,s.uC,16),np.linspace(s.uC,s.uR,4)[1:]]]); P0,P1=s.P; c=q[(q[:,1]>s.uFu+(P0[1]-s.uFu)*q[:,2]/max(P0[2],1))]
        pn=(c[:,2]>s.panel(c[:,1],c[:,0]))&((np.abs(c[:,0])/(s.xP+12))**s.mU+(np.maximum(c[:,1]-s.uP,0)/s.bU)**s.mU<1); return np.vstack([c[~pn],s.ucurve(21),fl])
def rot(r): return cv2.Rodrigues(np.asarray(r,float))[0]
def pj(c,X): q=np.asarray(X)@rot(c[:3]).T+c[3:6]; return c[6]*q[:,:2]/q[:,2:]+c[7:9]
J=lambda *p:[(285+x/4,100+y/4) for x,y in p]
# photo: curves read from it, and outline directions
from calib import fit
import os; os.chdir('project/w'); _o=fit('b'); os.chdir('project/w/n9'); RF,TF,FF=_o['R'],_o['t']*310,_o['f']
VU=dict(k=2.2,half='up',c=(200,150),C=dict(tl=[(18,131)],tr=[(170,33)],cl=[(54,131)],cr=[(200,31)],el=[(149,256)],pfront=[(56,131),(75,117),(100,100),(125,83),(150,66),(175,49),(198,32)],pcurve=[(62,138),(70,144),(80,150),(90,155),(105,156.5),(120,154),(135,147.5),(150,140),(165,128),(180,113),(190,104),(203,96.5),(218,88),(231,81),(242,70),(250,61)],
  ffl=[(20,131),(30,131.5),(45,132)],joint_l=[(50,160),(80,189),(100,208),(109,217),(132,240),(140,248),(149,255)],crease=[(149,250),(151,232),(155,214),(161,201),(169,187),(180,172),(192,159),(205,146),(270,92),(283,83.5),(292,83)],
  urim=[(178,250),(181,232),(184,212),(191,196),(200,180),(212,163),(225,146.5),(240,130),(258,114),(275,102.5),(290,97.5),(300,98)],ffr=[(171,33),(185,32.3)]),
  S=[(200,31),(215,40),(232,51),(262,61),(275,67),(290,76),(300,87),(308,101),(312,113),(313,124)])
VL3=dict(k=2.2,half='low',c=(200,150),C=dict(lfront=[(94.5,98),(94.5,110),(95,130),(95,145),(96,160),(98,180)],rjr=[(302,207),(312,204.5),(323,201.5)],
  lcrease=[(325.5,203),(327,185),(328,165),(325,145),(320,128),(316,118)],lrim=[(340,195),(339,180),(336,155),(330,130),(320,110)],sl1=[(104,124),(120,119),(135,115),(160,109),(180,104.5),(197,101)],sl0=[(96,106),(130,100.5),(160,96),(190,91),(203,89)],slend=[(197,101),(204,91)],
  dimple=[(211,83),(215,94),(225,100.5),(240,102),(260,99),(275,95),(287,88)],pk0=[(103,125)],pk1=[(104,142)],pk2=[(137,133)],pk3=[(129,120)]),S=[(100,96),(150,89),(200,82),(230,79),(262,75.5),(280,76.5),(292,82),(301,88),(310,97),(320,110),(330,130),(336,155),(339,180)])
VL4=dict(k=2.2,half='low',c=(200,150),C=dict(fl=[(112,247)],lfront=[(112,246),(116,225),(119,207),(122,196),(126,191),(132,186),(140,181.5),(150,179),(170,176.5),(190,174.5),(215,172.5),(253,180.5),(287,181),(300,181.5),(312,183.5),(322,188.5),(328,194.5),(333,201)],joint_l=[(112,246),(105,216),(98,187),(91.5,160),(88,147)],
  sl0=[(192,110),(200,131),(208,152),(215,171)],sl1=[(222,118),(230,133),(240,155),(250,179)],slend=[(198,117),(219,117.5)],dimple=[(145,86),(151,77),(165,71),(212,73),(222,80),(229,90),(232,99),(218,105.5),(190,106.5),(170,105),(150,103),(146,94)],
  pk0=[(257,177)],pk1=[(288,175)],pk2=[(279,154)],pk3=[(250,155)]),S=[(87,130),(90,115),(98,100),(108,90),(120,82),(135,75.5),(150,71),(165,68.5),(185,67),(205,68.5),(220,71),(245,77)])
VJ=dict(k=.9,half='both',c=None,C=dict(tl=J((903,98))*2,trz=J((1482,785))*2,rue=[(658,305),(664,320),(670,335)],hup=[(535,406),(547,397),(560,390),(575,386),(590,388),(600,397)],cl=J((618,180)),cr=J((1130,800)),lfront=J((915,112),(1000,235),(1100,378),(1200,520),(1258,604),(1340,705),(1520,860),(1555,938)),wtop=[(455,411.4),(470,402.9),(485,394.3)],wrear=[(455,411.4),(464,420)],wfr=[(485,394.3),(493,403),(500.7,411.4)],pfront=J((625,180),(700,272),(800,395),(900,517),(1000,640),(1128,798)),pcurve=J((340,345),(290,420),(272,490),(280,560),(300,620),(340,690),(400,760),(480,830),(560,890),(640,935),(740,965),(820,970),(900,950),(1000,900),(1090,835)),
  ffl=J((690,155),(780,128),(880,96)),ffr=J((1160,822),(1250,810),(1380,797),(1478,785)),crease=J((130,640),(250,800),(345,920)),rjr=J((590,1308),(640,1303),(690,1300))),
  S=J((340,345),(200,435),(80,520),(65,600),(150,755),(330,990),(560,1290),(640,1345),(730,1395),(850,1415)))
pc=np.load('c1007b.npy'); W_,H_=2576,1449
C0=np.array((326.7,1023.2,683.5)); AX=np.array((.0818,.9445,.3181)); AX/=np.linalg.norm(AX); XL=np.array((1.,0,0)); XL-=AX*(XL@AX); XL/=np.linalg.norm(XL); YU=np.cross(XL,AX)
U0,V0=120.,-15.   # first guess: where the covers' origin sits on the column
def tilt(s,P): # the pair may sit a little steeper or flatter than the column; turned about the steering wheel end
    P=np.array(P,float); a=np.radians(s.cp); u,v=P[:,1]-120,P[:,2].copy(); P[:,1]=120+u*np.cos(a)+v*np.sin(a); P[:,2]=v*np.cos(a)-u*np.sin(a); return P
def car(s,P): P=tilt(s,P); return C0+np.outer(P[:,0]+s.cx,XL)+np.outer(P[:,1]+U0+s.cu,AX)+np.outer(P[:,2]+V0+s.cv,YU)
def pj7(X):
    q=(X-pc[3:6])@rot(pc[:3]).T; x=q[:,:2]/q[:,2:]; r=(x**2).sum(1,keepdims=True); return pc[6]*x*(1+pc[7]*r)+np.array((W_/2,H_/2))
V7=dict(k=.9,C=dict(hup=[(905.2,388.2),(915.8,383),(926.4,381.8)],wtop=[(845,298),(855,298)],wrear=[(841,307),(841,313)],led=[(858,359),(875.6,364.4)],crt=[(840,387),(867,394)],wfr=[(880.6,320),(879,345),(877,370),(875.6,390)],rjr=[(791,313.5),(805,319),(820,324.5),(836,330.5)],urim=[(789,290),(790,305)]),S=[(810,182),(825,191),(845,207),(860,221),(884,246)])
BK0=np.array([1.001605,-2.178121,1.246695,-328.564677,1485.639429,778.229557,865.318551]); BSD=np.array([.03]*3+[20]*3+[60]); BKK=2048/1210*1.9; BX=int(270*2048/1210)/(2048/1210)
B=lambda *p:[(x/BKK+BX,y/BKK) for x,y in p]
VB=dict(k=1.6,C=dict(rjr=B((268,101),(315,115),(362,129)),wfr=B((470,140),(463,200),(455,260),(445,335)),rjf=B((445,343),(460,347),(477,354),(692,419),(735,435),(770,447),(810,461),(850,475)),hole=B((575,265),(525,292),(495,335),(480,370),(668,310),(680,340),(687,380),(687,425),(675,455),(655,475)),led=B((370,188),(410,202),(453,216)),wrl=B((366,140),(367,180)),crt=B((365,268),(405,277),(443,288)),crf=B((445,300),(442,340),(437,385))),S=B((370,471),(440,491),(515,509)))
def pjB(x,X): q=(X-x[3:6])@rot(x[:3]).T; return q[:,:2]/q[:,2:]*x[6]+np.array((605,454.))
def dline(A,z): # distance of points z to polyline A
    a,b=A[:-1],A[1:]; e=b-a; z=np.asarray(z,float)[:,None]; t=np.clip(((z-a)*e).sum(2)/((e*e).sum(1)+1e-9),0,1); d=(a+t[...,None]*e)-z; r=np.sqrt((d**2).sum(2)); j=r.argmin(1); return d[np.arange(len(j)),j]
def outl(P,Z): # outline points: signed gap along the outline's own normal
    Z=np.asarray(Z,float); c=P.mean(0); g=np.gradient(Z,axis=0) if len(Z)>1 else None; n=np.c_[g[:,1],-g[:,0]]; n/=np.linalg.norm(n,axis=1)[:,None]; n*=np.sign(((Z-c)*n).sum(1))[:,None]
    o=[]
    for z,k in zip(Z,n): 
        t=np.array((-k[1],k[0])); q=P-z; near=np.abs(q@t)<np.ptp(P[:,0])*.06; o.append((q[near]@k).max() if near.any() else 30.)
    return np.array(o)
Vs=[VU,VL3,VL4,VJ]
def split(v): 
    p=g0+v[:m]*sd; q=v[m:m+28].reshape(4,7); return Sh(p),q
def cam(i,q,s=None): 
    return np.r_[q[:6],np.exp(q[6]) if i<3 else FF,(200+(s.d['p%dx'%i] if s else 0),150+(s.d['p%dy'%i] if s else 0)) if i<3 else (1024,768)]
import os as _os
USE=eval(_os.environ.get('USE','(1,1,1,1,1,1)')); OUT=_os.environ.get('OUT','cf8.npy')
def fun(v,full=False):
    s,q=split(v); C=s.curves(); sl,su=s.surf('low'),s.surf('up'); R=[];F={}
    for i,x in enumerate(Vs):
        if not USE[i]: continue
        c=cam(i,q[i],s); 
        for n,z in x['C'].items(): d=dline(pj(c,C[n]),z); R.append((d*x['k']*(.4 if n[:2]=='pk' else 2. if n=='rfc' else 1)).ravel()); F[i,n]=np.linalg.norm(d,axis=1)
        P=pj(c,su if x['half']=='up' else sl if x['half']=='low' else np.vstack([su,sl])); o=outl(P,x['S']); R.append(o*x['k']); F[i,'outline']=o
    if USE[4]:
        for n,z in V7['C'].items(): d=dline(pj7(car(s,C[n])),z); R.append((d*V7['k']).ravel()); F[4,n]=np.linalg.norm(d,axis=1)
        o=outl(pj7(car(s,su)),V7['S']); R.append(o*V7['k']); F[4,'outline']=o
    if USE[5]:
        bx=BK0+v[m+28:m+35]*BSD
        for n,z in VB['C'].items(): d=dline(pjB(bx,car(s,C[n])),z); R.append((d*VB['k']).ravel()); F[5,n]=np.linalg.norm(d,axis=1)
        o=outl(pjB(bx,car(s,sl)),VB['S']); R.append(o*VB['k']); F[5,'outline']=o; R.append(v[m+28:m+35]*2.)
    # the loose pair rests on the floor: its middle stands about half its height above it
    cen=rot(q[3][:3])@np.array((0,40,0.))+q[3][3:6]; fl=lambda P:(RF.T@((np.asarray(P)@rot(q[3][:3]).T+q[3][3:6])-TF).T)[2]; Z0=fl(C['tl']).mean(),fl([(s.W(s.uR),s.uR,0.)]).mean(),fl(C['rue'][-1:]).mean(); hgt=Z0; R.append([(abs((RF.T@(cen-TF))[2])-62)/30]); F['h']=hgt
    R.append([(s.h2-s.h3-6)/1.5])
    if USE[4]: # the column tube's upper end (radius 24.5, to 44 mm) has to fit under the sunken panel
        u=np.array([15.,25,35,44]); y=np.c_[0*u,u,s.panel(np.maximum(u,s.uP),0*u)-2.5]; y=car(s,y)-C0; a=y@AX; h=y@YU; R.append(np.minimum(0,h-26.)/2.5*(np.array([1.,1,1,1])))
    R.append(v[:m]*1.2); R.append([(q[i][6]-np.log(1400))/.35 for i in range(3)])
    return F if full else np.concatenate([np.ravel(r) for r in R])
def start():
    s=Sh(g0); C=s.curves(); P0,P1=s.P; q=[]
    def p3(X,uv,f,cc):
        X=np.array(X,float); uv=np.array(uv,float); K=np.array([[f,0,cc[0]],[0,f,cc[1]],[0,0,1.]]); b=None
        for fl in(cv2.SOLVEPNP_SQPNP,cv2.SOLVEPNP_EPNP,cv2.SOLVEPNP_ITERATIVE):
            try: ok,r,t=cv2.solvePnP(X,uv,K,None,flags=fl)
            except cv2.error: continue
            if ok and t[2]>0:
                o=least_squares(lambda y:(pj(np.r_[y,f,cc],X)-uv).ravel(),np.r_[r.ravel(),t.ravel()],loss='soft_l1',f_scale=4,x_scale=[.05]*3+[20]*3)
                if b is None or o.cost<b.cost: b=o
        return b.x
    w=lambda u:s.W(u)
    q.append(np.r_[p3([P0,P1,(w(s.uFu),s.uFu,0),(-w(s.uFu),s.uFu,0),(w(s.uC),s.uC,0),(0,*s.up(s.uR)[16][1:])],[(55,131),(200,31),(20,131),(171,33),(149,255),(240,130)],1400,(200,150)),np.log(1400)])
    q.append(np.r_[p3([s.pl(s.s1,s.uF),s.pl(s.s0,s.uF),s.pl(s.s1,s.us),(-w(s.uF),s.uF,0),(-w(s.uR),s.uR,0),s.pl(s.dx,s.du)],[(104,124),(95,107),(198,101),(107,221),(325,201),(250,90)],1400,(200,150)),np.log(1400)])
    q.append(np.r_[p3([s.pl(s.s0,s.uF),s.pl(s.s1,s.uF),s.pl(s.s0,s.us),s.pl(s.s1,s.us),(w(s.uF),s.uF,0),(-w(s.uF),s.uF,0),s.pl(s.dx,s.du)],[(216,172),(251,180),(192,110),(222,118),(112,246),(333,210),(190,88)],1400,(200,150)),np.log(1400)])
    q.append(np.r_[p3([P0,P1,(-w(s.uFu),s.uFu,0),(w(s.uFu),s.uFu,0),s.up(s.uC)[28]],J((620,175),(1130,800),(1480,785),(885,95),(585,1300)),FF,(1024,768)),0.])
    return np.r_[np.zeros(m),np.concatenate(q)]
def report(v):
    F=fun(v,True)
    print('view means px',{i:round(float(np.mean(np.concatenate([np.abs(e) for k,e in F.items() if k!='h' and k[0]==i]))),1) for i in range(6) if USE[i]})
    for k,e in F.items(): print(k if k=='h' else '%d %-9s'%k, np.round(e,1) if k=='h' else ('mean %.1f max %.1f '%(np.abs(e).mean(),np.abs(e).max())+str(np.round(e,1).tolist())))
if __name__=='__main__':
    v=start(); xs=np.r_[np.ones(m),np.tile([.05,.05,.05,20,20,20,.1],4)]; lo=np.r_[-3*np.ones(m),v[m:]-np.tile([1.2,1.2,1.2,400,400,900,1.],4)]; hi=np.r_[3*np.ones(m),v[m:]+np.tile([1.2,1.2,1.2,400,400,900,1.],4)]; print('start',(fun(v)**2).sum().round())
    for fs in(8,3): o=least_squares(fun,np.clip(v,lo,hi),bounds=(lo,hi),loss='soft_l1',f_scale=fs,x_scale=xs,max_nfev=40); v=o.x; print('cost',round(o.cost,1),o.nfev)
    s,q=split(v); print({k:round(float(x),2) for k,x in s.d.items()}); print('f',[round(float(np.exp(a[6]))) for a in q[:3]]); report(v); np.save(OUT,v)
