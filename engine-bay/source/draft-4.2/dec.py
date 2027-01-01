"""dec.py name share : bring a closed mesh under the triangle limit when run.py's own steps fail"""
import sys,trimesh,pyvista as pv
n,r=sys.argv[1],float(sys.argv[2]);f=f'/home/user/w/cad3/out/{n}.stl';m=trimesh.load(f);d=pv.PolyData.from_regular_faces(m.vertices,m.faces).decimate(r,volume_preservation=True);q=trimesh.Trimesh(d.points,d.faces.reshape(-1,4)[:,1:]);q.merge_vertices();assert q.is_watertight and abs(q.volume/m.volume-1)<.005;q.export(f);print(n,len(q.faces))
