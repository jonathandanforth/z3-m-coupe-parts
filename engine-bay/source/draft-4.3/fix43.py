"""4.3: the few parts that needed a new shape after turn43.py (reads d4, writes d4)"""
import sys;sys.path[:0]=['/home/user/w/s2','/home/user/w/cad3']
import turn43 as t,p3_zi as zi,cadquery as cq,numpy as np,trimesh,manifold3d as MF
from run import fix
from lib import *
from p3_zi import big
D4=t.D4
def imp(n):
    w=cq.importers.importStep(D4+f'step/{n}.step');return w if w.size()==1 else cq.Workplane(obj=cq.Compound.makeCompound(w.vals()))
def out(n,w):
    from OCP.Interface import Interface_Static as IS
    IS.SetIVal_s('write.surfacecurve.mode',0)
    lf=len(trimesh.load(t.D3+f'light/{n}.stl').faces);cq.exporters.export(w,D4+f'step/{n}.step');f=D4+f'stl/{n}.stl';cq.exporters.export(w,f,tolerance=.05,angularTolerance=.2);m=fix(f)
    q=MF.Mesh(np.asarray(m.vertices,'f4'),np.asarray(m.faces,'u4'));q.merge();k=MF.Manifold(q)
    for e in(.02,.05,.1,.15,.2,.3,.4,.6):
        s=k.simplify(e)
        if s.num_tri()<=lf*1.1:break
    g=s.to_mesh();l=trimesh.Trimesh(g.vert_properties[:,:3],g.tri_verts);l.export(D4+f'light/{n}.stl');print(n,w.val().isValid(),len(w.solids().vals()),'stl',len(m.faces),m.is_watertight,'light',len(l.faces),l.is_watertight,e,'vol',round(m.volume/1e3,2),'was',round(trimesh.load(t.D3+f'stl/{n}.stl').volume/1e3,2))
def man(m):
    q=MF.Mesh(np.asarray(m.vertices,'f4'),np.asarray(m.faces,'u4'));q.merge();return MF.Manifold(q)
def cutby(n,q,tool):
    """mesh and STEP cut apart from each other: the mesh keeps the fineness it had"""
    w=big(imp(n).cut(q));cq.exporters.export(w,D4+f'step/{n}.step')
    for k in('stl','light'):
        p=(man(trimesh.load(D4+f'{k}/{n}.stl'))-tool).decompose();p.sort(key=lambda a:-a.volume());g=p[0].simplify(.005 if k=='stl' else .03).to_mesh();o=trimesh.Trimesh(g.vert_properties[:,:3],g.tri_verts);o.export(D4+f'{k}/{n}.stl')
        print(n,k,len(p),len(o.faces),o.is_watertight,round(o.volume/1e3,2),'step',w.val().isValid(),round(w.val().Volume()/1e3,2))
mesh=lambda n:man(trimesh.load(D4+f'stl/{n}.stl'))
def cover():
    b=cq.Workplane('XY').box(17,18,9).edges().fillet(1.5).translate((-229.7,-276.8,659.2));v,f=b.val().tessellate(.05,.2);cutby('timing-cover',b,man(trimesh.Trimesh([p.toTuple() for p in v],f)))
def hose():
    P=[tuple(np.array(p)+w*(t.T(p)-np.array(p))) for p,w in zip(zi.SH,[0]*13+[.25,.6,1,1,1][-len(zi.SH)+13:])];P=zi.even(P,7.);out('ac-line-hose',zi.vtube(P,[10.3]*len(P)))
FD=np.array([0,np.cos(np.radians(2.27)),-np.sin(np.radians(2.27))]);FP=t.T(t.PUMP)
def cy(r,a,b):return cq.Workplane(obj=cq.Solid.makeCylinder(r,b-a,cq.Vector(*map(float,FP+FD*a)),cq.Vector(*map(float,FD))))
def fan(r=194.):
    """pump seat along the pump's axis, blade tips trimmed to clear the shroud; the mesh is cut as a mesh because the blades' STEP does not mesh cleanly"""
    w=big(imp('engine-fan').union(cy(20,-10,16)).cut(cy(16.45,-.3,27)).intersect(cy(r,-200,200)));cq.exporters.export(w,D4+'step/engine-fan.step');A=np.eye(4);z=FD;x=np.array([1.,0,0]);A[:3,:3]=np.c_[x,np.cross(z,x),z]
    def c(r,a,b,n=128):return MF.Manifold.cylinder(b-a,r,r,n).translate((0,0,a)).transform(np.c_[A[:3,:3],FP])
    for k in('stl','light'):
        m=trimesh.load(D4+f'{k}/engine-fan.stl');q=MF.Mesh(np.asarray(m.vertices,'f4'),np.asarray(m.faces,'u4'));q.merge();h=(MF.Manifold(q)+c(20,-10,16)-c(16.45,-.3,27))^c(r,-200,200)
        p=h.decompose();p.sort(key=lambda a:-a.volume());h=p[0].simplify(.01);g=h.to_mesh();o=trimesh.Trimesh(g.vert_properties[:,:3],g.tri_verts);o.export(D4+f'{k}/engine-fan.stl');print('fan',k,len(p),len(o.faces),o.is_watertight,round(o.volume/1e3,2),'step',w.val().isValid(),round(w.val().Volume()/1e3,2))
def pan():
    """rear rim of the oil pan at 151 mm below the crankshaft, for the cross tube of the underbody"""
    p=t.T(np.array([-6.,389.,333.2-(389-75)*np.tan(np.radians(4))]));a=np.r_[p,1]
    cyl=lambda r,l:cq.Workplane(obj=cq.Solid.makeCylinder(r,l,cq.Vector(*map(float,p)),cq.Vector(*map(float,FD))))
    b=cyl(230,24).cut(cyl(151,24)).cut(cq.Workplane('XY').box(600,200,400).translate((0,400,float(p[2])-60+200)))
    v,f=b.val().tessellate(.05,.05);cutby('oil-pan',b,man(trimesh.Trimesh([q.toTuple() for q in v],f)))
J={'hose':hose,'mount':lambda:cutby('engine-mount',imp('engine-mount-arm-left'),mesh('engine-mount-arm-left')),'boot':lambda:cutby('intake-boot',imp('air-meter'),mesh('air-meter')),'fan':fan,'cover':cover,'pan':pan}
if __name__=='__main__':
    for k in sys.argv[1:]:J[k]()
