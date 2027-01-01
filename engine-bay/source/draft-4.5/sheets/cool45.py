"""Thermostat housing with its aluminum cross pipe, both radiator hoses with their clamps, and the arch of the fan shroud, after
the photo of a like S52 car (engine frame) and the scan of this car (hose line and thickness)."""
import sys
sys.path.insert(0,'project/w/cad3')
from sdfkit import *
from scipy.interpolate import PchipInterpolator as PC,CubicSpline as CS
from adj45 import pr,fin
D='project/w/d3/stl/'
def curve(p,m=60):
    p=np.array(p,float);t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1)**.6)];s=np.linspace(0,t[-1],m);return CS(t,p)(s),PC(t,np.arange(len(p)))(s)
def tubef(P,c,r):
    """distance to a tube along points c with radii r (smooth in between), and arc length"""
    f=np.full(P.shape[:3],1e9,'f4');s=np.zeros(P.shape[:3],'f4');L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(c,axis=0),axis=1))]
    for i,(a,b) in enumerate(zip(c,c[1:])):
        d=b-a;t=((P-a.astype('f4'))@d.astype('f4'))/(d@d);t=np.clip(t,0 if i else -1,1 if i<len(c)-2 else 2);q=np.linalg.norm(P-a.astype('f4')-t[...,None]*d.astype('f4'),axis=-1)-(r[i]+(r[i+1]-r[i])*np.clip(t,0,1));k=q<f;f=np.where(k,q,f);s=np.where(k,L[i]+t*(L[i+1]-L[i]),s)
    return f,s,L[-1]
RE=np.array((15.,-268.5,626.));RD=np.array((1.,.02,-.03));RD/=np.linalg.norm(RD)          # right end of the pipe: the upper hose slips on here
LEc=np.array((-128.,-279.,603.));LD=np.array((-.86,-.12,-.5));LD/=np.linalg.norm(LD)       # its other end: the lower hose
def housing(h=.62):
    P,lo,n=grid((-150,-306,560),(30,-178,664),h);x,y,z=P[...,0],P[...,1],P[...,2]
    c,_=curve([RE+RD*12,RE,(-22,-268,626.5),(-62,-267,625.5),(-92,-270,620),LEc,LEc+LD*12]);u=c[:,0];R=PC([-150,-124,-100,-60,-20,12,30],[19.2,19.6,21.5,23,21.6,19.6,19.2])(u);f,s,L=tubef(P,c,R)
    # bowl over the thermostat, flange on the head with four bolts
    b=np.array((-94.,-226.,612.));q=np.hypot(x-b[0],z-b[2]);bowl=smax(q-(31.5+np.clip((y+214)*.12,-6,4)),np.maximum(-262-y,y+186.),9.);f=smin(f,bowl,9.)
    pt=[(-127,600),(-100,642),(-61,622),(-88,579)];fl=smax(inpoly(x,z,pt)-10.5,np.maximum(-193.-y,y+184.),1.2);f=smin(f,fl,3.)
    for a in pt:f=smin(f,cyl(P,(a[0],-190,a[1]),(0,-1,0),8.2,-6,9.5,1.),2.)
    # ribs between pipe and bowl, boss of the temperature sensor
    for xx in(-74.,-109.):f=smin(f,smax(abs(x-xx-(y+262)*.0)-1.7,np.maximum(np.hypot(x-xx,z-622)-29,np.maximum(-286-y,y+225)),1.),1.6)
    f=smin(f,cyl(P,(-40,-262,640),(0,-.35,1),9.,0,14,1.),2.)
    # bead at each end, trimmed square
    for p,d in((RE+RD*11,RD),(LEc+LD*11,LD)):
        t=(P-p.astype('f4'))@d.astype('f4');rr=np.linalg.norm(P-p.astype('f4')-t[...,None]*d.astype('f4'),axis=-1);f=np.where(rr<40,smin(f,np.hypot(np.maximum(rr-19.2,0),t+3.2)-1.6,1.),f);f=np.maximum(f,np.where(rr<40,t,-1e3))
    # hollow
    fi,_,_=tubef(P,c,R-3.2);ib=smax(q-(27.5+np.clip((y+214)*.12,-6,4)),np.maximum(-257.-y,y+170.),7.);inn=smin(fi,ib,8.);f=np.maximum(f,-inn)
    for a in pt:f=np.maximum(f,-cyl(P,(a[0],-190,a[1]),(0,-1,0),3.4,-20,30))
    for nm in('thermostat','thermostat-ring'):
        pass
    t=polish(mesh(f,lo,h,n),f,lo,h,n);k=man(t)
    for nm in('water-pump-pulley','cam-adjuster-line-bolt'):
        k=k-man(trimesh.load(D+nm+'.stl'))
    t=big(unman(k));pr('thermostat-housing',t);save(t,'thermostat-housing',16000,fine=48000)
    B=[]
    from adj45 import np as _n
    for a in pt:
        p0=np.array((a[0],-199.7,a[1]));P,lo,n=grid(p0-(9,10,9),p0+(9,24,9),.3);s=-(P[...,1]-p0[1]);X=P[...,0]-p0[0];Z=P[...,2]-p0[2];r=np.hypot(X,Z);hx=np.max([X*np.cos(k*np.pi/3)+Z*np.sin(k*np.pi/3) for k in range(6)],0)-5.
        f=smax(r-6.6,np.maximum(-s,s-1.5),.4);f=np.minimum(f,smax(smax(hx,np.maximum(-s,s-6.4),.5),(r+s)-11.6,.5));f=np.minimum(f,smax(r-2.95,np.maximum(-21-s,s-1),.4));B.append(decimate(polish(mesh(f,lo,.3,n),f,lo,.3,n),4500))
    t=trimesh.util.concatenate(B);pr('thermostat-housing-bolts',t);t.export('work/n45/thermostat-housing-bolts.stl');t.export('work/n45/fine/thermostat-housing-bolts.stl')
