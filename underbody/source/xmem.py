"""Front crossmember 31112229040, outer parts: pressed shells, ear for the engine mount, leaning ball joint seat, bolt sleeves.
Outlines and heights read in four small shop photos of the bare part (link in the README), cameras solved by the engine bay thread with this model's plate holes and BMW's 790 mm between the bolts as scale: 2 to 5 mm in plan, about 5 mm in height."""
from lib import *
BOLT=((395.,-68.),(395.,101.))                       # bolts into the frame rail (BMW's alignment sheet)
MA,MP=np.array((323.2,100.4,239.2)),np.array((309.2,70.2,236.9)); MN=np.array((-.285,.058,.957)); MN/=np.linalg.norm(MN)      # engine bay 4.6.6: hole for the mount's bolt, for its pin, normal of the ear
BT=np.array((308.3,28.5,232.)); BU=np.array((25.,10.,-40.)); BU/=np.linalg.norm(BU)      # upper end of the ball joint's bush, direction down to the ball (X 337, Y 40, Z 186)
TOPZ=[(128,184.5),(200,184.5),(266,209),(334,234),(395,247),(440,249)]
LOWZ=[(128,143.5),(150,144),(170,147.3),(235,166),(270,188),(300,209),(330,213.5),(360,215.5),(395,219),(440,226)]      # 10 to 17 mm higher than in the photos from X 300 out, to clear the control arm at its present height
FLAZ=[(128,154),(150,156),(235,178),(270,197),(300,213),(330,217.5),(360,219.5),(395,223),(440,230)]
WALL=[(415,-86),(409,-95),(386,-95),(378,-70),(366,-50),(355,-36),(339,-24),(325,-15),(310,-7),(297,-2),(281,5),(266,11),(247,15),(215,15),(180,11),(128,6),(128,72),(212,74),(249,73),(291,72),(295,58),(302,52),(323,47),(342,54),(376,68),(409,76),(415,70)]
FLAN=[(427,-94),(418,-102),(390,-102),(381,-91),(363,-70),(347,-52),(332,-34),(313,-18),(291,-3),(270,6),(250,12),(219,15),(160,15),(128,12),(128,84),(148,95),(194,90),(232,82),(262,76),(300,77),(330,87),(362,96),(405,100),(421,97),(431,82),(431,-80)]
CHAN=[(426,-36),(395,-44),(375,-34),(356,-17),(336,-6),(319,0),(298,10),(278,21),(250,31),(217,38),(180,43),(128,44),(128,80),(150,90),(194,85),(232,77),(262,71),(302,72),(332,82),(364,91),(405,94),(419,91),(426,80)]
EAR=[(409,76),(412,100),(403,115),(385,119),(360,120),(339,119),(314,115),(297,106),(286,95),(284,80),(292,64),(302,51),(323,45),(342,52),(376,66)]
def prism(lo,hi):      # solid between two smooth height curves over X, all along Y
    from scipy.interpolate import PchipInterpolator as PI
    def c(L):
        if len(L)<4: return [tuple(map(float,p)) for p in L]
        f=PI(*zip(*L)); return [(float(x),float(f(x))) for x in np.linspace(L[0][0],L[-1][0],13)]
    a,b=c(lo),c(hi)[::-1]; w=W('XZ',origin=(0,140,0)).moveTo(*a[0]); w=w.spline(a[1:],includeCurrent=True) if len(a)>4 else w.polyline(a[1:],includeCurrent=True)
    w=w.lineTo(*b[0]); w=w.spline(b[1:],includeCurrent=True) if len(b)>4 else w.polyline(b[1:],includeCurrent=True)
    return w.close().extrude(280).val()
up=lambda L,d:[(x,z+d) for x,z in L]
def arch(P):      # the front edge runs in one sweep: put many points on a smooth curve through the read ones
    from scipy.interpolate import splprep,splev
    i=[k for k,p in enumerate(P) if p in((386,-95),(381,-91),(375,-34))]; j=[k for k,p in enumerate(P) if p in((180,11),(160,15),(180,43))]
    if not i or not j: return P
    i,j=i[0],j[0]; q=np.array(P[i:j+1],float); t,_=splprep(q.T,s=len(q)*1.2,k=3); c=np.array(splev(np.linspace(0,1,22),t)).T
    return P[:i]+[tuple(map(float,p)) for p in c]+P[j+1:]
