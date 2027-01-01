import cadquery as cq,trimesh
for k in('upper','lower'):
    w=cq.importers.importStep(f'project/w/n11/cad/loc_{k}.step'); cq.exporters.export(w,f'project/w/n11/cad/fine_{k}.stl',tolerance=.015,angularTolerance=.06); m=trimesh.load(f'project/w/n11/cad/fine_{k}.stl'); m.merge_vertices(); print(k,len(m.faces),m.is_watertight,round(m.volume/1000,2),m.bounds.round(1).tolist(),len(w.solids().vals()),w.val().isValid())
