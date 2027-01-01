"""Door sill cover, front and back. Shape measured from eight photos of a loose pair from a Z3 roadster (51 47 8 397 501 and 502), all six views solved together to 1 to 4 pixels, and scaled and placed by photos of a roadster's open doors: strip 731 mm long from Y 1022 to 1753, cover Y 1016 to 1857, X 654 to 769, about 5 mm. The M Coupe's own cover (51 47 2 493 807) shows the same outline in photos of a 1999 M Coupe; its insert is ribbed, with M stripes and the word coupe."""
from base import *
from build123d import Text
from scipy.interpolate import PchipInterpolator as Pc
A='Floor and carpets' if 0 else None
Z0=323.6; YB=1757.; R_=100.                       # flat top, where the rear end starts to climb, radius of the climb
TH=2.6
# stations: straight run, then angle along the climb
ST=[('y',y) for y in(1016,1018.5,1022.5,1030,1040,1100,1200,1300,1400,1500,1580,1640,1680,1710,1735,1757)]+[('a',a) for a in range(5,88,5)]+[('a',90)]
def base_(s):                                     # point on the flat's middle line and the direction up out of it
    k,v=s
    if k=='y': return v,Z0,0.
    f=math.radians(v); return YB+R_*math.sin(f),Z0+R_*(1-math.cos(f)),f
def arc(s): return s[1] if s[0]=='y' else YB+R_*math.radians(s[1])
S_=np.array([arc(s) for s in ST]); E_=S_[-1]
# the owner's scan of 29 December: the cover sits 34 mm lower and 53.5 mm further forward than the roadster photos gave (SH moves the finished parts); its flank is steeper and its outer side falls away from the strip
SH=(5.7,-53.5,-34.)
FOLD=Pc([1000,1560,1640,1700,1740,1790,1840,1880,E_],[702.,702.,699.,693.5,689,681,673,667.5,664.5])          # inner fold, sweeps toward the cabin at the rear
OUTE=Pc([1000,1016,1018.5,1022.5,1030,1740,1790,1840,1880,E_],[752.,755.,760.5,764.4,766.3,766.3,766.6,767.3,768.4,769])                                   # outer edge
C1=Pc([1000,1735,1780,1830,1880,E_],[734.6,734.4,731.5,727.5,723.5,721.5]); C2=Pc([1000,1735,1780,1830,1880,E_],[709.6,709.6,708,704.5,699.6,697.5])   # both steps beside the strip
RIMX=Pc([1000,1500,1580,1640,1690,1757],[691.8,691.8,689,683,672,654]); RIMH=Pc([1000,1028,1040,1540,1620,1690,1757],[27,27,31,32,40,62,117])     # rim of the inner flank
def prof(s):
    a=arc(s); y,z,f=base_(s); F,O,c1,c2=[float(q(a)) for q in(FOLD,OUTE,C1,C2)]; n=np.array([0,-math.sin(f),math.cos(f)]); o=np.array([0,y,z]); fl=max(0,1-f/1.2)      # the outer hump fades into the rear wall
    P=[(O,-16.*fl-1.5),(O-.3,-11.5*fl-1),(O-2,-8.7*fl-.4),(O-6,-6.4*fl),(O-14,-4.1*fl+.1),(c1+7,-2.7*fl+.2),(c1+1.4,-1.1*fl),(c1-.3,0),(c2+.3,0),(c2-1.2,.8),(F+4.4,1.1),(F+2.,2.)]
    T=[np.array([x,0,0])+o+n*h for x,h in P]
    if s[0]=='y':
        rx,rh=float(RIMX(y)),float(RIMH(y)); W=np.array([rx,y,Z0+rh])
    else:                                         # rear end: from the wing's tip (654,1764,441) to the corner (664,1851,415)
        t=f/(math.pi/2); W=np.array([654+2.5*t,1764+77*t,441-17*t])
    B=np.array([F,y,z])+n*3.; d=W-B; L=np.linalg.norm(d); u=d/L if L>1 else n
    e=np.array([1.,0,0]); q=lambda t,b:B+d*t+(b*np.array([-1,0,0]) if s[0]=='y' else 0)
    T+=[q(.05,0.),q(.3,-1.5),q(.62,-1.8),q(.8,0.),q(.93,2.),q(1.,3.4)] if s[0]=='y' else [B+d*t for t in(.05,.3,.62,.8,.93,1.)]
    return np.array(T)
