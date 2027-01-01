"""Front end of the console's sides: the leather side flares out by about 17 degrees ahead of the gauges and ends at a seam; ahead of and below the seam lies the plastic side with the diagnostic socket (passenger) or the vent slots (driver).
Measured in the owner's console scan of 27 December (x 1.035); front end, screws and slots from BMW's drawing 00205812, scaled by the seam and by a photo."""
from base import *
import trimesh
from scipy.interpolate import CubicSpline
# frame of the cover, in the car: middle, along (up), across (to the rear), outward
# everything ahead of the shifter is turned toward the driver (console.py, YAW); shapes here are drawn square, then sheared by SH. What was measured on the passenger's side already holds its share, D
KY=math.tan(math.radians(3.5)); wy=lambda x:(lambda t:t*t*(3-2*t))(min(max((-225.-x)/125.,0.),1.)); SH=lambda X,Y:Y-KY*X*wy(Y-1565.); D=KY*140; LAT=lambda Y:KY*max(0.,1165.-Y)           # LAT: ahead of the axis everything also moves toward the passenger
P0=np.array([-140.1,1080.2-D,527.6]); AX=np.array([-.139,-.493,.859]); AY=np.array([.262,.818,.512]); AN=np.array([-.9552,.2958,.0157])
AN/=np.linalg.norm(AN); AX-=AN*(AX@AN); AX/=np.linalg.norm(AX); AY=np.cross(AN,AX)
def yz_(s,t): p=P0+AX*s+AY*t; return p[1],p[2]
KS=1.035; ST=np.array([(-640,129),(-440,120),(-330,110),(-195,101),(-150,95),(-120,91),(120,87),(350,86)],float); _st=CubicSpline(ST[:,0],ST[:,1])
def HO(y,z): return float(_st(np.clip(y-1565,-640,350)))+9-(z-482+140)*23/402.                 # outer face of the leather side as it was
def HL(y,z): return 143.9-LAT(y)-.310*(y-1080.2+D)-.0168*(z-527.6)-.178*8*math.log(1+math.exp(min(40,(z-600)/8)))   # flared part
_kx=lambda x:-136+(x+136)*KS
RAIL=[(-150,0)]+[(_kx(x),z*KS) for x,z in [(-165,1),(-200,6.5),(-243,13.5),(-300,23),(-335,30),(-352,37),(-372,50),(-387,63),(-394,76),(-403,91),(-410,106),(-415,121),(-419,138),(-422,158),(-424.5,180),(-426,200),(-429,218),(-435,238),(-441,256)]]
RY=[(1565+x,482+z) for x,z in RAIL]                                                              # top edge of the leather, Y and Z
def rim(z): return float(np.interp(z,[q[1] for q in RY],[q[0] for q in RY]))
HL0=HL; 
def _smooth(P,n=90,w=7):
    P=np.array(P,float); u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; t=np.linspace(0,u[-1],n); Q=np.c_[np.interp(t,u,P[:,0]),np.interp(t,u,P[:,1])]; k=np.hanning(2*w+3)[1:-1]; k/=k.sum()
    E=np.r_[2*Q[0]-Q[w:0:-1],Q,2*Q[-1]-Q[-2:-w-2:-1]]; return np.c_[np.convolve(E[:,0],k,'valid'),np.convolve(E[:,1],k,'valid')]
RYn=_smooth(RY)
def edge(y,z):                            # distance from the leather's edge
    a,b=RYn[:-1],RYn[1:]; d=b-a; p=np.array([y,z]); u=np.clip(((p-a)*d).sum(1)/(d*d).sum(1),0,1); q=np.linalg.norm(a+d*u[:,None]-p,axis=1); i=int(q.argmin()); c=d[i][0]*(p-a[i])[1]-d[i][1]*(p-a[i])[0]; return float(q[i])*(1 if c>0 else -1)          # negative past the edge
def HL(y,z):                              # outer face of the leather side: as it was at its edge and behind, flared ahead
    h=HO(y,z); a,b=HL0(y,z)-h,1+.55*max(-12.,edge(y,z)); d=(a+b-math.sqrt((a-b)**2+16))/2; return h+3*math.log(1+math.exp(min(60,d/3)))
def HP(y,z): return HL(y,z)-3.75          # plastic side, recessed
def sheet(f,y0,y1,z0,z1,t,sg,ny=17,nz=15): return slab(f,lambda y,z:f(y,z)-t,np.linspace(z0,z1,nz),lambda z:y0,lambda z:y1,sg,ny)      # f(Y,Z)=|X| as a smooth wall of thickness t
SEAM=[(1030-D,690),(1030.5-D,668)]+[yz_(*p) for p in((134,21),(113,24.5),(92,28.5),(74,32),(58,34.8),(42,37),(20,38.4),(0,39.5),(-38,40.5),(-64,43))]+[(a-D*wy(a-1565.),b) for a,b in((1171,469.5),(1200,461.5),(1239,457.5),(1280,452.5),(1330,447),(1392,441))]      # scan up to 58, above that from a photo of a 1999 M Coupe (camera matched on the cover)
def curve(P,n=60):
    P=np.array(P,float); u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; c=CubicSpline(u,P); return c(np.linspace(0,u[-1],n))
