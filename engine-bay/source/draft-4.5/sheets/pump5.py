"""oil pump, pickup pipe, inner plate of the oil pan, pan gasket and bolts, after the photo of the bare pan with the pump lying in it. Engine coordinates."""
import sys,os;sys.path[:0]=['project/w/cad3','project/w/cad3/sheets','work']
import numpy as np,trimesh,cadquery as cq
from sdfkit import *
from ef2 import W,Fw,Q,H,O
from pan5 import tocar,HOLES,RIM,HF,TF
PQ,PH=30.6,-92.5;FT=-60.05
FEET=[(188.,85.),(74.,83.),(188.,-85.)];OUT=(117.,84.)
def exp(w,name,cap=9000,fine=None):
    cq.exporters.export(w,'work/_p5.stl',tolerance=.04,angularTolerance=.1);m=trimesh.load('work/_p5.stl');k=man(m);k=k.simplify(.002);t=unman(k);t.export(f'work/lo_{name}.stl');r=save(tocar(t),name,cap,fine=fine or 30000);return r
def zc(q,h,u0,u1,r):return cq.Workplane('YZ').center(q,h).circle(r).extrude(u1-u0).translate((u0,0,0))
def pump(h=.8):
    P,lo,n=grid((56,-106,-136),(212,102,-54),h);u,q,z=P[...,0],P[...,1],P[...,2];F=(1,0,0)
    # gear housing with its bolted cover at the rear
    A=cyl(P,(0,PQ,PH),F,34.,150,201,1.5);c=cyl(P,(0,PQ,PH),F,36.,143,150.6,1.2)
    for a in np.radians((10,50,140,200,260,320)):e=(0,PQ+31.5*np.cos(a),PH+31.5*np.sin(a));A=smin(A,cyl(P,e,F,6.6,143,200,1.),3.);c=smin(c,cyl(P,e,F,6.6,143,150.6,.8),2.)
    A=smin(A,c,.6);A=smin(A,cyl(P,(0,PQ,PH),F,15.,198,205.,1.),3.)
    # bridge between the two front feet: flat arm that dips under the crankshaft
    arm=inpoly(q,z,[(-98,FT),(-72,FT),(-67,-72),(-44,-92),(4,-94),(40,-82),(66,-68),(74,FT),(99,FT),(99,-74),(84,-90),(60,-108),(20,-122),(-26,-116.5),(-56,-106),(-80,-91),(-98,-78)]);uu=np.abs(u-187)-12.5-np.clip((q-20)/60,0,1)*2;A=smin(A,smax(arm,uu,3.),6.)
    gr=np.maximum(np.abs(u-187)-5.5,-(arm+6.))+0*q;A=smax(A,-np.maximum(gr,np.maximum(np.abs(q+40)-26,-1e3)),3.) if 0 else A
    rb=np.maximum(np.maximum(np.abs(u-187)-3.2,arm-4.5),np.maximum(q-60,-74-q));A=smin(A,rb,4.)   # rib along the arm
    for a,b in FEET:A=smin(A,np.maximum(np.maximum(np.hypot(u-a,q-b)-13.5,z-FT),-94+np.hypot(u-a,q-b)*.35-z),4.)
    # flat plate on the car's left: oil outlet, small hole, rear foot, joined to the front foot by a wall
    pl=np.maximum(inpoly(u,q,[(200,74),(200,97),(62,96),(60,72),(86,70),(100,64),(134,64),(142,74)]),np.maximum(z-FT,FT-12-z));pl=smax(pl,pl,1.);A=smin(A,pl,2.5)
    wl=np.maximum(np.maximum(np.abs(q-86)-5.,np.maximum(66-u,u-188)),np.maximum(z-FT,-96-z));A=smin(A,wl,3.);A=smin(A,np.maximum(np.hypot(u-OUT[0],q-OUT[1])-16.5,np.maximum(z-FT,-98-z)),4.)
    # pressure control valve: a barrel lying across, its cap at the rear foot, hexagon plug
    va,vb=np.array((94,-44,-85.5)),np.array((84,58,-90.));A=smin(A,seg(P,va,vb,15.,15.5),3.);A=smin(A,seg(P,(84,58,-90),(80,80,-80),15.5,13.),5.)
    A=smin(A,cyl(P,(67,8,-90),(1,0,0),7.5,-5,12,.6),1.5)
    # oil way from the housing to the outlet and to the valve
    A=smin(A,seg(P,(150,46,-90),(90,42,-90),11.5),5.);A=smin(A,seg(P,(150,18,-95),(118,6,-94),12.5,13.),6.)
    # flange for the pickup pipe, facing the exhaust side
    fl=np.maximum(np.maximum(np.hypot((u-116)/1.0,z+92)-17.,-(q+16)),q-8);A=smin(A,fl,3.)
    for s in(-1,1):A=smin(A,np.maximum(np.hypot(u-116-s*20,z+92)-6.5,np.maximum(-(q+16),q+3)),3.)
    A=np.maximum(A,z-FT)
    t=polish(mesh(A,lo,h,n),A,lo,h,n);k=man(t);C=lambda r,L,p,ax:M.Manifold.cylinder(L,r,r,48).rotate(ax).translate(p)
    k=k-C(22.,24.,(168,PQ+2.6,PH),(0,90,0))-C(7.05,80,(140,PQ,PH),(0,90,0))-C(22.,6.,(150,PQ+2.6,PH),(0,90,0)) if 0 else k-C(22.05,24.,(167.5,PQ+2.6,PH),(0,90,0))-C(7.05,60,(152,PQ,PH),(0,90,0))
    for a,b in FEET:k=k-C(4.3,60,(a,b,-112),(0,0,0))
    k=k-C(9.6,40,(OUT[0],OUT[1],-92),(0,0,0))-C(11.8,4,(OUT[0],OUT[1],FT-3),(0,0,0))-C(3.4,16,(93,84,FT-12),(0,0,0))
    k=k-C(9.9,30,(116,-17,-92),(-90,0,0))
    for s in(-1,1):k=k-C(2.6,12,(116+s*20,-17,-92),(-90,0,0))
    for a in np.radians((10,50,140,200,260,320)):k=k-C(2.7,40,(142,PQ+31.5*np.cos(a),PH+31.5*np.sin(a)),(0,90,0))
    return big(unman(k))
