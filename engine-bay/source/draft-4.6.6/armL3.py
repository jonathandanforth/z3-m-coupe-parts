from geo6 import *
import cadquery as cq, trimesh
from cadquery import Vector as V
Qd,Ud,Hd=[foz(np.eye(3)[i])[0] for i in(1,0,2)]
def P(u,q,h): return foz(np.array([u,q,h],float))[0]
def cy(p,d,L,r,r2=None):
    return cq.Solid.makeCylinder(r,L,V(*map(float,p)),V(*map(float,d))) if r2 is None else cq.Solid.makeCone(r,r2,L,V(*map(float,p)),V(*map(float,d)))
def fuse(*s): r=s[0].fuse(*s[1:]) if len(s)>1 else s[0]; return r.clean()
def spl(pts): return cq.Workplane('XY').spline([tuple(map(float,p)) for p in pts])
# outline of the plate in plan (f,o), measured on the photo from below
REAR=[(-13,-14),(-12,-2),(-6,6),(3,13),(10,24),(13.2,38),(13.5,58),(13.4,96),(13.8,118),(15.6,134),(16.2,163)]
FRONT=[(47.6,163),(44.6,134),(40,114),(40,98),(44,80),(50.5,64),(60,44.5),(71,28.5),(81,19),(91,13.3),(99,10),(105,8),(105,-14)]
def plan(d=0,o1=163):
    """closed outline moved inwards by d"""
    from scipy.interpolate import PchipInterpolator as PI
    r=np.array(REAR);f=np.array(FRONT)[::-1]
    return r,f
def off(c,d,side):
    c=np.array(c,float);from_=np.gradient(c,axis=0);n=np.c_[-from_[:,1],from_[:,0]];n/=np.linalg.norm(n,axis=1)[:,None];return c+n*d*side
def outline(z0,z1,d=0,o1=None):
    r=off(REAR,d,-1);f=off(FRONT,d,-1)
    if o1 is not None:
        cut=lambda c:np.array([p for p in c if p[1]<o1-3]); r=cut(r);f=cut(f);r=np.vstack([r,[np.interp(o1,np.array(REAR)[:,1],np.array(REAR)[:,0])+d,o1]]);f=np.vstack([[np.interp(o1,np.array(FRONT)[::-1][:,1],np.array(FRONT)[::-1][:,0])-d,o1],f])
    w=cq.Workplane('XY').workplane(offset=z0).moveTo(*r[0]).spline([tuple(p) for p in r[1:]],includeCurrent=True).lineTo(*f[0]).spline([tuple(p) for p in f[1:]],includeCurrent=True).close().extrude(z1-z0);return w.val()
TOP=[(-60,58),(-25,49.5),(14,40.5),(43,32),(80,21.5),(115,13.2),(139,8.8),(150,-8),(161.5,-24),(175,-24)]
def under(dz,pts=TOP,lo=-80):   # everything below the top line moved by dz, across the whole width
    p=[(o,z+dz) for o,z in pts];w=cq.Workplane('YZ').workplane(offset=-80).moveTo(*p[0]).spline(p[1:7],includeCurrent=True)
    for q in p[7:]: w=w.lineTo(*q)
    return w.lineTo(p[-1][0],lo).lineTo(p[0][0],lo).close().extrude(260).val()
ZP=3.4; W_=5.2     # underside of the plate, wall
def half(d): # the side of the flange face away from the block, moved by d
    o=P(0,d,0);pl=cq.Plane(origin=tuple(o),xDir=tuple(Ud),normal=tuple(Qd));return cq.Workplane(pl).rect(600,600).extrude(400).val()
def tryf(s,r,sel,nm=''):
    """round the chosen edges; the largest radius that works"""
    E=[e for e in s.Edges() if sel(e)]
    for k in(1,.75,.5,.3):
        try:
            t=s.fillet(r*k,E)
            if t.isValid() and t.Volume()>0: print(nm,len(E),'edges r',r*k); return t
        except Exception: pass
    # one by one
    n=0
    for e in E:
        c=e.Center()
        try:
            e2=min(s.Edges(),key=lambda q:(q.Center()-c).Length);t=s.fillet(r*.5,[e2])
            if t.isValid(): s=t;n+=1
        except Exception: pass
    print(nm,'single',n,'of',len(E));return s
