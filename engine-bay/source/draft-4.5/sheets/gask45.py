"""head gasket (outline and holes read off photo 3), core plugs, studs of the head, coolant sensor and fittings of the left side of the head"""
from head45 import *
def fin(k,name,cap=17500,fine=None):
    t=tocar(unman(k));return save(t,name,cap,fine=fine or cap)
def gasket():
    # outline in engine coordinates u, q ; the front end follows the timing case (print reaches past the picture: front edge taken from the head)
    I=[(258,112),(258,158),(238,154.5),(214,144),(193,126.5),(178,108),(172,93),(170,82),(168.4,79),(181.4,79),(176,76.5),(170,69),(167.6,61.5),(-55,61.5)]
    pts=[(U1+59,-103),(U1+59,112),(U1+59,158),(238,154.5),(216.5,144.5),(215.4,79),(183,79),(176,76.5),(170,69),(167.6,61.6),
     (-60,61.6),(-66,65),(-70,75),(-76,78.6),(-87,78.6),(-93,75),(-97,65),(-103,61.6),(-311,61.6),(-314,68),(-321,75.5),(-333.5,78),(-346,75.5),(-353,68),(-356,60),(-367.6,58),
     (-367.6,-59),(-354.5,-61),(-350,-71),(-341,-78),(-333,-79.2),(-324,-78),(-314,-71),(-308,-62.5),(-284,-61.8)]
    for i in(4,3,2,1,0):
        x=97.9-91*i;pts+=[(x-19,-61.6),(x-12.5,-69),(x-7,-74),(x,-75.6),(x+7,-74),(x+12.5,-69),(x+19,-61.6)]
        if i==2:pts=pts[:-7]+[(-103,-61.6),(-97,-69),(-91,-74),(-84,-75.6),(-77,-74),(-71.5,-69),(-65,-61.6),(-58,-63),(-53,-70.5),(-47,-72.4),(-33,-72.4),(-27,-70.5),(-22,-63)]
    pts+=[(171.4,-61.6),(171.4,-103)]
    k=M.Manifold.extrude(M.CrossSection([sm(pts,3.,4)]),1.2).translate((0,0,HB-1.3));cu=[]
    z=lambda x,q,r,n=0:C((x,q,HB-6),(0,0,1),12,r,n=n);zp=lambda p,r=3:prism(sm(p,r),2,HB-6,HB+6)
    cu+=[z(b,0,43.9,120) for b in BORE]+[z(x,s*43.5,5.9) for x in BP for s in(1,-1)]+[z(97.9-91*i,-61,7.) for i in range(5)]+[z(-333,-58,11.6),z(-333.5,58,11.6)]+[z(b+d,q,1.9,20) for b in BORE for d in(-27,27) for q in(50.5,-47.5)]+[z(x,q,2.1,20) for x in BP[1:-1] for q in(22,-23)]
    cu+=[zp([(177,50),(191.5,50),(193.4,58),(192,67),(186,70.5),(180,69),(176.5,62)],4),zp([(-89,56),(-73.5,56),(-72.5,66),(-81,72),(-90,66)],4),z(-74.6,52,3.3),z(178.4,53,3.4),z(-358.6,-25.5,3.),z(-286.6,-49,6.),z(-247.6,-49,6.)]
    cu+=[zp([(201.5,25.5),(244.6,25.5),(244.6,-97.5),(222,-97.5),(214,-90),(204,-80),(201.5,-76)],5),zp([(216,68),(247.5,68),(247.5,146),(226,140),(216,126)],7),z(228,32.6,3.)]
    # the two beads round each bore and the printed seal line are pressed in
    for c in cu:k=k-c
    for b in BORE:k=k+(C((b,0,HB-1.3),(0,0,1),1.35,46.2,n=120)-C((b,0,HB-3),(0,0,1),6,44.1,n=120)-sum([z(x,s*43.5,5.9) for x in BP for s in(1,-1)][1:],z(BP[0],43.5,5.9)))
    return max(k.decompose(),key=lambda x:x.volume())
def rot(o,d,prof,n=72):
    """turned part: prof = (distance along d, radius)"""
    k=M.CrossSection([np.array([(r,a) for a,r in prof],float)]);k=k if k.area()>0 else M.CrossSection([np.array([(r,a) for a,r in prof],float)[::-1]]);k=k.revolve(n)
    d=np.array(d,float);d/=np.linalg.norm(d);x=np.cross(d,(0,0,1)) if abs(d[2])<.9 else np.cross(d,(1,0,0));x/=np.linalg.norm(x);y=np.cross(d,x);return k.transform(np.c_[x,y,d,np.array(o,float)])
def plug(uc,s):return rot((uc,s*66.,128.5),(0,s,0),[(-9.5,0),(-9.5,19.6),(-8.3,20.8),(0,22.45),(1.2,22.2),(1.2,21),(-7.3,18.6),(-7.8,17.6),(-7.8,0)])
def hexn(p,d,af,t,r0=0,r1=0,l=0):
    k=rot(p,d,[(0,0),(0,af*.577),(t,af*.577),(t,0)],n=6)&rot(p,d,[(0,0),(0,af*.53),(t*.14,af*.6),(t*.86,af*.6),(t,af*.53),(t,0)]);return k
def stud(p,d,l0,l1,r=3.9,tp=16):
    """stud: l0 in the metal, l1 outside, threads shown as fine grooves near the end"""
    pr=[(-l0,0),(-l0,r-.6),(-l0+.6,r),(l1-tp,r)]
    for i in range(int(tp/1.25)):a=l1-tp+i*1.25;pr+=[(a+.3,r-.42),(a+.95,r-.42),(a+1.25,r)]
    pr+=[(l1,r-.3),(l1+.7,r-1.),(l1+.7,0)];return rot(p,d,pr,n=28)
if __name__=='__main__':
    k=gasket();print('gasket parts',len(k.decompose()));unman(k).export('work/gask_loc.stl');fin(k,'head-gasket',19400,60000)
    k=sum([plug(*a) for a in PL_[1:]],plug(*PL_[0]));unman(k).export('work/plug_loc.stl');fin(k,'core-plugs',16000)
    a=[stud((x,FL,z),(0,1,0),16,33) for x,z in ST]+[stud((283.5,q,z),(1,0,0),15,27 if i else 30) for i,(q,z) in enumerate(FS)]+[rot((283.5,q,z),(1,0,0),[(-12,0),(-12,5.5),(3.,5.5),(3.6,4.9),(3.6,4.1),(-12,4.1)]) if 0 else rot((283.5,q,z),(1,0,0),[(-12,4.),(-12,5.5),(3.,5.5),(3.6,4.9),(3.6,4.)]) for q,z in((148.4,345.4),(-128,343))]
    k=sum(a[1:],a[0]);unman(k).export('work/stud_loc.stl');fin(k,'cylinder-head-studs',17500,40000)