def pickup():
    pts=[np.array(p,float) for p in((116,-15,-92),(115,-34,-89),(108,-59,-80.5),(88,-72,-73.5),(40,-77,-75),(-60,-77,-75),(-128,-78,-78),(-155,-67,-87),(-177,-42,-101),(-194,-17,-119),(-204,-4,-138),(-207,0,-149))]
    up=np.array(W(0,0,0));z=np.array((Fw[2],Q[2],H[2]));z=z/np.linalg.norm(z);E=np.array((-206.,1.,-158.))
    pl=cq.Plane(origin=tuple(E),xDir=(1.,0,0) if 0 else tuple(np.cross((0,1.,0),z)/np.linalg.norm(np.cross((0,1.,0),z))),normal=tuple(z))
    s=cq.Workplane(pl).circle(32.5).extrude(14).cut(cq.Workplane(pl).circle(31.).extrude(12.4));s=s.union(cq.Workplane(pl).workplane(offset=11.5).circle(33.6).extrude(2.6)).cut(cq.Workplane(pl).workplane(offset=5).center(3.,0).circle(8.3).extrude(12))
    m=cq.Workplane(pl).workplane(offset=1.).circle(31.4).extrude(1.2).cut(cq.Workplane(pl).pushPoints([(i*6.4,j*6.4) for i in range(-4,5) for j in range(-4,5) if i*i+j*j<19]).circle(2.1).extrude(3))
    f=cq.Workplane('XZ').center(116,-92).circle(16.5).extrude(4).union(cq.Workplane('XZ').center(116,-92).rect(40,13).extrude(4)).union(cq.Workplane('XZ').center(116,-92).pushPoints([(-20,0),(20,0)]).circle(6.5).extrude(4)).cut(cq.Workplane('XZ').center(116,-92).circle(9.).extrude(5)).cut(cq.Workplane('XZ').center(116,-92).pushPoints([(-20,0),(20,0)]).circle(3.3).extrude(5)).translate((0,-16.05,0))
    # stay: a bent plate from the pipe down to the strainer
    y=np.array((0,1.,0));b=cq.Workplane(cq.Plane(origin=(-216.,4,-152),xDir=(0,1,0),normal=(1,0,0))).polyline([(-16,-6),(16,-22),(14,26),(6,44),(-6,40),(-12,14)]).close().extrude(2.5)
    w=s.union(m).union(f).union(b.intersect(cq.Workplane('XY').box(200,200,200).translate((-206,0,-50.)))) ;b2=w
    cq.exporters.export(b2,'work/_p5b.stl',tolerance=.04,angularTolerance=.1);k=man(trimesh.load('work/_p5b.stl'))
    from scipy.interpolate import CubicSpline
    pp=np.array(pts);d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pp,axis=0),axis=1))];S=CubicSpline(d,pp);x=np.linspace(0,d[-1],220);c=S(x);T=S(x,1);T/=np.linalg.norm(T,axis=1)[:,None]
    def sweep(r,e0=0,e1=0,n=48):
        c2=c.copy();c2[0]-=T[0]*e0;c2[-1]+=T[-1]*e1;N=np.cross(T[0],(0,0,1.));N/=np.linalg.norm(N);v=[]
        for i in range(len(c2)):
            N=N-(N@T[i])*T[i];N/=np.linalg.norm(N);B=np.cross(T[i],N);a=np.linspace(0,2*np.pi,n,endpoint=False);v.append(c2[i]+r*(np.cos(a)[:,None]*N+np.sin(a)[:,None]*B))
        v=np.vstack(v);m=len(c2);f=[]
        for i in range(m-1):
            for j in range(n):a,b=i*n+j,i*n+(j+1)%n;f+=[(a,b,b+n),(a,b+n,a+n)]
        v=np.vstack([v,c2[0],c2[-1]]);k0=m*n
        for j in range(n):f+=[(k0,(j+1)%n,j),(k0+1,(m-1)*n+j,(m-1)*n+(j+1)%n)]
        t=trimesh.Trimesh(v,f);t.invert() if t.volume<0 else None;return man(t)
    k=k+sweep(10.);k=k-sweep(8.3,3,1.5);return big(unman(k))
