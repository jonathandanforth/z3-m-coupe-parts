"""Draft 3, right side ahead of the control unit box: wiring, A/C pipe, secondary air valve. Read from the scan."""
from sc import *
from preg import *
DK='#3a3b3f';RB='#2f3034';ZN='#cfcdc4';YE='#e8c11c'
W3=lambda p:[tuple(map(float,q)) for q in p]
def resamp(p,n):
    e=cq.Edge.makeSpline([V(*q) for q in p]);return [np.array(e.positionAt(i/(n-1)).toTuple()) for i in range(n)],[np.array(e.tangentAt(i/(n-1)).toTuple()) for i in range(n)]
def side(p,off,n=26,up=0):
    """path moved sideways in plan by off (function of 0..1 or a number)"""
    P,Tn=resamp(p,n);o=[]
    for i,(q,t) in enumerate(zip(P,Tn)):
        s=np.cross((0,0,1),t);s/=np.linalg.norm(s);k=off(i/(n-1)) if callable(off) else off;o.append(tuple(q+s*k+np.array([0,0,up])))
    return o[::2]+([o[-1]] if n%2==0 else [])
def bx(c,d,n,L,w,h,r=0):
    """box at c: length L along d, thickness h below c along n"""
    n=unit(n);d=np.array(d,float);d=unit(d-n*(d@n));b=cq.Workplane(cq.Plane(origin=tuple(np.array(c,float)-n*h),xDir=tuple(d),normal=tuple(n))).rect(L,w).extrude(h);return fil(b,r) if r else b
_sh={}
def lay(path,r,skip=0):
    """lift a path so that a cable of radius r lies on the right inner fender instead of in it"""
    if 'f' not in _sh:
        import trimesh;from scipy.interpolate import LinearNDInterpolator as LI
        m=trimesh.load(os.path.dirname(os.path.abspath(__file__))+'/sheets/front-apron-right.stl');k=m.face_normals[:,2]>.05;i=np.unique(m.faces[k]);_sh['f']=LI(m.vertices[i,:2],m.vertices[i,2])
    f=_sh['f'];o=[]
    for i,(x,y,z) in enumerate(path):
        q=np.array([[x+a*r,y+b*r] for a,b in((0,0),(.7,0),(-.7,0),(0,.7),(0,-.7))]);h=f(q);h=h[np.isfinite(h)]
        o.append((x,y,z if i>=len(path)-skip or not len(h) else max(z,float(h.max())+r*.75)))
    return o
HP=[(-706,196,740),(-702,172,741),(-694,136,742),(-687,100,741),(-680,60,736),(-672,20,734),(-662,-20,733),(-652,-42,729),(-640,-62,720),(-622,-90,703),(-600,-118,689),(-577,-138,670),(-552,-152,651),(-522,-163,628),(-497,-166,609),(-474,-164,592)]
HP=lay(HP,5.5)
def sp(a,b,c):
    """spread of the three conduits along the run"""
    return lambda t:np.interp(t,[0,.12,.3,.42,.55,.66,1],[a*.9,a*.8,a,a*1.25,a*.85,a*.75,a*.7])
@part('right-harness','Wiring harness on the right inner fender',A6,DK,'corrugated plastic conduit','detailed',SN,note='Three conduits in one file.')
def _():return compound([tube(side(HP,sp(-8.6,0,0)),4.1),tube(side(HP,0,up=1.2),4.1),tube(side(HP,sp(8.6,0,0)),4.1)])
@part('right-harness-sleeve','Sleeve where the right harness enters the body',A6,'#33343a','corrugated plastic','detailed',SN)
def _():
    q=lay([(-526,-162,630),(-508,-166,617),(-490,-166,605),(-470,-164,591),(-457,-163,576),(-448,-163,556)],10,2);return coilhose(q,11.2,4,1.1)