SC=curve(SEAM)
def prism(P,sg,x0=60,x1=260): return Solid.make_loft([Wire.make_polygon([Vector(sg*x-LAT(a),SH(sg*x,a),b) for a,b in P],close=True) for x in(x0,x1)],True)
def slab(out,inn,Z,ya,yb,sg,n=13):      # between two surfaces |X|(Y,Z), smooth
    W=[]
    for z in Z:
        y=np.linspace(ya(z),yb(z),n); q=lambda f,v:Vector(sg*f(v,z)-LAT(v),SH(sg*f(v,z),v),z); a=[q(out,v) for v in y]; b=[q(inn,v) for v in y][::-1]
        W.append(Wire([Edge.make_spline(a),Edge.make_line(a[-1],b[0]),Edge.make_spline(b),Edge.make_line(b[-1],a[0])]))
    return Solid.make_loft(W,False)
YB=1300.                                 # from here back the console is as it was
ZL=(436,480,530,570,600,630,655,680,705,737)
def leather(body):
    """cuts the straight front end of the leather sides away and puts the flared ones on"""
    import tempfile,os; p=tempfile.mktemp('.step'); export_step(body,p); b=import_step(p); os.remove(p); b=b if isinstance(b,Solid) else one(b)
    b=one(b-Solid.make_loft([Wire.make_polygon([Vector(x,SH(x,a),c) for a,c in((900,340),(1037-D,340),(1037-D,760),(900,760))],close=True) for x in(-150,150)],True))
    for sg in(-1,1):
        t=slab(lambda y,z:HO(y,z)+14,lambda y,z:HO(y,z)-5.4,(340,480,600,745),lambda z:1000,lambda z:YB,sg); b=one(b-t)
        t=slab(lambda y,z:HO(y,z)+14,lambda y,z:HO(y,z)-5.4,(340,440,520,745),lambda z:1000,lambda z:1389,sg)&prism([(1000,760)]+[tuple(q) for q in SC]+[(1392,330),(1000,330)],sg); b=one(b-t)
        w=sheet(lambda y,z:HL(y,z)-.02,1020,YB+4,440,740,6.,sg)&prism([tuple(q) for q in SC if q[0]<YB+4]+[(YB+4,SC[SC[:,0]<YB+4][-1][1]),(YB+4,float(np.interp(YB+4,[q[0] for q in RY[::-1]],[q[1] for q in RY[::-1]]))-.25)]+[(a-.25,b_-.25) for a,b_ in RY if b_<737 and a<YB+4 and b_>482.5]+[(1036-D,737.5)],sg)
        w=one(w)-prism([(1103,684),(1130,684),(1130,745),(1103,745)],sg,60,110.4); b=one(b+one(w))
    q=[(1042-D,727.5),(1042-D,733.3),(1064-D,733.3),(1064-D,727.5)]; w=HL(1053-D,730)-1.5; b=one(b+Solid.make_loft([Wire.make_polygon([Vector(x-LAT(a_),SH(x,a_),c_) for a_,c_ in q],close=True) for x in(-w,w)],True))      # bar across the top, over the radio
    return b
LOW=((880,917,938,990,1020,1065,1110,1160,1200,1265,1345,1400),(470,460,452,446,440,432,421,413,411,405,399,397))      # lower edge: photo ahead of Y 1065, scan from 1130 back
SCREWS=((103,-43),(89,-152))
YF=893.
def bottom(y,sg,tun):
    x=sg*(HP(y,430)-1.3); p,_,_=tun.ray.intersects_location([[x,y,560.]],[[0,0,-1.]]); z=float(p[:,2].max())+.7 if len(p) else 420.; return max(z,float(np.interp(y,LOW[0],LOW[1])))
def plastic(sg,tun,T=2.6):
    """the plastic side: sg -1 passenger, 1 driver"""
    yb=np.linspace(YF,1388,44); zb=np.array([bottom(y,sg,tun) for y in yb]); zb=np.convolve(np.pad(zb,2,mode='edge'),np.ones(5)/5,'valid'); zb=np.maximum(zb,[bottom(y,sg,tun) for y in yb])
    top=[(YF,542),(984,611),(1010,640),(1024,664)]; S=[q for q in SC if q[1]<664]; d=np.gradient(np.array(S),axis=0); d/=np.linalg.norm(d,axis=1)[:,None]; S=np.array(S)-np.c_[-d[:,1],d[:,0]]*-.45*0+np.c_[d[:,1],-d[:,0]]*np.where(d[:,1:2]<0,1,1)*.45
    o=[(YF,zb[0])]+top+[tuple(q) for q in S if q[0]<1388]+[(1388,S[-1][1])]+[(a,b) for a,b in zip(yb[::-1],zb[::-1])]
    s=sheet(HP,885,1400,392,684,T/.955,sg,22,12)&prism(o,sg); return one(s),o
def side_loc(s,t,sg,up=0.):     # place on the plastic side, z outward
    p=P0+AX*s+AY*t; p[0]=-HP(p[1],p[2]); p+=AN*up; m=np.array([-sg,1,1]); n,x=AN*m,AX*m; _y=p[1]; p[1]=SH(-sg*p[0],_y); o_=p*m; o_[0]-=LAT(_y); return Plane(origin=tuple(o_),x_dir=tuple(x),z_dir=tuple(n)).location
def vents(p,sg): 
    for i in range(4): p-=side_loc(24,-34+i*5.7,sg)*Pos(0,0,-6)*extrude(SlotOverall(28,2.6),12)
    return p
def screws(p,sg):
    for s,t in SCREWS: p-=side_loc(s,t,sg)*Cylinder(2.6,20)
    return one(p)
def beside(sg,g=.8): return sheet(lambda y,z:HL(y,z)+g,880,1190,420,740,90.,sg,14,13)      # room the console's side needs; cut it from what stands beside it
