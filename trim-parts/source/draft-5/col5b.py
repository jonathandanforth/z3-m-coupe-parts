from col5 import *; import time,os
SLP=float(os.environ.get('SLP','.45')); OUTN=os.environ.get('OUTN','loc')
T0=time.time(); log=lambda *a:print(*a,round(time.time()-T0,1),flush=True)
def box(x,y,z): return cq.Workplane('XY').box(x[1]-x[0],y[1]-y[0],z[1]-z[0],centered=False).translate((x[0],y[0],z[0]))
def one(w): # keep the main piece
    so=sorted(w.solids().vals(),key=lambda a:-a.Volume()); return cq.Workplane(obj=so[0])
def prism_x(pts,x0,x1): return cq.Workplane('YZ').polyline([(float(a),float(b)) for a,b in pts]).close().extrude(x1-x0).translate((x0,0,0))
def ell(c,r,n=1.): # ellipsoid
    m=cq.Matrix([[r[0],0,0,c[0]],[0,r[1],0,c[1]],[0,0,r[2],c[2]]]); return cq.Workplane(obj=cq.Workplane('XY').sphere(1).val().transformGeometry(m))
kl=lambda u:S.KL(u); ku=lambda u:np.interp(u,[S.uC,S.uR],[S.kC,S.kR])
def lower():
    O,I=pair(low_pts,np.r_[np.linspace(S.uF,55,6),np.linspace(64,S.uC,9)],kl); o=body(*O,4); i=body(*longer(I,1.5),8)
    # finger hollow: pressed into the outside, the wall follows inside
    def bowl(e,dz): # front corners tight, rear corners round
        e=e+5.6 # rounded rectangle at the surface, smooth floor
        ux=(-24-e,36.5+e); uu=(60.5-e,107.+e); h=13.+20; b=box(ux,uu,(0,h)).edges('|Z').fillet(17+e); b=cq.Workplane('XY').center(sum(ux)/2,sum(uu)/2).sketch().rect(ux[1]-ux[0],uu[1]-uu[0]).vertices('<Y').fillet(15+e-5.6).reset().vertices('>Y').fillet(25+e-5.6).finalize().extrude(h+dz,taper=16); b=b.faces('>Z').edges().fillet(6+e-5.6); return b.translate((0,0,-60.5-20+.0))
    o=o.cut(bowl(0,0)); i=i.cut(bowl(TH,TH))
    i_=i; w=o.cut(i); log('shell')
    top=box((-120,120),(-90,170),(0,40)); w=w.cut(top)
    # front slot with a wall round it (shop photo: about 9 mm deep)
    x0,x1,ue=SL[0],SL[1],38.+DU; fr=S.uF-15
    wall=box((x0-2.2,x1+2.2),(fr,ue+2.2),(-75,-46.5)).edges('|Z and >Y').fillet(4).intersect(o).cut(box((-90,90),(-90,S.uF-5.5),(-90,0)))
    front=lambda b: b  # front plane trims below
    w=w.union(wall.intersect(i.union(w)))
    w=w.cut(box((x0,x1),(fr-10,ue),(-90,-40)).edges('|Z and >Y').fillet(2.2))
    # screw pocket beside the slot
    px,pu=(-46.,-22.5),(-24.5+DU-1.7,-1.+DU-1.7); pz=-40.5
    pk=box((px[0]-2,px[1]+2),(pu[0]-2,pu[1]+2),(-75,pz+2)).edges('|Z').fillet(2.5).intersect(o); w=w.union(pk)
    w=w.cut(box(px,pu,(-80,pz)).edges('|Z').fillet(1.5)); w=w.cut(box((-33.,-26.5),(-9.+DU-1.7,.6+DU-1.7),(pz-3,pz+6)).edges('|Z').fillet(2.5)); log('slot, pocket')
    # opening for the ignition lock and the wiper stalk, right side
    L=[(41.4,6),(41.4,-3),(43.0,-11.5),(47.2,-20),(52.6,-28),(50.,-32.8),(39.3,-41.6),(46.6,-45.9),(53.9,-49.3),(61.6,-45.3),(66.,-41.3),(70.9,-35.6),(77.,-31.5),(83.4,-26.8),(86.,-18.6),(93.,-18.2),(93.,6)]
    L=[(a+DU,c) for a,c in L]; cut=prism_x(L,-110,-40); cut=cut.edges('|X').edges(cq.selectors.BoxSelector((-120,38+DU,-60),(-30,56+DU,-26))).fillet(1.6); w=w.cut(cut)
    # collar behind the lock opening
    arc=[(55.5,-49.5),(61.6,-45.3),(66.,-41.3),(70.9,-35.6),(77.,-31.5),(83.4,-26.8),(86.,-18.6)]; arc=np.array(arc)+[DU,0]; sp=CubicSpline(np.arange(7),arc); t=np.linspace(0,6,25); A=sp(t); N_=np.c_[-sp(t,1)[:,1],sp(t,1)[:,0]]; N_/=np.linalg.norm(N_,axis=1)[:,None]; N_*=-np.sign(N_[12]@np.array([1,-1.]))  # toward the lock
    col=prism_x(np.vstack([A-N_*.3,(A+N_*2.)[::-1]]),-85,-55).intersect(i_.union(w).cut(box((-58,90),(-90,170),(-90,20)))); w=w.union(col)
    # stalk window, left side
    w=w.cut(prism_x([(84.5,5),(84.5,-12.5),(101.,-12.5),(101.,5)],50,110).edges('|X and <Z').fillet(1.5)); log('openings')
    # catches and locating pins that reach up behind the upper cover
    for sx in(-1,1):
        wi=lambda u:(S.WR(u) if sx<0 else S.W(u))-TH
        for u,l,h,th in ((u+DU-1.7,l,h,th) for u,l,h,th in (((-10,7.,11.,2.0),(10.,2.,6.,1.6)) if sx<0 else ((-18.,2.,6.,1.6),(-10.,2.,6.,1.6),(4.,7.,11.,2.0),(22.,2.,6.,1.6)))):
            x=float(wi(u)); b=box((0,th),(u-l/2,u+l/2),(-12,h)).translate((x-th-.25,0,0)); foot=box((0,th+.6),(u-l/2,u+l/2),(-12,-1)).translate((x-th-.25,0,0))
            b=b.union(foot)
            if l>5: b=b.union(cq.Workplane('XZ').polyline([(x-.3,h-5.5),(x+.9,h-4),(x-.3,h)]).close().extrude(l/2,both=True).translate((0,u,0)))
            w=w.union(b if sx>0 else b.mirror('YZ'))
    w=one(w); log('lower',w.val().isValid(),round(w.val().Volume()/1000,1),'cm3'); return w