G=np.array([prof(s) for s in ST]); 
du=np.gradient(G,S_,axis=0); dv=np.gradient(G,axis=1); N_=np.cross(du,dv); N_/=np.linalg.norm(N_,axis=2)[:,:,None]+1e-9
if N_[4,7,2]<0: N_*=-1
TW=np.array([1.5,1.5,1.7,2.1]+[TH]*(G.shape[1]-4))
def skin(d): return G-N_*(d*(TW/TH)[None,:,None])
def build():
    a,b=skin(0),skin(TH); return one(polyloft([[tuple(p) for p in np.r_[a[i],b[i][::-1]]] for i in range(len(ST))],True))
def gridsolid(A,B,rev_=False):
    """Closed solid between two point grids (top A, underside B), flat facets."""
    n,k=A.shape[:2]; w=2*k; L=[np.r_[A[i],B[i][::-1]] for i in range(n)]; F=[]
    def fc(*p):
        p=[Vector(*map(float,q)) for q in p]; F.append(Face(Wire.make_polygon(p,close=True)))
    def quad(p,q,r,t):                          # p q / r t
        a=np.array([p,q,t,r],float); n_=np.cross(a[2]-a[0],a[3]-a[1]); h=abs((a[1]-a[0])@n_/np.linalg.norm(n_))
        if h<1e-9: fc(p,q,t,r)
        else: fc(p,q,r); fc(q,t,r)
    for i in range(n-1):
        for j in range(w): quad(L[i][j],L[i][(j+1)%w],L[i+1][j],L[i+1][(j+1)%w])
    for i in(0,n-1):
        for j in range(k-1): quad(L[i][j],L[i][j+1],L[i][w-1-j],L[i][w-2-j])
    s=Solid(Shell(F)); return s if s.volume>0 or rev_ else gridsolid(np.asarray(A)[::-1],np.asarray(B)[::-1],True)
def build(): return gridsolid(skin(0),skin(TH))

def nrm(p):                                       # outward (visible side) normal of the grid at the nearest vertex
    d=np.linalg.norm(G-np.array(p),axis=2); i=np.unravel_index(d.argmin(),d.shape); return N_[i],G[i]