def one(s):
    L=s.Solids();L.sort(key=lambda q:-q.Volume());
    if len(L)>1: print('dropped',[round(q.Volume()) for q in L[1:]])
    return L[0]
RN=np.array([.698,.328,.635]);RC=81.6
def ramp(d=0):   # keeps what lies behind the sloping front face
    n=RN/np.linalg.norm(RN);o=n*(RC/np.linalg.norm(RN)+d);return cq.Workplane(cq.Plane(origin=tuple(o),xDir=(0,1,0),normal=tuple(-n))).rect(600,600).extrude(400).val()
def slab(pts,q0,q1,r):   # plate on the block face, outline in (u,h), corners rounded by r
    pl=cq.Plane(origin=tuple(P(0,q0,0)),xDir=tuple(Ud),normal=tuple(Qd))   # local y = normal x xDir
    yd=np.cross(Qd,Ud);sg=np.sign(yd@Hd);w=cq.Workplane(pl).polyline([(u,sg*h) for u,h in pts]).close().extrude(q1-q0)
    try: w=w.edges('|Z' if 0 else cq.selectors.ParallelDirSelector(V(*Qd))).fillet(r)
    except Exception: print('slab corner')
    return w.val()

import manifold3d as M
from cast6 import cast,sk
man,unman=sk.man,sk.unman
def tm(s,tol=.05,ang=.12):
    vs,fs=s.tessellate(tol,ang);t=trimesh.Trimesh([[v.x,v.y,v.z] for v in vs],fs);t.merge_vertices();
    if t.volume<0:t.invert()
    return man(t)
def U_(*a):
    r=tm(a[0]) if not isinstance(a[0],M.Manifold) else a[0]
    for x in a[1:]: r=r+(x if isinstance(x,M.Manifold) else tm(x))
    return r
def poly(z,pts,h): return cq.Workplane('XY').workplane(offset=z).polyline(pts).close().extrude(h).val()
RN=np.array([.812,.283,.512]);RC=85.2
ZB=ZP
def slab0(pts,q0,q1):   # plate on the block face, outline in (u,h)
    a=np.array([P(u,q0,h) for u,h in pts]);return cq.Solid.extrudeLinear(cq.Wire.makePolygon([V(*map(float,p)) for p in a],close=True),[],V(*map(float,Qd*(q1-q0))))
def rim(r=3.1):
    """rounded edge of the top wall round the opening toward the block"""
    from scipy.interpolate import splprep,splev
    q=np.array([(-2,7,49),(4,8.5,46),(11.9,14,38),(20.6,24.5,29),(33,34,23.5),(42,28.5,24),(51.7,18.5,35),(59.5,12,43),(70,9,48.5),(80,7,52)],float)
    tk,_=splprep(q.T,s=0);c=np.array(splev(np.linspace(0,1,40),tk)).T;S=[M.Manifold.sphere(r,20).translate(foz(p)[0].tolist()) for p in c]
    return M.Manifold.batch_boolean([M.Manifold.batch_hull([S[i],S[i+1]]) for i in range(len(S)-1)],M.OpType.Add)