@part('right-harness-straps','Straps of the right harness',A6,'#4a5163','plastic','detailed',SN,note='Two pieces in one file.')
def _():
    o=[]
    for c,d in(((-685,94,749),(.96,.28)),((-650,-39,741),(.97,-.12))):
        d=np.array([*d,0]);t=np.cross((0,0,1),d);b=bx(c,d,(0,0,1),33,13,14,3);b=cut(b,bx(np.array(c)+t*0+np.array([0,0,-6]),d,(0,0,1),29,14,20));b=fuse(b,bx(np.array(c,float)+d*16,d,(0,0,1),9,9,11,2),bx(np.array(c,float)+(0,0,1.2),d,(0,0,1),30,3,2));o.append(big(b))
    return compound(o)
@part('right-harness-tag','White label on the right harness',A6,'#e9ebee','printed tape','detailed',SN)
def _():
    P=[(-705,186,741.2),(-701,170,742.2),(-696,150,742.5)];return cq.Workplane(cq.Plane(origin=P[0],xDir=(1,.25,0),normal=tuple(np.array(P[2])-P[0]))).rect(23,12).rect(21.8,10.8).extrude(33)
@part('right-harness-loop','Loose loop of thin cable on the right harness',A6,DK,'cable','detailed',SN)
def _():return tube([(-530,-160,638),(-525,-176,629),(-521,-192,616),(-517,-203,606),(-511,-202,602),(-505,-191,604),(-497,-180,608),(-491,-171,609)],2.7)
NG=unit((.85,-.55,1));GC=np.array([-452,-163,577.])
@part('body-grommet-right','Grommet of the right harness',A6,RB,'rubber','detailed',SN,note='The part behind the sheet is guessed.')
def _():return rev(GC,NG,[(17,-10),(21.5,-10),(22,-3),(22,0),(27,0),(29,2),(28,5),(23,6.5),(17,5)])
@part('body-grommet-cables','Yellow and black cables around the grommet',A6,'#e3b21a','cable','detailed',SN,note='Read as cable wound round the grommet; the scan shows only the visible side.')
def _():
    x,y,n=frame(NG,(1,0,0));o=[]
    for r,h,a0,a1 in((19.5,7.4,-85,80),(15.6,8.4,-70,62)):o.append(tube([tuple(GC+x*r*math.cos(t)+y*r*math.sin(t)+n*(h+1.2*k)) for k,t in enumerate(np.radians(np.linspace(a0,a1,9))/1)],2.4))
    return compound(o)
NP=unit((.9,-.95,1.05))
@part('body-plug-right','Rubber plug in the right inner fender',A1,'#4a4c4c','rubber','detailed',SN)
def _():return rev((-505,-133,640),NP,[(0,-7),(10,-7),(11.4,-3.5),(11.4,0),(15,0),(15.4,1.2),(13,2.6),(7,3.4),(0,3.6)])
GN=unit((0,-.85,1));GS=np.array([-588,-88,705.])
@part('ground-stud-right','Ground stud on the right inner fender',A6,YE,'painted steel','detailed',SN)
def _():return fuse(hexb(GS,GN,13,8,fl=21,flh=2.4),threads(GS+GN*7.5,GN,3.9,11))
@part('ground-wire-right','Ground wire on the right inner fender',A6,'#8a5f43','cable','detailed',SN)
def _():return tube([(-579.5,-96,702),(-573,-104,697),(-566,-114,690),(-561,-126,681),(-561,-136,672.5),(-566,-143,666.5)],2.1)
@part('ground-terminal-right','Cable lug of that ground wire',A6,'#b9c4d6','tinned copper','detailed',SN)
def _():
    d=unit(np.array([.6,-.75,-.55]));x=unit(d-GN*(d@GN));r=cut(cyl(GS+GN*8.2,GN,1.6,8.5),cyl(GS+GN*7,GN,4,4));k=bx(GS+GN*9.8+x*11,x,GN,12,6,1.6);return big(fuse(r,k,tube([tuple(GS+GN*9+x*14),tuple(GS+GN*8.6+x*19)],3.1,spline=False)))
