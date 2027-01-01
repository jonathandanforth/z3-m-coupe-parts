s=open('project/w/s/letters.py').read().split("b=cq.Shape.importBrep")[0];exec(s)
cq.exporters.export(cq.Workplane(obj=cq.Compound.makeCompound(L)),'project/w/imp/lettering.step')
C=cq.Compound.makeCompound(L);v,f=C.tessellate(.02,.2)
import trimesh;trimesh.Trimesh([p.toTuple() for p in v],f).export('project/w/letters.stl')