def panel_face(dz=0,n=25):
    a=TColgp_HArray2OfPnt(1,n,1,n)
    for i,x in enumerate(np.linspace(-95,95,n)):
        for j,u in enumerate(np.linspace(-60,125,n)): a.SetValue(i+1,j+1,gp_Pnt(float(x),float(u),float(S.panel(u,x)+dz)))
    s=GeomAPI_PointsToBSplineSurface(); s.Init(a.Array2(),3,5,GeomAbs_C2,.01) if hasattr(a,'Array2') else s.Init(a,3,5,GeomAbs_C2,.01)
    return cq.Face(BRepBuilderAPI_MakeFace(s.Surface(),1e-6).Face())
def cutter(off,dz,slope=SLP): # everything above the recessed panel, inside its boundary; walls lean outward
    t=np.linspace(0,np.pi,61)[1:-1]
    def ring(z,e): 
        A,B=S.xP+12+off+e,S.bU+off+e; c,q=np.cos(t),np.sin(t); r=(np.abs(c/A)**S.mU+np.abs(q/B)**S.mU)**(-1/S.mU); P=[(-A,S.uP-70,z)]; arc=[(A,S.uP,z)]+[(float(r_*c_),float(S.uP+r_*q_),z) for r_,c_,q_ in zip(r,c,q)]+[(-A,S.uP,z)]
        v=[cq.Vector(*p) for p in arc]; return cq.Wire.assembleEdges([cq.Edge.makeSpline(v,tangents=[cq.Vector(0,1,0),cq.Vector(0,-1,0)]),cq.Edge.makeLine(v[-1],cq.Vector(-A,S.uP-70,z)),cq.Edge.makeLine(cq.Vector(-A,S.uP-70,z),cq.Vector(A,S.uP-70,z)),cq.Edge.makeLine(cq.Vector(A,S.uP-70,z),v[0])])
    col=cq.Workplane(obj=cq.Solid.makeLoft([ring(-10,-slope*70),ring(140,slope*80)],True))
    f=panel_face(dz); up=cq.Workplane(obj=cq.Solid.extrudeLinear(f,cq.Vector(0,0,200))) if 0 else cq.Workplane(obj=cq.Shape.cast(__import__('OCP.BRepPrimAPI',fromlist=['x']).BRepPrimAPI_MakePrism(f.wrapped,cq.Vector(0,0,200).wrapped).Shape()))
    return col.intersect(up)