# --- plug stack behind the right headlight
@part('right-sensor-branch','Branch from the right harness to the plugs',A6,DK,'cable','detailed',SN)
def _():return tube([(-572,-147,664),(-584,-150,668),(-596,-152,671),(-604,-152,672)],3.6)
@part('right-headlight-plug','Plug behind the right headlight',A6,RB,'plastic','detailed',SN)
def _():
    d=unit((-.08,-.86,-.5));n=unit((0,-.5,.86));c=np.array([-608,-172,674.]);b=bx(c,d,n,52,15,15,2)
    b=fuse(b,bx(c-d*19+n*1.6,d,n,13,17.5,17,1.5),bx(c+d*6+n*1.2,d,n,3,16.5,16,.6),bx(c+n*2.4-d*6,d,n,20,5,3,.8));return big(b)
@part('right-headlight-plug-boot','Rubber boot below that plug',A6,'#4a4e57','rubber','detailed',SN)
def _():return coilhose([(-610,-195,652),(-611,-208,644),(-616,-222,638),(-624,-236,634),(-632,-246,632)],8.6,4.6,1.4)
@part('right-ribbed-cable','Ribbed cable beside the plug',A6,'#585a58','plastic','detailed',SN)
def _():return coilhose([(-598,-154,672),(-598,-170,662),(-595,-188,649),(-592,-205,637),(-588,-219,627)],4.6,3.1,1.1)
@part('right-headlight-socket','Bulb connector of the right headlight',A6,'#6b6f70','plastic','detailed',SN,note='The lower half is hidden.')
def _():
    n=unit((.35,-.35,1));b=bx((-591,-268,628),(.75,-.66,0),n,34,22,26,3);b=fuse(b,bx((-606,-250,634),(.75,-.66,0),n,22,15,18,3),bx((-586,-272,630),(.75,-.66,0),n,14,14,6,1.5));return big(b)
@part('right-headlight-wires','Wire loop at the right headlight connector',A6,DK,'cable','detailed',SN,note='Two wires in one file.')
def _():return compound([tube([(-592,-256,628),(-582,-255,625),(-573,-260,618),(-568.5,-270,610),(-570,-282,602),(-576,-290,597)],1.9),tube([(-597,-259,629),(-587,-259.5,627),(-578,-264,620),(-574,-273,612),(-575,-283,604)],1.9)])
@part('fender-knob-right','Rubber stop on the right fender edge',A1,RB,'rubber','detailed',SN)
def _():
    n=unit((.05,-.25,1));c=np.array([-676,-205,671.]);return rev(c,n,[(0,-6),(5,-6),(5,0),(13.5,0),(15,2.5),(14.4,7),(11,10.5),(6,12),(0,12.4)])
# --- A/C and air
@part('ac-line-hose','Rear hose of the air conditioning line, right',A3,'#b99f70','rubber hose','detailed',SN,note='Its rear end is hidden.')
def _():return tube([(-386,96,653),(-383,70,641),(-381,45,626),(-377,20,613),(-374,0,602),(-377,-18,590),(-384,-38,566),(-389,-56,536),(-392,-76,508)],10.4)
@part('ac-line','Aluminum pipe of the air conditioning line, right',A3,'#d9d8d2','aluminum','detailed',SN)
def _():
    q=lay([(-392,-74,510),(-393,-92,502),(-392,-120,495),(-391,-160,489),(-389,-200,485),(-388,-250,480.5),(-388,-284,478.5),(-384,-305,478),(-376,-326,478),(-370.5,-341,477.5),(-370.5,-354,476),(-377,-364,473),(-390,-369,469),(-415,-372,469),(-438,-375,469)],7.8,6);a=np.array(q);z=a[:,2].copy()
    for _ in range(3):z[1:-1]=np.maximum(z[1:-1],(z[:-2]+2*z[1:-1]+z[2:])/4)
    return tube([(x,y,h) for (x,y,_),h in zip(q,z)],7.8)