def plate(h=.9):
    """inner plate: cast, level in the car (Z 213), a round opening for the pickup, stiffening ribs, four posts"""
    P,lo,n=grid((-368,-112,-196),(-108,112,-60),h);u,q,z=P[...,0],P[...,1],P[...,2];Zc=O[2]+u*Fw[2]+q*Q[2]+z*H[2];X=O[0]+q*Q[0]+z*H[0]
    # outline over (u, distance across the car from the exhaust side wall)
    s=X+34.                                                                                   # 0 at the wall under the exhaust side
    ol=inpoly(u[:,:,0]*0+u[:,:,0],q[:,:,0],[(0,0),(1,0),(1,1)]) if 0 else None
    pts=[(-116,2),(-322,2),(-343,9),(-355,26),(-359,48),(-357,128),(-352,142),(-116,142)];D=inpoly(*np.meshgrid(np.arange(-370,-106,1.),np.arange(-60,260,1.),indexing='ij'),pts).astype('f4')
    from scipy.ndimage import map_coordinates as mc
    d=mc(D,[(u+370).ravel(),(s+60).ravel()],order=1,mode='nearest').reshape(u.shape)
    hole=[(-150,22),(-168,17),(-190,16),(-206,22),(-218,36),(-226,52),(-240,66),(-251,84),(-254,106),(-248,126),(-140,126),(-137,104),(-141,82),(-146,66),(-145,40)]
    D2=inpoly(*np.meshgrid(np.arange(-370,-106,1.),np.arange(-60,260,1.),indexing='ij'),hole).astype('f4');d2=mc(D2,[(u+370).ravel(),(s+60).ravel()],order=1,mode='nearest').reshape(u.shape)
    Z0=212.;sl=np.maximum(Z0-1.6-Zc,Zc-Z0-1.6);A=smax(smax(d,-d2,3.),sl,.8)
    rim=np.maximum(np.maximum(d2-3.2,-d2),np.maximum(Z0-7-Zc,Zc-Z0-1.6));A=smin(A,rim,1.5)
    def rib(a,b,t=1.5,hh=9.):
        a=np.array(a,float);b=np.array(b,float);L=np.linalg.norm(b-a);e=(b-a)/L;k=(u-a[0])*e[0]+(s-a[1])*e[1];r=np.abs(-(u-a[0])*e[1]+(s-a[1])*e[0]);return np.maximum(np.maximum(r-t,np.maximum(-k,k-L)),np.maximum(Z0-Zc,Zc-Z0-hh))
    for a,b in(((-222,19),(-354,17)),((-320,19),(-320,140)),((-256,102),(-357,102))):A=smin(A,rib(a,b),1.6)
    for a,b in((-223,19),(-320,19),(-320,102)):A=smin(A,np.maximum(np.hypot(u-a,s-b)-5.5,np.maximum(Z0-Zc,Zc-Z0-13.)),1.6)
    pad=np.maximum(np.maximum(np.abs(u+266)-15,np.abs(s-9)-11),np.maximum(Z0-Zc,Zc-Z0-5.));A=smin(A,pad,1.5)
    t=polish(mesh(A,lo,h,n),A,lo,h,n);k=man(t);nz=np.array((Fw[2],Q[2],H[2]));c=trimesh.creation.cylinder(3.3,60,sections=32);T=trimesh.geometry.align_vectors((0,0,1),nz)
    # screw hole in the pad
    q0=-86.;s0=9.;Xc=s0-34.;h_=(O[0]+q0*Q[0]-Xc)/-H[0];
    A2=np.array([[Q[0],H[0]],[Q[2],H[2]]]);qh=np.linalg.solve(A2,np.array((Xc-O[0],Z0-O[2]-(-266)*Fw[2])));p=np.array((-266.,qh[0],qh[1]));T[:3,3]=p;c.apply_transform(T);k=k-man(c);np.save('work/platescrew.npy',np.r_[p+nz*5.,nz])
    return big(unman(k))
