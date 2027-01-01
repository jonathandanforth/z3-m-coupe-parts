"""4.5: front cover of the camshaft drive (plastic). Drawn from the owner's scan turned into the engine's frame, its inner lines from two photos with solved cameras.
Axes here: t forward along the engine, l to the car's left, u up from the valve cover (t,l,u = 0 at O)."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from sdfkit import *
from scipy.interpolate import PchipInterpolator as PI
from scipy.ndimage import gaussian_filter
F=np.array((0,-.99922,.0396));LE=np.array((.866,0,.5));UE=np.cross(LE,F);UE/=np.linalg.norm(UE);UE=UE if UE[2]>0 else -UE;LE=LE/np.linalg.norm(LE);O=np.array([-123.99235559,-197.93221262,663.92246533])
R3=np.array([F,LE,UE]);car=lambda q:np.asarray(q)@R3+O;loc=lambda x:(np.asarray(x,float)-O)@np.linalg.inv(R3)
SL=[(-217,31),(-212,43),(-205,52),(-196,61),(-186,69.4),(-174.5,77.2),(-173,78.6),(-150,88.4),(-130,96.4),(-113.5,102.4),(-111.5,103.9),(-95,105.2),(-75,106.3),(-55,106.4),(-35,105.6),(-15,104.2),(-8.6,100.9),(-5,100.4),(10,96.6),(30,90.8),(45,85.9),(58,80.5),(66,75),(73,68.5),(80,59.5),(86,49),(91,38),(95.5,27)]
PLAN=[(20,-217),(32,-210),(43,-190),(49,-165),(51,-140),(52,-112),(52.5,-90),(53,-71),(58,-57.5),(71.5,-45.6),(84,-29.5),(86,-21),(85.8,9),(85.2,42.6),(78.5,52.4),(70,63),(53,73),(31,87),(27,90.4),(5,92.4),(-13,94)]
# two photos with solved cameras agree on the front of this line within 2 to 4 mm; the scan had rounded its corners off and bulged them 10 to 12 mm forward
UT=[27,30,44,56,62,65,66,64,60,55.4,51.4,50.4,46.4,44.5,44.4,44.3,44.2,44.1,44,44,44]
FL=[22,25,39,51,57,60,60.5,58,54,49.5,44,42.5,39,37.6,37.3,37.1,37,37,37,37,37]      # floor of the gutter behind the rim
LED=[(-52,20),(-46.5,42),(-42,55),(-36,67.5),(-28,76.5),(-18,82.6),(-7,85.7),(9.8,86.2),(40.8,73.6),(49.5,65),(56.5,56),(60.5,47.5),(63,38),(65,20)]
S44=[(-44,20),(-41,50),(-36.5,68),(-29.5,81),(-20,89.5),(-9,94.8),(6.4,98.),(56.3,81.6),(62.5,76.3),(67.5,68.5),(71,59),(73.5,49),(75,38),(76,20)]
MTH=[(-32,20),(-29.5,41),(-26,51),(-20.5,58.3),(-12,64.2),(2,67.6),(16,66.8),(27,62.4),(35.5,55),(41.5,46.5),(45.5,38),(48.5,30),(51,20)]
C0=(12.,26.)
def polar(pts,sm=True):
    """radius over angle about C0; pchip keeps the two window corners as creases"""
    p=np.array(pts,float)-C0;a=np.unwrap(np.arctan2(p[:,1],p[:,0]));r=np.hypot(*p.T);i=np.argsort(a);return a[i],r[i]
def rad(pts,th,crease=()):
    a,r=polar(pts);A=np.linspace(-.6,np.pi+.6,720)
    # straight lines between the points, then rounded except at the creases
    p=np.array(pts,float);idx=[0]+[i for i in crease]+[len(p)-1];o=[]
    from scipy.interpolate import CubicSpline as CS
    for i,j in zip(idx,idx[1:]):
        q=p[i:j+1];s=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))]
        if len(q)<3:o.append(np.linspace(q[0],q[-1],40)[:-1])
        else:o.append(CS(s,q)(np.linspace(0,s[-1],160))[:-1])
    c=np.r_[tuple(o)+(p[-1:],)]-C0;aa=np.arctan2(c[:,1],c[:,0]);aa=np.where(aa<-1.2,aa+2*np.pi,aa);rr=np.hypot(*c.T);k=np.argsort(aa);return np.interp(th,aa[k],rr[k]).astype('f4')
SLP=np.array(SL,float)
def Sl(l):return np.interp(l,*SLP.T)
SREF=[(-217,31),(-205,52),(-186,69.4),(-173,78.6),(-150,88.4),(-130,96.4),(-111.5,103.9),(-95,105.2),(-75,106.3),(-55,106.4),(-35,105.6),(-14.5,103.9),(9.9,103.5),(30,97.8),(45,92.9),(58,87.5),(66,82),(73,75.5),(80,66.5),(86,56),(91,45)]
WS=[(-217,5.),(-60,5.),(-42,3.),(-20,1.3),(100,1.2)];WO=[(-217,33.2),(-50,33.2),(-30,35.5),(0,38.2),(100,38.2)]       # front wall: steep beside the dome in both photos (the scan had filled the gutter)
WN=np.array((.08,-.04,1.));WN/=np.linalg.norm(WN);LOW=np.array((48.5,-58.,57.))          # lower bolt: its washers look 0.7 as wide as high in both photos, so it stands along the engine's own upright, like the upper one
UBA=R3@(lambda a:a/np.linalg.norm(a))(.10*F+.06*LE+.99*UE);UBS=loc((-79.,-215,741.))
LBA=np.array((.017,-.693,.721));LBS=np.array((22.6,-209.5,48.9))
def solid(P,d=None):
    """outer skin as a full body"""
    t,l,u=P[...,0],P[...,1],P[...,2]
    top=inpoly(l,u,SL+[(95.5,-60),(-217,-60)])
    m=np.interp(l,*np.array(WS).T).astype('f4');sr=np.interp(l,*np.array(SREF).T).astype('f4');wo=np.interp(l,*np.array(WO).T).astype('f4');wall=(t-wo-(sr-u)/m)*m/np.sqrt(1+m*m)
    main=smax(top,wall,.7);main=smax(main,-smax(61.5-l,45.5-t,3),1.)       # the gutter to the left of the dome
    th=np.arctan2(u-C0[1],l-C0[0]);th=np.where(th<-1.2,th+2*np.pi,th);r=np.hypot(l-C0[0],u-C0[1])
    r44,r71,rM=rad(S44,th,(6,7)),rad(LED,th,(7,8)),rad(MTH,th)
    a=(t-44)/28.;R1=r44+(r71-r44)*a;R2=r71+(rM-r71)*(t-72)/13.5
    g1=np.sqrt(1+((r71-r44)/28.)**2);g2=np.sqrt(1+((rM-r71)/13.5)**2)
    d1=(r-R1)/g1;d2=(r-R2)/g2;dome=smax(smax(d1,d2,.5),36.-t,.5);dome=smax(dome,20-u,2);dome=smax(dome,top,.3);dome=dome if d is None else smax(dome,d+2.6,.5)
    main=smin(main,dome,1.4)
    return main,dome,top
def field(P):
    t,l,u=P[...,0],P[...,1],P[...,2]
    # plan outline of the rim, drafted outward towards its lower edge
    D,T,s=poly2(t,l,PLAN);d=np.where(s>0,-D,D) if SIDE>0 else np.where(s>0,D,-D);ut=np.interp(T,np.arange(len(UT)),UT).astype('f4');fl=np.interp(T,np.arange(len(FL)),FL).astype('f4')
    d=np.where(t<-13,l-94.,d)
    d=d-.1*np.clip(ut-u,0,25)
    main,dome,top=solid(P,d);main=smax(main,d,.8)                                   # nothing stands past the rim
    # bosses under the bolts, cup of the upper pocket
    q=P-LOW;a=q@WN.astype('f4');rr=np.sqrt(np.maximum((q*q).sum(-1)-a*a,0));boss=smax(rr-13.4,a-1.2,1.2);main=smin(main,smax(boss,-22-a,1),1.6)
    q=P-LBS.astype('f4');a2=q@LBA.astype('f4');r2=np.sqrt(np.maximum((q*q).sum(-1)-a2*a2,0));b2=smax(smax(r2-12.6,a2-.2,1.),-9-a2,1);main=smin(main,b2,2.)
    q=P-UBS.astype('f4');a3=q@UBA.astype('f4');r3=np.sqrt(np.maximum((q*q).sum(-1)-a3*a3,0))
    fd=np.array((1.,0,0))-UBA*UBA[0];fd/=np.linalg.norm(fd);sd=np.cross(UBA,fd);f3=q@fd.astype('f4');s3=q@sd.astype('f4')
    pocket=smax(np.minimum(r3-16.6,np.maximum(np.maximum(abs(s3)-15.6,-f3),f3-17.5)),-a3,1.2)                    # U-shaped, open to the front
    ucup=np.minimum(r3-19.6,np.maximum(np.maximum(abs(s3)-18.6,-f3),f3-20.5));cup=smax(np.maximum(ucup,-3.-a3),top,1.0)
    inner=main+TH                                              # inner skin
    gut=smax(d+.4,u-fl,1.5)                                    # solid under the gutter floor
    full=smin(main,gut,1.8);full=np.minimum(full,cup);full=smax(full,-pocket,1.2)
    fin_=smax(main+TH,-0*t-1e3,1);fi=np.minimum(main+TH,np.maximum(d+3.0,u-fl+2.8));fi=np.maximum(fi,-(np.maximum(ucup,-3.-a3)))    # keeps the cup's wall
    shell=np.maximum(full,-fi)
    rim=smax(smax(abs(d+1.5)-1.5,u-ut,.9),-(u-(ut-15.5)),.9);rim=np.where(T<8,np.maximum(rim,ut-13-u),rim)
    b=smin(shell,rim,1.2)
    # gussets across the gutter at the left, fin beside the dome
    for lg in(-150,-128,-104,-81):
        g=np.maximum(np.maximum(np.maximum(abs(l-lg)-1.1,main-6),36.-t),np.maximum(np.maximum(d+1,-main-1.5),u-ut-.5+(d+3)*1.1));b=smin(b,g,.8)
    b=smin(b,np.maximum(np.maximum(abs(l+39.5)-1.1,np.maximum(d+1,-main-1.5)),u-ut-2.5),.8)
    # mouth, then its three fins that stand on the rim
    mt=inpoly(l,u,[(x,y) for x,y in MOUTH]);mt=np.maximum(np.maximum(mt,t-200),np.maximum(68-t,d+2.9));b=smax(b,-mt,1.0)
    for lf,ua in((-10.2,62.),(10.6,67.),(29.8,60.5)):
        ln=(l-lf)*1.-(t-90)*-.09*0;f=np.maximum(abs(ln)-1.1,np.maximum(np.maximum(d+.6,79.5-t),np.maximum(u-(ut+1.+np.clip((95-t),0,40)*1.05),u-ua)));f=np.maximum(f,ut-9-u);b=smin(b,f,.8)
    floor=np.maximum(np.maximum(abs(u-(ut-9.5))-1.2,d+1),78-t);floor=np.maximum(floor,abs(l-10)-37);b=smin(b,floor,1)
    low=np.where(T<8,ut-11,ut-15.5);b=np.where(t>8,smax(b,low-u,.8),b)
    # bolt holes, rear edge
    b=np.maximum(b,-(rr-3.7));b=np.maximum(b,-(r2-3.7));b=np.maximum(b,-np.maximum(r3-3.7,a3-8))
    tr=np.where(l<-15,-58,-60);tr=np.where(l>66,-12,tr);b=np.maximum(b,tr-t)
    b=np.maximum(b,np.where(t<18,(Sl(l)-26 if 0 else -1e3),-1e3))
    # thin raised ribs on the outer left side
    return b
TH=3.0;SIDE=1
MOUTH=[(-24.5,20),(-24.3,48),(-21.5,54.5),(-15,60.6),(-6,64.6),(4,66.3),(15,65.6),(25.5,61.5),(33,55.3),(38.5,48.4),(42.5,41.),(44,20)]
def build(h=.7,sg=.42,fine=60000,cap=17500):
    global SIDE
    # which side of the plan line is outside
    P=np.array([[[(120.,0,40)]]],'f4');D,T,s=poly2(P[...,0],P[...,1],PLAN);SIDE=-1 if s.ravel()[0]<0 else 1;SIDE=1 if s.ravel()[0]<0 else -1
    G,lo,n=grid((-64,-222,14),(104,96,112),h);f=field(G);f=np.clip(f,-6,6);f=gaussian_filter(f,sg/h);m=mesh(f,lo,h,n);m=polish(m,f,lo,h,n);print('raw',len(m.faces),m.is_watertight)
    m.vertices=car(m.vertices)
    if m.volume<0:m.invert()
    return m
if __name__=='__main__':
    h=float(sys.argv[1]) if len(sys.argv)>1 else .8;m=build(h);save(m,'timing-cover',fine=60000)