@part('ac-line-sleeve','Black sleeve on that pipe',A3,'#4a4a3c','foam rubber','detailed',SN)
def _():return tube([(-388.4,-222,483),(-388,-250,480.5),(-388,-279,478.8)],11.6,8,spline=False).translate((0,0,1.5))
@part('ac-line-plug','Plug beside the air conditioning line',A6,RB,'plastic','approximate',SN,note='In deep shade in the scan; a plain block with its cable.')
def _():
    b=bx((-399,-112,512),(.9,-.3,-.2),(-.5,0,1),34,20,17,2.5);return big(fuse(b,tube([(-398,-118,502),(-410,-126,512),(-418,-140,530),(-424,-154,543),(-430,-162,552)],4)))
VC=np.array([-347,-37,627.]);VN=unit((-.24,.02,1))
@part('secondary-air-valve','Cap of the secondary air valve',A4,'#55584f','plastic','detailed',SN,note='Read as the secondary air valve from its place.')
def _():
    b=rev(VC,VN,[(0,-15),(29,-15),(31.5,-12),(32,-4),(29.5,-.4),(25,1),(12,2),(0,2.3)]);return big(fuse(b,rev(VC-VN*20,VN,[(0,0),(20,0),(20,6),(0,6)])))
@part('secondary-air-valve-body','Body of the secondary air valve',A4,'#cbbd98','plated steel','detailed',SN,note='The lower half is hidden and guessed.')
def _():
    b=rev(VC-VN*28,VN,[(0,-26),(17,-26),(20,-12),(24,-4),(31,0),(33,2),(33,5),(30,8),(0,8)]);x,y,n=frame(VN,(1,0,0))
    for a in(75,-60,200):
        d=x*math.cos(math.radians(a))+y*math.sin(math.radians(a));b=fuse(b,hexb(VC-VN*21+d*33.5,VN,8,5,fl=12,flh=1.4),cyl(VC-VN*28+d*33.5,VN,8,7))
    return big(b)
@part('secondary-air-hose','Hose behind the secondary air valve',A4,'#6f7271','rubber','detailed',SN)
def _():return tube([(-352,88,625),(-351,66,611),(-351,44,600),(-349,22,592),(-348,4,589),(-347,-14,590)],15,12.4)
@part('secondary-air-elbow','Ribbed elbow of the secondary air hose',A4,'#7d745e','rubber','detailed',SN)
def _():return coilhose([(-376,112,659.5),(-358,109,646),(-338,106,631),(-320,103,619),(-306,101,612)],19.5,7.5,2.2)
@part('woven-hose','Hose in a woven heat sleeve',A4,'#c9c1bd','woven glass sleeve','detailed',SN,note='The weave is left plain.')
def _():return tube([(-386,-44,552),(-380,-62,540),(-368,-84,527),(-355,-108,514),(-342,-134,501),(-329,-158,487),(-318,-174,474)],16.2,13)
@part('woven-hose-clamp','End clamp of the woven hose',A4,'#5b5256','steel','detailed',SN)
def _():
    d=unit((11,-16,-13));return cut(rev(np.array([-326,-162.5,484]),d,[(16.4,-6),(17.6,-6),(17.6,-4.6),(18.4,-4),(18.4,4),(17.6,4.6),(17.6,6),(16.4,6)]))if 0 else rev(np.array([-326,-162.5,484.]),d,[(16.4,-6),(17.6,-6),(17.6,-4.6),(18.4,-4),(18.4,4),(17.6,4.6),(17.6,6),(16.4,6)])