def hexbolt(p,ax,L,r=3.,sw=10.,hh=6.,fl=7.5):
    """flanged bolt: p on the seat, ax toward the head"""
    ax=np.array(ax,float);x=np.cross(ax,(1.,.02,0));pl=cq.Plane(origin=tuple(map(float,p)),xDir=tuple(x/np.linalg.norm(x)),normal=tuple(ax));b=cq.Workplane(pl).circle(fl).extrude(1.6).union(cq.Workplane(pl).polygon(6,sw/np.cos(np.pi/6)).extrude(hh).faces('>Z' if 0 else None).edges().chamfer(.01) if 0 else cq.Workplane(pl).polygon(6,sw/np.cos(np.pi/6)).extrude(hh));return b.union(cq.Workplane(pl).circle(r).extrude(-L))
def many(bs,name,cap=12000):
    ts=[]
    for b in bs:cq.exporters.export(b,'work/_b.stl',tolerance=.03,angularTolerance=.15);ts.append(man(trimesh.load('work/_b.stl')).simplify(.002))
    k=ts[0]
    for t in ts[1:]:k=k+t
    m=unman(k);m.export(f'work/lo_{name}.stl');m=tocar(m);os.makedirs('work/n45/fine',exist_ok=True)
    k=man(m)
    for e in(0,.01,.02,.04,.07):
        r=k.simplify(e) if e else k
        if r.num_tri()<=cap:break
    unman(r).export(f'work/n45/{name}.stl');m.export(f'work/n45/fine/{name}.stl');print(name,len(bs),'pieces',r.num_tri(),trimesh.load(f'work/n45/{name}.stl').is_watertight)
def gasket():
    w=cq.Workplane('XY').polyline([(a,b) for a,b in RIM]).close().extrude(.8).translate((0,0,HF+.05));pts=RIM;c=np.mean(pts,0)
    inn=[(237,-74),(237,106),(222,107),(-346,107),(-359,92),(-364,70),(-367,0),(-366,-70),(-356,-96),(-344,-105),(180,-105),(226,-86)]
    w=w.cut(cq.Workplane('XY').polyline(inn).close().extrude(6).translate((0,0,HF-2)));w=w.union(cq.Workplane('XY').pushPoints([p for p in HOLES]).circle(7.4).extrude(.8).translate((0,0,HF+.05)));out=cq.Workplane('XY').polyline(RIM).close().extrude(6).translate((0,0,HF-2));return w.intersect(out).cut(cq.Workplane('XY').pushPoints(HOLES).circle(3.4).extrude(6).translate((0,0,HF-2)))
if __name__=='__main__':
    do=sys.argv[1:] or ['pump','pickup','plate','bolts','gasket']
    if 'pump' in do:t=pump();t.export('work/lo_oil-pump.stl');save(tocar(t),'oil-pump',16000,fine=60000)
    if 'pickup' in do:t=pickup();t.export('work/lo_oil-pickup.stl');save(tocar(t),'oil-pickup',14000,fine=40000)
    if 'plate' in do:t=plate();t.export('work/lo_oil-deflector.stl');save(tocar(t),'oil-deflector',14000,fine=40000);many([hexbolt(np.load('work/platescrew.npy')[:3],np.load('work/platescrew.npy')[3:],16)],'oil-deflector-screw',3000)
    if 'bolts' in do:
        many([hexbolt((a,b,(HF-26.2) if (a>-340 and abs(b)>105) else (HF-TF-.05)),(0,0,-1),(26.2 if (a>-340 and abs(b)>105) else TF)+13) for a,b in HOLES],'oil-pan-bolts',19000)
        B=[hexbolt((a,b,-94.),(0,0,-1),94-60+16,4.,13.,8.,9.) for a,b in FEET];B+=[hexbolt((142.95,PQ+31.5*np.cos(a),PH+31.5*np.sin(a)),(-1,0,0),26,2.45,8.,5.,5.5) for a in np.radians((10,50,140,200,260,320))];B+=[hexbolt((116+s*20,-20.1,-92),(0,-1,0),13,2.45,8,5,5.5) for s in(-1,1)];many(B,'oil-pump-bolts',14000)
    if 'gasket' in do:exp(gasket(),'oil-pan-gasket',9000)
