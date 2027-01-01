"""arms, bolts, mount and nuts into the bay; writes project/w/s6/out/*.stl"""
from armR import *
import os,sys,cadquery as cq
LIGHT=len(sys.argv)>1
O='project/w/s6/outl/' if LIGHT else 'project/w/s6/out/';os.makedirs(O,exist_ok=True)
def sv(n,t):
    t.merge_vertices();print(n,t.is_watertight,len(t.faces),t.body_count,t.bounds.round(1).tolist());t.export(O+n+'.stl')
def fine(f,num=True):
    t=even(trimesh.load(f),36000)
    if num:
        k=man(t)
        for q in letters(0): k=k+q
        t=unman(sorted(k.decompose(),key=lambda q:-q.volume())[0])
    return t
L_=tocar(fine('work/aL_raw.stl') if LIGHT else trimesh.load('work/aL.stl'));R_=tocarR(fine('work/aR_raw.stl',False) if LIGHT else trimesh.load('work/aR.stl'))
sv('engine-mount-arm-left',L_);sv('engine-mount-arm-right',R_)
# eight M8x26 bolts with washer (BMW 07119901314), heads on the outside
def bolt(L=26.,grip=8.):
    """axis +z = from block outward, z=0 at the face of the arm"""
    w=cq.Workplane('XY').circle(8.5).circle(4.3).extrude(1.6).edges('>Z').chamfer(.25)
    hd=cq.Workplane('XY').workplane(offset=1.6).polygon(6,13/np.cos(np.pi/6)).extrude(5.3).intersect(cq.Workplane('XY').workplane(offset=1.6).circle(7.45).workplane(offset=5.3).circle(6.35).loft(combine=True).union(cq.Workplane('XY').workplane(offset=1.6).circle(7.45).extrude(4.3)))
    sh=cq.Workplane('XY').workplane(offset=1.6).circle(3.9).extrude(-L).faces('<Z').chamfer(.8)
    thr=sh
    for k in range(0): thr=thr.cut(cq.Workplane('XY').workplane(offset=1.6-L+1.2+1.25*k).circle(4.5).circle(3.45).extrude(.55))
    global BOLT;BOLT=w.union(hd).union(thr).val()
    return tm(BOLT,*((.03,.16) if LIGHT else (.05,.28)))
BL=[]
def along(k,p,d,spin=0.):
    d=np.array(d)/np.linalg.norm(d);x=np.cross([0,0,1.],d) if abs(d[2])<.9 else np.array([1.,0,0]);x/=np.linalg.norm(x);y=np.cross(d,x);c,s=np.cos(spin),np.sin(spin);X=c*x+s*y;Y=-s*x+c*y
    BL.append(BOLT.moved(cq.Location(cq.Plane(origin=tuple(map(float,p)),xDir=tuple(map(float,X)),normal=tuple(map(float,d))))));return k.transform(np.c_[X,Y,d,np.array(p)])
C=lambda uqh_:CARV(np.atleast_2d(np.array(uqh_,float)))[0]
B=[];bt=bolt();rng=np.random.default_rng(4)
qd=C([0,1,0])-C([0,0,0])
for (u,h,l) in ((0,0,12),(91,1,8.3),(90.7,44.4,8.3),(0,42,9)): B.append(along(bt,C(np.array([u,l,h])+OFF),qd,rng.uniform(0,1)))
for u in(0,WR):
    for h in(0,HR): B.append(along(bt,C(np.array([u,-12.,h])+OFFR),-qd,rng.uniform(0,1)))
sv('engine-mount-arm-bolts',unman(M.Manifold.batch_boolean(B,M.OpType.Add)))
# rubber mount, upright, between front axle carrier and arm
X0,Y0,ZS=262.8,8.9,336.8; ZB_=264.05; SH=3.5
def mount():
    h=ZS-ZB_
    # dome, bead, waist and foot after BMW's drawing of the part (11812283798)
    p=[(0,0),(31,0),(37.6,.6),(39,1.6),(39.4,3.4),(39.2,6.2),(38.2,8),(36.6,9.2),(35.6,11.5),(35.3,14),(35.8,16.6),(37.3,18.6),(39,20.2),(39.8,22.6),(39.6,25.2),(38.4,27.2),(36,28.6),(33.2,30),(31.2,32.6),(30,36.5),(29.3,42),(28.8,48),(28.2,54),(26.8,59.5),(24.6,64),(21.8,67.5),(20,69.4),(19,70.2),(18.2,h),(0,h)]
    b=cq.Workplane('XZ').polyline(p).close().revolve(360,(0,0,0),(0,1,0))
    st=lambda z0,L:cq.Workplane('XY').workplane(offset=z0).circle(4.9).extrude(L)
    up=st(h-1,27).faces('>Z').chamfer(.9);dn=st(-24,26).faces('<Z').chamfer(.9)
    for k in range(13): up=up.cut(cq.Workplane('XY').workplane(offset=h+8+1.3*k).circle(5.5).circle(4.4).extrude(.6))
    for k in range(12): dn=dn.cut(cq.Workplane('XY').workplane(offset=-22+1.3*k).circle(5.5).circle(4.4).extrude(.6))
    pin=cq.Workplane('XY').center(0,-24).circle(3).extrude(-6).faces('<Z').chamfer(.8)
    t=b.union(up).union(dn).union(pin);global MOUNT;MOUNT=t.val().translate(cq.Vector(X0,Y0,ZB_));return tm(t.val(),*((.04,.13) if LIGHT else (.06,.2))).translate([X0,Y0,ZB_])