@part('horn','Horn behind the right headlight',A6,'#8a6f69','painted steel','approximate',SN,note='Only its rear face shows in the scan.')
def _():
    n=unit((.3,.25,1));c=np.array([-450,-336,462.]);x,y,_n=frame(n,(1,0,0));b=rev(c,n,[(0,-34),(26,-34),(37,-20),(39,-14),(39,-10),(36,-8),(26,-4),(14,-1),(0,0)])
    k=[]
    for i in range(3):
        a=np.radians(np.linspace(i*120,i*120+230,14));rr=np.linspace(10,33,14);k.append(tube([tuple(c+x*r*math.cos(t)+y*r*math.sin(t)+n*(np.interp(r,[0,14,26,36],[0,-1,-4,-8])+.2)) for r,t in zip(rr,a)],1.3))
    return big(fuse(b,*k,hexb(c-n*2,n,13,7,fl=19,flh=2)))
# --- cables between the tower and the engine
@part('engine-loom-right','Two cable conduits behind the right strut tower',A6,'#5b6068','corrugated plastic conduit','detailed',SN,note='Two pieces in one file.')
def _():return compound([tube([(-353,172,652),(-354,190,664),(-357,210,682),(-357,232,694),(-352,252,705),(-346,274,722),(-339,298,741),(-330,322,755)],7.6),tube([(-368,186,680),(-369,206,694),(-368,228,701),(-364,250,707),(-359,270,722),(-352,290,740),(-344,312,756)],6.4)])
@part('engine-loom-right-tag','White label on the right conduits',A6,'#e9ebee','printed tape','detailed',SN)
def _():
    d=unit((6,24,17));n=unit((0,-.55,.8));return bx((-357.5,253,717),d,n,25,27,19,3).cut(bx((-357.5,253,715.8),d,n,30,24.6,16.6,2.4))
@part('engine-loom-right-bellows','Ribbed conduit beside the right cam cover',A6,'#b7bcc2','plastic','detailed',SN)
def _():return coilhose([(-338,192,622),(-341,176,625),(-341,160,628),(-338,146,629),(-333,132,630),(-326,118,632)],8,7.4,2.6)
@part('duct-bellows','Ribbed boot between the cable duct and the control unit box',A6,'#7c8087','rubber','detailed',SN)
def _():return coilhose([(-348,536,758),(-343,510,765),(-337,482,763),(-328,452,753),(-314,424,748),(-294,404,748),(-268,392,752)],23.5,8,3)
@part('duct-hose','Thick conduit from the cable duct to the control unit box',A6,'#8b9098','plastic','detailed',SN)
def _():return tube([(-262,362,766),(-284,354,765),(-306,346,763),(-324,337,761),(-340,324,762),(-354,308,760),(-364,290,756)],9.2)
@part('ground-cable-rear-right','Ground cable behind the right strut tower',A6,'#4b4650','cable','detailed',SN)
def _():return big(fuse(tube([(-662,150,722),(-650,141,718),(-638,137,717),(-624,135,722),(-612,135,728)],5),cyl((-616,135,726),(1,0,.5),9,6.2)))
@part('ground-stud-rear-right','Stud and lug of that ground cable',A6,'#c9b79a','plated steel','detailed',SN)
def _():
    n=unit((0,-.3,1));c=np.array([-603,138,729.]);b=fuse(cyl(c,n,2,10),hexb(c+n*2,n,10,6,fl=15,flh=1.5),cyl(c,n,14,3));return big(fuse(b,bx(c+(-3,8,2),(.2,1,0),n,18,9,2)))
@part('tower-bracket-right','Slotted bracket behind the right strut tower',A1,YE,'sheet steel','detailed',SN,note='Its foot is hidden.')
def _():
    n=unit((-.55,.3,1));c=np.array([-428,126,731.]);u=unit((.75,-.6,0));f=VF(c,n,u);b=f.poly([(-30,-9),(28,-11),(32,8),(24,15),(-20,16),(-31,8)],-2.5,0,3)
    for x in(-15,6):b=cut(b,f.poly([(x-6,-4),(x+6,-4),(x+6,6),(x-6,6)],-6,3,1.5))
    return big(b)
