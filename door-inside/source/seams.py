import sys;sys.path[:0]=['work/w/src','work/w']
from shell import *; import shell as SH, trimesh, numpy as np, manifold3d as mf, cadquery as cq
from OCP.BRepBuilderAPI import BRepBuilderAPI_Sewing,BRepBuilderAPI_MakePolygon,BRepBuilderAPI_MakeFace,BRepBuilderAPI_MakeSolid; from OCP.gp import gp_Pnt; from OCP.TopoDS import TopoDS
F=field()
def sheet(A,B):   # closed body between two height fields, A nearer the cabin
    n=F.shape; I=np.arange(n[0]*n[1]).reshape(n); a,b,c,d=I[:-1,:-1].ravel(),I[1:,:-1].ravel(),I[1:,1:].ravel(),I[:-1,1:].ravel(); fc=np.r_[np.c_[a,b,c],np.c_[a,c,d]]; s=n[0]*n[1]
    V=np.r_[np.c_[A.ravel(),Y.ravel(),Z.ravel()],np.c_[B.ravel(),Y.ravel(),Z.ravel()]]; rim=np.r_[I[:,0],I[-1,1:],I[-2::-1,-1],I[0,-2:0:-1]]; r2=np.roll(rim,-1)
    t=trimesh.Trimesh(V,np.r_[fc[:,::-1],fc+s,np.c_[rim,r2,r2+s],np.c_[rim,r2+s,rim+s]],process=False)
    if t.volume<0: t.invert()
    return mf.Manifold(mf.Mesh(t.vertices.astype(np.float32),t.faces.astype(np.uint32)))
def prism(p,x0=600,x1=900):
    p=p if p.geom_type=='Polygon' else max(p.geoms,key=lambda g:g.area); q=shapely.geometry.polygon.orient(p.simplify(.05)); cs=mf.CrossSection([np.array(q.exterior.coords)[:-1]]+[np.array(i.coords)[:-1] for i in q.interiors]); return mf.Manifold.extrude(cs,x1-x0).rotate((90,0,90)).translate((x0,0,0))
def save(M,n,tol):
    M=max(M.decompose(),key=lambda k:k.volume()).simplify(tol); o=M.to_mesh(); m=trimesh.Trimesh(o.vert_properties[:,:3],o.tri_verts,process=False); m.export(f'work/w/out/stl/{n}.stl')
    s=BRepBuilderAPI_Sewing(1e-4)
    for a in m.triangles:
        f=BRepBuilderAPI_MakeFace(BRepBuilderAPI_MakePolygon(*[gp_Pnt(*map(float,q)) for q in a],True).Wire(),True)
        if f.IsDone(): s.Add(f.Face())
    s.Perform(); d=cq.Shape.cast(BRepBuilderAPI_MakeSolid(TopoDS.Shell_s(s.SewedShape())).Solid()); cq.exporters.export(cq.Workplane(d),f'work/w/out/step/{n}.step')
    print(n,m.is_watertight,len(m.faces),m.bounds.round(1).tolist(),round(m.volume/1e3,2),'step valid',d.isValid(),round(d.Volume()/1e3,2))
low=box(700,250,2100,764)
ring=OUT.buffer(-.2).difference(OUT.buffer(-10)).intersection(low)
save(sheet(F-1.0,F-.12)^prism(ring),'door_hem',.03)
line=RC.buffer(3).exterior; d=shapely.distance(line,shapely.points(Y,Z)); h=2.0*np.sqrt(np.clip(1-(d/4.6)**2,0,1))
save(sheet(F-.05-h,F-.05+0*h)^prism(line.buffer(4.4)),'door_sealant',.05)