def plan(P,r=5,off=0):
    P=arch(P)
    if off:
        from shapely.geometry import Polygon as SP; g=SP(P).buffer(off,join_style=2).simplify(.4); P=list(g.exterior.coords)[:-1]
    P=[np.array(p,float)[:2] for p in P]; n=len(P); w=None      # every corner rounded as far as its two edges allow
    for i in range(n):
        a,b,c=P[i-1],P[i],P[(i+1)%n]; u,v_=(a-b),(c-b); lu,lv=np.linalg.norm(u),np.linalg.norm(v_); u/=lu; v_/=lv; h=math.acos(max(-1,min(1,float(u@v_))))/2; d=min(r/math.tan(h),.46*lu,.46*lv); R=d*math.tan(h)
        p,q=b+u*d,b+v_*d; bi=(u+v_); 
        if d<.05 or h>1.55: p=q=b
        w=W('XY').moveTo(*map(float,p)) if w is None else w.lineTo(*map(float,p))
        if d>=.05 and h<=1.55: bi/=np.linalg.norm(bi); m=b+bi*(R/math.sin(h)-R); w=w.threePointArc(tuple(map(float,m)),tuple(map(float,q)))
    return w.close().extrude(400).val()
earz=lambda x,y:MA[2]-(MN[0]*(x-MA[0])+MN[1]*(y-MA[1]))/MN[2]
def slab(t0,t1):       # everything between two planes parallel to the ear; t measured down from its upper face
    pl=cq.Plane(origin=tuple(map(float,MA)),xDir=(0,1,0),normal=tuple(map(float,MN)))
    return W(pl).workplane(offset=-t1).rect(600,600).extrude(t1-t0).val()
def side():
    ax=lambda t:tuple(map(float,BT+BU*t))
    box_=prism(up(FLAZ,0),TOPZ).intersect(plan(WALL,7)); box_=tryfil(box_,4,lambda q:q.edges('>Z')) if 0 else box_
    fl=prism(FLAZ,up(FLAZ,3)).intersect(plan(FLAN,6)); ch=prism(LOWZ,up(FLAZ,1)).intersect(plan(CHAN,7))
    s=fuse(box_,fl,ch)
    # scoop pressed into the top beside the rack's seat
    s=s.cut(cyl((168,8,203),(252,26,222),27))
    # hollow inside: shells 3 mm thick, only outside the middle part
    cav=fuse(prism(up(FLAZ,2),up(TOPZ,-3)).intersect(plan(WALL,4,-3)),prism(up(LOWZ,3),up(FLAZ,2.5)).intersect(plan(CHAN,4,-3))).intersect(box(262,-140,100,440,140,300))
    keep=fuse(cyl((*BOLT[0],190),(*BOLT[0],262),17.5),cyl(ax(-2),ax(20),19))
    s=s.cut(cav.cut(keep))
    # ear for the engine mount: bent sheet over the box, closed toward the middle of the car, open to the rear
    ear=slab(0,3.5).intersect(plan(EAR,8)); rim=slab(0,70).intersect(plan(EAR,8)).cut(plan(EAR,5,-3.2)).cut(poly([(296,105.5),(330,92),(420,84),(420,140),(280,140)],0,400)).intersect(prism(up(LOWZ,2),[(0,300),(500,300)]))
    s=fuse(s,ear,rim)
    # sleeves of the frame bolts: the rail rests on their upper ends
    (x,y),(x2,y2)=BOLT
    s=fuse(s,cyl((x,y,220),(x,y,252),18),cyl((x,y,251),(x,y,264.1),12.5),cyl((x2,y2,238),(x2,y2,258),17),cyl((x2,y2,257.9),(x2,y2,264.1),16,10.5))
    # leaning bush for the stud of the inner ball joint
    s=fuse(s,cyl(ax(0),ax(14),13.5),cyl(ax(4),ax(10),19))
    s=s.cut(cyl((x,y,180),(x,y,224),15.5),cyl((x,y,180),(x,y,300),6.5),cyl((x2,y2,180),(x2,y2,244),15.5),cyl((x2,y2,180),(x2,y2,300),6.5),cyl(ax(-20),ax(60),7.2))
    s=s.cut(box(390,7.5,225,404.5,23,300,6,'|Z'),*[box(a-4,b-4,z-8,a+4,b+4,z+8,.5) for a,b,z in((334,5,234),(266.5,46.5,209))])      # slot and two square holes in the top
    n=lambda p,d:tuple(map(float,np.array(p)+MN*d))
    s=s.cut(cyl(n(MA,-5),n(MA,5),5.5),cyl(n(MP,-9),n(MP,5),4.8))
    # bracket with two holes for the cable clips, on the flange outside
    tab=box(422,-66,227.6,447,-32,229.6,3,'|Z'); s=fuse(s,tab).cut(*[cyl((440,yy,215),(440,yy,235),3) for yy in(-57,-41)])
    return s.cut(box(398,70,263.9,430,110,300),box(300,40,264.3,430,130,300))