def rough():
    b=tm(outline(ZP,70,0,126))^tm(under(0))^tm(ramp())
    def lean(d):
        R0=[(-13+d,-60),(-13+d,-14),(-12+d,-2),(-6+d,6),(3+d,13),(10+d,24),(13.4+d,38),(13.4+d,60)];R1=[(1+d,-60),(4+d,-14),(8.3+d,-2),(10.5+d,6),(11.8+d,13),(12.6+d,24),(13.4+d,38),(13.4+d,60)]
        w=lambda z,R:cq.Wire.makePolygon([V(float(f),float(o),float(z)) for f,o in [(-90,-60)]+R+[(-90,60)]],close=True)
        return tm(cq.Solid.makeLoft([w(7,R0),w(33,R1)],True))+tm(poly(33,[(-90,-60)]+R1+[(-90,60)],60))
    b=b-lean(0)
    b=b-tm(cq.Workplane('YZ').workplane(offset=-60).polyline([(-70,57.8),(14,38.9),(43,30.4),(43,90),(-70,90)]).close().extrude(220).val())     # the block side lies 1.6 mm lower than the beam
    inn=(tm(outline(ZP+W_,70,W_,119))^tm(under(-W_-.8))^tm(ramp(-W_)))-tm(slab0([(-40,-30),(7,-30),(7,80),(-40,80)],-5,9))-lean(W_+.6)
    end=tm(poly(-33,[(14.8,106),(15.6,134),(16.4,161.5),(47.8,161.5),(45,134),(40.5,106)],50))^tm(under(0))
    roll=tm(cq.Workplane('YZ').workplane(offset=-10).moveTo(96,-44).lineTo(131.,-44).lineTo(131.,-25).threePointArc((123.5,-7.5),(103,ZP)).lineTo(96,ZP).close().extrude(90).val())
    b=b+(end-roll)
    F1=[(79,-4),(82,-8.2),(99,-9),(105,-6.4),(103.2,50),(97,56.5),(84,57),(77.5,54),(76.5,41),(79,32)];F3=[(80,56),(66,53.5),(58,46),(64,38),(80,34)]
    F2=[(-28,36),(-28.5,50),(-22,54.5),(0,53.5),(10.5,46.5),(11,38),(9,8),(9.5,-3),(6,-9.3),(-6,-9.3),(-10.5,0),(-9.5,22),(-14,31)]
    b=b+rim()+tm(slab0([(82,55),(70,50),(62,46),(66,38),(82,33)],6.,11.))+tm(slab0(F1,-4,8.3))+tm(slab0(F2,-4,8.3))+tm(slab0([(-6,-5.5),(99,-5.5),(99,2),(-6,2)],-4,9))
    pk=lambda z0,o,h:tm(cq.Workplane('XY').workplane(offset=z0).moveTo(20.8,175).lineTo(20.4,o+9).threePointArc((30.4,o),(40.6,o+9)).lineTo(43.2,175).close().extrude(h).val())
    poc=pk(-23.5,136.,40)+pk(-12.,134.5,40)+pk(-1.,129.,40)
    nt=tm(cq.Workplane('XY').workplane(offset=ZP+W_+3).moveTo(11,-60).lineTo(7,-20).spline([(9.9,-8),(18.7,5.2),(30.5,14),(40,10),(49.6,-4.7),(56.8,-14)],includeCurrent=True).lineTo(60,-60).close().extrude(80).val())
    b=b-inn-poc-nt+rim()
    bos=[cy(P(u,-4,h),Qd,L+4,r,r+1.) for u,h,r,L in((0,0,10.,12),(91,1,9.6,8.3),(90.7,44.4,10.,8.3),(0,42,10.8,9),(-20.1,44.2,8.6,10.6))]
    b=U_(b,*bos)
    clip=tm(poly(-10,[(0,30),(55,40),(46,66),(41,80),(36.5,100),(36.5,114),(41,134),(42.5,160),(0,160)],60));T=[]
    for (f0,f1,o0,o1),(hf,ho) in(((45,87,47.3,69.3),(76.3,57.7)),((34,69.2,114,134),(58.3,124.7))):
        t=cq.Workplane('XY').box(f1-f0,o1-o0,8.5,centered=False).val().translate(V(f0,o0,14.4-8.5))
        rib=cq.Workplane('XZ',origin=(0,o0+.2,0)).polyline([(f0-2,ZP+.2),(f1-12,7),(f0-2,7)]).close().extrude(-3.4).val()
        b=b+(U_(t,cy((hf,ho,5),(0,0,1),3,8),rib)-clip)
    b=b+tm(poly(5.9,[(40,128),(64,133.8),(54,136),(44.2,141)],5))
    PN=((22.7,23.8,40.,5.5,3),(51.7,23.4,39.2,5.5,3),(17.9,115.3,19.5,3.2,6.5),(38.0,114.4,20.3,3.2,6.5))
    b=U_(b,cy((44.5,39.5,ZP-.9),(0,0,1),4,7.6))
    return b,inn
def band():
    t=tm(cq.Workplane('YZ').workplane(offset=-80).polyline([(42.6,60),(45.4,60),(51,ZP+30),(51,ZP+1.5),(42.6,ZP+1.5)]).close().extrude(260).val());return t
