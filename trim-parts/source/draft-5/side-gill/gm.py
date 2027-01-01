import sys,time,numpy as np,trimesh,gmsh
def gmesh(step,stl,hmax=2.5,hmin=.25,curv=28):
    t=time.time(); gmsh.initialize(); gmsh.option.setNumber('General.Terminal',0); gmsh.option.setNumber('General.NumThreads',4); gmsh.option.setString('Geometry.OCCTargetUnit','MM'); gmsh.model.occ.importShapes(step); gmsh.model.occ.synchronize()
    for k,v in {'Mesh.MeshSizeMax':hmax,'Mesh.MeshSizeMin':hmin,'Mesh.MeshSizeFromCurvature':curv,'Mesh.Algorithm':6,'Mesh.MeshSizeExtendFromBoundary':0,'Mesh.MaxNumThreads2D':4}.items(): gmsh.option.setNumber(k,v)
    gmsh.model.mesh.generate(2); gmsh.option.setNumber('Mesh.Binary',1); gmsh.write(stl); gmsh.finalize(); m=trimesh.load(stl); m.merge_vertices(digits_vertex=4); print(step,len(m.faces),'closed',m.is_watertight,'vol',round(m.volume,1),round(time.time()-t,1),'s',flush=True); return m
if __name__=='__main__': gmesh(sys.argv[1],sys.argv[2],*map(float,sys.argv[3:]))