def tubemesh(c,r,ri,n=64):
    """swept wall: smooth rings, closed at both ends"""
    T=np.gradient(c,axis=0);T/=np.linalg.norm(T,axis=1)[:,None];a=np.array((0,0,1.));a-=T[0]*(a@T[0]);a/=np.linalg.norm(a);V=[];w=np.linspace(0,2*np.pi,n,endpoint=False);F=[];m=len(c)
    for i in range(m):
        a=a-T[i]*(a@T[i]);a/=np.linalg.norm(a);b=np.cross(T[i],a);o=np.cos(w)[:,None]*a+np.sin(w)[:,None]*b;V.append(c[i]+o*r[i]);V.append(c[i]+o*ri[i])
    V=np.concatenate(V);I=lambda i,k,j:(2*i+k)*n+j%n
    for i in range(m-1):
        for j in range(n):
            F+=[(I(i,0,j),I(i,0,j+1),I(i+1,0,j)),(I(i,0,j+1),I(i+1,0,j+1),I(i+1,0,j)),(I(i,1,j+1),I(i,1,j),I(i+1,1,j)),(I(i+1,1,j+1),I(i,1,j+1),I(i+1,1,j))]
    for j in range(n):F+=[(I(0,0,j+1),I(0,0,j),I(0,1,j)),(I(0,1,j+1),I(0,0,j+1),I(0,1,j)),(I(m-1,0,j),I(m-1,0,j+1),I(m-1,1,j)),(I(m-1,0,j+1),I(m-1,1,j+1),I(m-1,1,j))]
    t=trimesh.Trimesh(V,F)
    if t.volume<0:t.invert()
    return t
def hose(name,p,ro,m=90,wall=3.6,ends=(20.,20.),n=72,cap=19000):
    c,_=curve(p,m);L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(c,axis=0),axis=1))];r=np.full(m,ro);ri=r-wall
    e=lambda d:(lambda a:a*a*(3-2*a))(np.clip(1-(d-22)/10,0,1));ri=ri+(ends[0]-ri[0])*e(L)+(ends[1]-ri[-1])*e(L[-1]-L);r=np.maximum(r,ri+wall*.92);r[0]-=.5;r[-1]-=.5
    t=tubemesh(c,r,ri,n);print(name,'len',L[-1].round(0),'tri',len(t.faces),t.is_watertight,man(t).status());t.export(f'work/n45/{name}.stl') if len(t.faces)<cap else save(t,name,cap);t.export(f'work/n45/fine/{name}.stl');return c
def clampm(name,Q,w=12.,r=21.6):
    from hlp import worm
    import cadquery as cq
    o=[]
    for p,d,a,rr in Q:
        b=worm(tuple(map(float,p)),tuple(map(float,d)),rr,a,w=w,x=(0,0,1),sl=22,sr=4.2);cq.exporters.export(b,'work/cl.stl',tolerance=.03,angularTolerance=.12);o.append(trimesh.load('work/cl.stl'))
    t=trimesh.util.concatenate(o);pr(name,t);t.export(f'work/n45/{name}.stl');t.export(f'work/n45/fine/{name}.stl')
