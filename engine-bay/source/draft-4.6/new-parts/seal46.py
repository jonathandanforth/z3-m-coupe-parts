"""seal round the two heater pipes, drawn on the pipes of the dashboard set"""
import trimesh,numpy as np,manifold3d as m
D='project/w/d3/'
p=trimesh.load('dashboard/stl/heater_pipes.stl');p.apply_translation([0,0,10])
s=trimesh.load(D+'stl/heater-pipe-seal.stl')
fw=trimesh.load(D+'stl/firewall.stl');ins=trimesh.load(D+'stl/firewall-insulation.stl')
import cadquery as cq
def M(t):
    t=t.copy();t.merge_vertices();return m.Manifold(m.Mesh(np.asarray(t.vertices,np.float32),np.asarray(t.faces,np.uint32)))
F=M(fw);I=M(ins)
A,B=np.array([205.,612.]),np.array([221.,630.]);c=(A+B)/2;L=np.linalg.norm(B-A);ang=np.degrees(np.arctan2(*(B-A)[::-1]))
P=M(p)
def slot(r,y0,y1):return cq.Workplane('XZ',origin=(c[0],y0,c[1])).transformed(rotate=(0,0,ang)).slot2D(L+2*r,2*r).extrude(-(y1-y0))
b=slot(14.6,541.7,544.8).union(slot(12.8,544.8,550.4)).union(slot(14.6,550.4,553.6)).clean()
b=b.faces('<Y or >Y').edges().fillet(1.0)
for q in(A,B):b=b.cut(cq.Workplane('XZ',origin=(q[0],538,q[1])).circle(8.15).extrude(-20))
so=b.val();so=so.Solids()[0] if so.ShapeType()!='Solid' else so
print(so.isValid(),so.ShapeType(),so.Volume())
cq.exporters.export(cq.Workplane(so),'work/sealnew/heater-pipe-seal.step')
for nm,tol,an in(('stl',.015,.14),('light',.03,.25)):
    so=cq.importers.importStep('work/sealnew/heater-pipe-seal.step').val();v,f=so.tessellate(tol,an);t=trimesh.Trimesh([q.toTuple() for q in v],f);t.merge_vertices();t.fix_normals();t.export(f'work/sealnew/{nm}.stl');T=M(trimesh.load(f'work/sealnew/{nm}.stl'))
    print(nm,t.is_watertight,len(t.faces),t.volume,t.bounds.round(1).tolist(),'fw',(T^F).volume(),'ins',(T^I).volume(),'pipes',(T^P).volume(),T.status())