def upper():
    O,I=pair(top_pts,np.r_[np.linspace(S.uFu-10,52,11),np.linspace(56,S.uC,21)],ku); o=body(*O,-4); i=body(*longer(I,1.5),-8); log('shells')
    # front: the side walls run forward to a point at the joint
    a,b=(S.uFu,0.),(S.uP,float(S.panel(S.uP,S.xP))); d=np.subtract(b,a)/np.hypot(*np.subtract(b,a)); far=np.array(b)+d*60; near=np.array(a)-d*30
    o=o.cut(prism_x([tuple(near),tuple(b),(b[0]+.0,90),(-120,90),(-120,near[1])],-120,120)); log('front')
    w=o.cut(i).cut(box((-120,120),(-90,170),(-40,0)))
    # stalk windows, both sides
    w=w.cut(prism_x([(81.5,-5),(83.,18.5),(101.,18.5),(101.,-5)],45,110).edges('|X and >Z').fillet(1.5))
    w=w.cut(prism_x([(83.,-5),(84.2,14.),(104.,14.),(104.,-5)],-110,-45).edges('|X and >Z').fillet(1.5))
    # opening in the step behind the panel
    w=w.cut(box((-15.5,12.),(78.+DV,112.),(40,90)).edges('|Z').fillet(2.).intersect(cutter(-.4,-14,0.))); log('openings')
    # catches inside, near the steering wheel
    for sx in(-1,1):
        for u in(106.5,):
            x=float((S.WR(u) if sx<0 else S.W(u)))-TH; b=box((x-6.,x+.4),(u-1.,u+1.),(0.2,26)).union(box((x-6.,x-4.2),(u-4.,u+4.),(-7.,26))); b=b.intersect(i); b=b.union(box((x-6.,x-4.2),(u-4.,u+4.),(-7.,.3)))
            w=w.union(b if sx>0 else b.mirror('YZ') if 0 else box((-x+4.2,-x+6.),(u-4.,u+4.),(-7.,.3)).union(box((-x-.4,-x+6.),(u-1.,u+1.),(0.2,26)).union(box((-x+4.2,-x+6.),(u-4.,u+4.),(0.,26))).intersect(i)))
    if os.path.exists('dc.npz'): # the dashboard's trim round the column: 1.5 mm of air at the front left corner
        import json
        for c0,c1 in json.load(open('dc.json')): w=w.cut(box(*zip(c0,c1)))
    w=one(w); log('upper',w.val().isValid(),round(w.val().Volume()/1000,1),'cm3'); return w
if __name__=='__main__':
    which=sys.argv[1]; w=dict(lower=lower,upper=upper)[which](); cq.exporters.export(w,f'{OUTN}_{which}.step'); cq.exporters.export(w,f'{OUTN}_{which}.stl',tolerance=.04,angularTolerance=.12); import trimesh; m=trimesh.load(f'{OUTN}_{which}.stl'); m.merge_vertices(); print('mesh closed',m.is_watertight,round(m.volume),len(m.faces))