UP=[RE-RD*9,RE+RD*9,RE+RD*27,(62,-267.3,623),(100,-266,621.5),(140,-265.6,619),(178,-267,619.5),(200,-275,622),(220,-287,628),(240,-299,633),(260,-307,637),(280,-311,641),(302,-315.6,644.4),(322,-326,648),(332.4,-343,650.6),(334.8,-358,651.6),(335,-373.6,652)]
LO=[LEc-LD*9,LEc+LD*9,(-148,-274,585),(-168,-271,556),(-195,-273,505),(-229,-283,452),(-263,-303,424),(-286,-323,415.5),(-300,-342,410)]
def hoses():
    c=hose('upper-radiator-hose',UP,21.3,ends=(19.6,17.2),m=110,n=80);hose('lower-radiator-hose',LO,22.4,ends=(19.6,19.4),m=100,n=80)
    clampm('upper-hose-clamp-engine',[(RE+RD*3,RD,12.,23.3)])
    old=trimesh.load(D+'lower-hose-clamps.stl').split();k=[q for q in old if q.centroid[0]<-200];print('kept',len(k),[q.bounds.round(0).tolist() for q in k][:3]);clampm('lower-hose-clamps',[(LEc+LD*3,-LD,70.,23.3)]);a=trimesh.load('work/n45/lower-hose-clamps.stl');t=trimesh.util.concatenate([a]+k);t.export('work/n45/lower-hose-clamps.stl');t.export('work/n45/fine/lower-hose-clamps.stl')
def shroud(h=.6):
    """old shroud without its bubble, plus an arch that rises from a sharp crease to the rear rim"""
    xc=-16.;yr=-330.5;S=man(trimesh.load(D+'fan-shroud.stl'));P,lo,n=grid((-176,-374,700),(146,-326,764),h);x,y,z=P[...,0],P[...,1],P[...,2]
    zt=718.6-(x+180)*.0135;CR=[(-153.5,-329),(-151,-337),(-143,-348.5),(-126,-359.5),(-102,-364.8),(-60,-366.4),(-16,-366.8),(25,-366.6),(58,-365.2),(88,-360.5),(108,-350),(118.5,-337),(121,-329)]
    cy=PC([q[0] for q in CR],[q[1] for q in CR])
    X=np.clip(x,-153.4,120.9);yf=cy(X);Rr=(138.**2+37.5**2)/75.;zr=np.maximum(zt,755.-Rr+np.sqrt(np.maximum(Rr**2-(x-xc)**2,0)))
    t=np.clip((y-yf)/np.maximum(yr-yf,.5),0,1.05);top=zt+(zr-zt)*(1-(1-np.minimum(t,1))**1.45)
    inside=np.maximum(np.maximum(-153.5-x,x-121.),yf-y)                                   # negative inside the arch's plan
    g=np.sqrt(1+np.square((zr-zt)/np.maximum(yr-yf,6)*1.0));sh=np.maximum((z-top)/g,(top-3.0-z)/g);sh=smax(sh,np.maximum(inside-1.2,y-yr),.8)
    rim=np.hypot(np.maximum(abs(y-yr+1.3)-1.,0),np.maximum(abs(z-top+1.2)-1.3,0))-.7;rim=np.maximum(rim,np.maximum(-153.5-x,x-121));f=smin(sh,rim,1.)
    a=polish(mesh(f,lo,h,n),f,lo,h,n);pr('arch',a)
    cutter=np.maximum(np.maximum(inside,(zt-6.)-z),y+327.);c=mesh(cutter,lo,h,n)
    # take the old bubble away: everything above the flat top inside the crease and just around it
    B=M.Manifold.cube((330,60,60));k=S-man(c);up=mesh(np.maximum(np.maximum(zt+.15-z,y+327.),np.maximum(-172-x,x-141)),lo,h,n);tab=M.Manifold.cube((34,26,40)).translate((-13.,-392.,700.));tb=S^tab
    k=k-man(up);k=(k+man(a))+tb;t=big(unman(k));pr('fan-shroud',t);save(t,'fan-shroud',17500,fine=44000)
if __name__=='__main__':
    w=sys.argv[1] if len(sys.argv)>1 else 'h'
    if 'h' in w:housing()
    if 's' in w:shroud()
    if 'p' in w:hoses()