def parts(add0,A):
    mv=Location(SH); add=lambda n,t,a,q,*r,**k:add0(n,t,a,[mv*x for x in q] if isinstance(q,(list,tuple)) else mv*q,*r,**k)
    s=build(); src='Eight photos of a loose pair from a Z3 roadster, front and back, solved together, about 1 to 4 pixels; length and place from two photos of open roadster doors, about 5 mm; same outline in photos of a 1999 M Coupe; place, flank and outer side from the owner\'s own scan of 29 December, about 5 mm'
    # screw hole in the wing, pointing along the wing's normal
    e=skin(TH/2)[14:,14:18].reshape(-1,3); c=np.array([677.4,1775.3,381.]); q=e[np.linalg.norm(e-c,axis=1).argsort()[:9]]; m=q.mean(0); u=np.linalg.svd(q-m)[2][2]; u=u*np.sign(u[0]); h=c+u*((m-c)@u)
    s=s-cyl(tuple(h-u*12),tuple(u),3.5,24)
    B0=(Align.CENTER,Align.CENTER,Align.MAX); zu=Z0-TH+.25                     # underside of the flat
    def rib(x0,x1,y0,y1,h): return Pos((x0+x1)/2,(y0+y1)/2,zu)*Box(x1-x0,y1-y0,h+.25,align=B0)
    R=[]
    for x,zt,seg in((738.3,320.6,((1040,1110.8),(1139,1359.4),(1388.2,1611.3),(1639.6,1741))),(705.,323.9,((1024,1153.8),(1201.6,1276),(1325.4,1398.3),(1446,1740.6)))):
        for a,b in seg: R+=[bx(x-2.3,x-1.3,a,b,317.2 if x>720 else 319.6,zt),bx(x+1.3,x+2.3,a,b,317.2 if x>720 else 319.6,zt)]
    CL=[(1033,1055.5),(1179.6,1202.3),(1301.1,1325),(1422.4,1444.8),(1545.3,1569.7),(1703.6,1719.4)]; ck=[]
    for a,b in CL:
        ym=(a+b)/2; R+=[rib(711.2,712.8,a,b,4.2),rib(721.2,722.8,a,b,4.2),rib(710.4,712.8,a,b,1.2),rib(721.2,723.6,a,b,1.2)]
        k=Pos(717,ym,zu-.05)*(Box(8,min(b-a,16),2.2,align=B0)+Pos(0,0,-2)*Box(5.2,9,4.8,align=B0)); k+=Pos(717,ym,zu-6.4)*Box(7.4,6,1.8,align=B0); ck.append(one(k))
    for y,x in((1241,719.7),(1455.7,717.3)): R+=[Pos(x,y,zu+.25)*(Cylinder(8.2,1.05,align=B0)-Cylinder(7.4,1.05,align=B0)),rib(x-.6,x+.6,y-8,y+8,1.8),rib(x-8,x+8,y-.6,y+.6,1.8)]
    for (y0,y1,n) in((1481,1517,12),(1645,1682,12)):                             # date grids
        for i in range(n+1): y=y0+(y1-y0)*i/n; R.append(rib(709.5,724.7,y-.15,y+.15,.35))
        for j in range(6): x=709.5+j*15.2/5; R.append(rib(x-.15,x+.15,y0,y1,.35))
    for y,x,r in((1379.9,727.5,4.6),(1357.,711.,4.4)): R.append(Pos(x,y,zu+.25)*(Cylinder(r,.65,align=B0)-Cylinder(r-.5,.65,align=B0)))
    for r in R: s=s+r
    for x0,x1,y0,y1 in((703.2,703.6,1347,1400),(718.2,718.6,1347,1400),(703.2,718.6,1347,1347.4),(703.2,718.6,1399.6,1400)): s=s+rib(x0,x1,y0,y1,.4)
    for t,y,x,h in(('>ABS+PC<',1380,711,5.2),('LH',1361,727.,5.2)):
        g=Text(t,font_size=h,font_path='/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf',align=(Align.CENTER,Align.CENTER)); s=s+Plane(origin=(x,y,zu+.2),x_dir=(0,-1,0),z_dir=(0,0,-1)).location*extrude(g,.6)
    # hook on the rear edge
    s=one(s); hk=bx(701,715,1857.6,1864,404,413)-bx(704,712,1860.4,1865,402,414); s=one(s+hk)
    add('door_sill_tread','Door sill cover',A,s,'#1a1b1d','ABS and PC','detailed',src,side='left')
    fm=[]; g=skin(TH); L=[]
    for i in range(1,14):
        y=G[i,0,1]; 
        if y>1753: break
        L.append([(757.2,y,309),(757.2,y,305),(743.5,y,311),(743.5,y,317.6),(752,y,316.2),(756,y,314.4)])
    L.append([(757.2,1753,309),(757.2,1753,305),(743.5,1753,311),(743.5,1753,317.6),(752,1753,316.2),(756,1753,314.4)])
    f=polyloft(L,True)-s; add('door_sill_foam','Foam strip under the door sill cover',A,one(f),'#77705f','foam','detailed',src,side='left')
    add('door_sill_clips','Clips under the door sill cover (6)',A,ck,'#e8e6dc','nylon','detailed',src+'; BMW lists six clips 51478399492 for the 1999 M Coupe',side='left')
