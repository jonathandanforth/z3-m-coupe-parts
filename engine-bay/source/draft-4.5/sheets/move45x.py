import trimesh,numpy as np,cadquery as cq,os
D="project/w/d3/";N="work/n45/"
def put(n,d):
    m=trimesh.load(D+f'stl/{n}.stl');m.apply_translation(d);m.export(N+n+'.stl');m.export(N+'fine/'+n+'.stl')
    w=cq.importers.importStep(D+f'step/{n}.step');cq.exporters.export(cq.Workplane(obj=cq.Compound.makeCompound([q.moved(cq.Location(cq.Vector(*map(float,d)))) for q in w.vals()]) if len(w.vals())>1 else w.val().moved(cq.Location(cq.Vector(*map(float,d))))),N+f'step/{n}.step',opt={'write_pcurves':False});print(n,np.round(d,1))