mt=mount();sv('engine-mount',unman(mt))
NU=[]
def nut(z,down=False):
    n=cq.Workplane('XY').circle(10.5).extrude(1.9).edges('>Z').chamfer(.4).union(cq.Workplane('XY').workplane(offset=1.5).polygon(6,15/np.cos(np.pi/6)).extrude(8.5).intersect(cq.Workplane('XY').circle(8.55).extrude(9).faces('>Z').workplane().circle(8.55).workplane(offset=1.1).circle(7.4).loft(combine=True))).cut(cq.Workplane('XY').circle(4.95).extrude(12))
    k=tm(n.val(),.04,.12);q=n.val();q=q.mirror('XY') if down else q;NU.append(q.rotate(cq.Vector(0,0,0),cq.Vector(0,0,1),17).translate(cq.Vector(X0,Y0,z)))
    if down: k=k.mirror([0,0,1])
    return k.rotate([0,0,17]).translate([X0,Y0,z])
sv('engine-mount-nuts',unman(nut(ZS+6.25)+nut(ZB_-SH-.05,True)))
def shield(x0=-262.8,y0=8.9,z0=336.8,t=1.05,R=44.,w=33.):
    ya,yb=-24.,y0+12.5
    a=np.linspace(0,np.pi/2*.97,26)
    mid=[(ya,z0+t/2)]+[(yb+(R-t/2)*np.sin(k),z0+t/2-(R-t/2)*(1-np.cos(k))) for k in a]
    o=np.array([(ya,z0+t)]+[(yb+R*np.sin(k),z0+t-R*(1-np.cos(k))) for k in a]);i=np.array([(ya,z0)]+[(yb+(R-t)*np.sin(k),z0-(R-t)*(1-np.cos(k))) for k in a])
    b=side(np.r_[o,i[::-1]].tolist(),-w,w)
    # seen along the sheet: rounded tongue in front, notch in the inner edge, a little narrower at the lower end
    L=lambda pts,h0,h1:polyz(h0,pts,h1-h0)
    tongue=L([(w+1,ya-1),(w+1,ya+13),(w-.01,ya+13)]+[(w-13+13*np.cos(k),ya+13-13*np.sin(k)) for k in np.linspace(0,np.pi/2,9)]+[(w-13,ya-1)],z0-5,z0+5)+L([(-w-1,ya-1),(-w-1,ya+6),(-w+.01,ya+6)]+[(-w+6-6*np.cos(k),ya+6-6*np.sin(k)) for k in np.linspace(0,np.pi/2,7)]+[(-w+6,ya-1)],z0-5,z0+5)
    notch=L([(w+1,yb+1),(w-5,yb+1),(w-6.5,yb+3),(w-5.5,yb+6),(w-3,yb+9),(w+1,yb+9)],z0-20,z0+5)
    b=b-tongue-notch-tm(cq.Workplane('XY').workplane(offset=z0-5).center(0,y0).slot2D(15,11,90).extrude(12).val())
    sl=tm(cq.Workplane('XY').workplane(offset=z0-15).center(-9,yb+15).slot2D(17,6,0).extrude(30).val());b=b-sl
    f=lambda x,k:(x,yb+(R+.1)*np.sin(k),z0+t-(R+.1)*(1-np.cos(k)))
    pa=[f(-21+2.2*q,(8+5.5*np.sin(q/11*np.pi)+15)/R*1.05) for q in range(12)];S_=[M.Manifold.sphere(1.15,14).translate(list(p)) for p in pa]
    b=b+M.Manifold.batch_boolean([M.Manifold.batch_hull([S_[q],S_[q+1]]) for q in range(11)],M.OpType.Add)
    return b.translate([x0,0,0])
sv('engine-mount-heat-shield',unman(shield()))

if not LIGHT:
    from cadquery import exporters
    OS='work/n465/step/'
    for n,q in(('engine-mount',MOUNT),('engine-mount-nuts',cq.Compound.makeCompound(NU)),('engine-mount-arm-bolts',cq.Compound.makeCompound(BL))):
        q.exportStep(OS+n+'.step');r=cq.importers.importStep(OS+n+'.step').val();bb=r.BoundingBox();print('STEP',n,r.isValid(),round(r.Volume()),round(trimesh.load(O+n+'.stl').volume),[round(v,1) for v in(bb.xmin,bb.xmax,bb.ymin,bb.ymax,bb.zmin,bb.zmax)])