def tools():
    H=[cy(P(u,-8,h),Qd,70,4.5) for u,h in((0,0),(91,1),(90.7,44.4),(0,42))]+[cy(P(-20.1,-8,44.2),Qd,40,3.4)]
    H+=[cy(P(u,L,h),Qd,40,10,26) for u,h,L in((91,1,8.3),(90.7,44.4,8.3))]+[cy(P(u,L,h),Qd,40,9.6) for u,h,L in((0,0,12),(0,42,9))]
    H+=[cy((76.3,57.7,-10),(0,0,1),40,3.4),cy((58.3,124.7,-10),(0,0,1),40,3.4),cy((44.5,39.5,-10),(0,0,1),20,4.4)]
    H+=[cq.Workplane('XY').workplane(offset=-40).center(30.7,145.5).slot2D(14,10.6,0).extrude(30).val(),cy((30,145.5,-23.5),(0,0,1),12,11.3)]
    fl=cy(P(0,-60,0),Qd,60,300);se=cq.Solid.makeBox(200,80,40,V(-60,90,-69.7));return H,[fl,se]
def pins():
    return [fuse(cy((f,o,z-d-3),(0,0,1),d+2.4,r),cy((f,o,z-.6),(0,0,1),.6,r,r-.6)) for f,o,z,r,d in((22.7,23.8,40.,5.5,3),(51.7,23.4,39.2,5.5,3),(17.9,115.3,19.5,3.1,6.5),(38.0,114.4,20.3,3.1,6.5))]
def arm(rin=2.4,rout=1.1,h=.6):
    b,inn=rough();t=cast(unman(b),rin,rout,h);k=man(t);H,F=tools();k=k+U_(*pins());k=k-U_(*H)-U_(*F);d=sorted(k.decompose(),key=lambda q:-q.volume());print('pieces',[round(q.volume()) for q in d][:5]);return unman(d[0])
def letters(f,z=ZP):
    """raised casting number on the underside, read from below"""
    import cadquery as cq
    pl=cq.Plane(origin=(0,0,z+.4),xDir=(.97,-.24,0),normal=(0,0,-1));o=[]
    for t,(x,y),sz in(('11.81',(40,18),6.),('1 141 137',(38,26),6.)):
        q=cq.Workplane(cq.Plane(origin=(x,y,z+.4),xDir=(1,0,0),normal=(0,0,-1))).text(t,sz,.9,combine=False,halign='center',valign='center');o+=[tm(s,.05,.3) for s in q.val().Solids()] if hasattr(q.val(),'Solids') else []
    return o
def even(t,n=17000):
    """even triangles, so that the smooth faces shade without streaks"""
    import pymeshlab as ml
    s=ml.MeshSet(verbose=False);s.add_mesh(ml.Mesh(np.asarray(t.vertices,float),np.asarray(t.faces)))
    s.meshing_isotropic_explicit_remeshing(iterations=6,adaptive=True,targetlen=ml.PureValue(2.6),featuredeg=32,checksurfdist=True,maxsurfdist=ml.PureValue(.05))
    print('remeshed',s.current_mesh().face_number())
    if s.current_mesh().face_number()>n: s.meshing_decimation_quadric_edge_collapse(targetfacenum=n,qualitythr=.7,preservenormal=True,preservetopology=True,optimalplacement=True,planarquadric=True,planarweight=.01)
    m=s.current_mesh();return trimesh.Trimesh(m.vertex_matrix(),m.face_matrix())
def tocar(t):
    v=CARV(uqh(t.vertices)+OFF);t=trimesh.Trimesh(v,t.faces,process=False)
    if t.volume<0:t.invert()
    return t
if __name__=='__main__':
    import time;t0=time.time();t=arm(h=float(sys.argv[1]) if len(sys.argv)>1 else 1.);print(t.is_watertight,len(t.faces),round(t.volume),round(time.time()-t0));t.export('work/aL_raw.stl')
    k=man(even(t))
    for q in letters(0): k=k+q
    k=sorted(k.decompose(),key=lambda q:-q.volume())[0];t=unman(k);print(len(t.faces),t.is_watertight);t.export('work/aL.stl')
