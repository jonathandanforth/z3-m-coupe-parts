import numpy as np,trimesh,cadquery as cq,manifold3d as mf,csv,os
from OCP.gp import gp_Trsf
from OCP.BRepBuilderAPI import BRepBuilderAPI_Transform
from scipy.spatial.transform import Rotation as Ro
O='cargo-cover-holder/'
m=trimesh.load('body1.stl');l=trimesh.load('letters.stl');l.merge_vertices()
M_=lambda t:mf.Manifold(mf.Mesh(np.asarray(t.vertices,np.float32),np.asarray(t.faces,np.uint32)))
A,L=M_(m),M_(l);print(A.status(),L.status(),L.volume());U=(A+L);g=U.to_mesh();R=trimesh.Trimesh(g.vert_properties[:,:3],g.tri_verts);print('right',R.is_watertight,len(R.split()),R.volume-m.volume)
F=False;S=cq.Shape.importBrep('body1.brep');S1=cq.Shape.importBrep('body1.brep');print('lettering in STEP',F)
q=np.load('pose.npz')['q'];M=Ro.from_rotvec(q[:3]).as_matrix()@np.array([[0,0,1.],[1,0,0],[0,1,0]]);t=q[3:]
D=np.diag([-1.,1,1]);ML=np.c_[M@D,t];MR=np.c_[D@M@D,D@t];print(np.round(MR,4),np.linalg.det(MR[:,:3]))
def tr(s,a):
  if np.linalg.det(a[:,:3])<0: s=s.mirror('YZ');a=np.c_[a[:,:3]@D,a[:,3]]
  T=gp_Trsf();T.SetValues(*[float(k) for k in a.ravel()]);return cq.Shape.cast(BRepBuilderAPI_Transform(s.wrapped,T,True).Shape())
def st(s,f): cq.exporters.export(cq.Workplane(obj=s),f)
def sl(k,a,f):
  c=k.copy();c.apply_transform(np.r_[a,[[0,0,0,1]]]);c.export(f);b=trimesh.load(f);print(os.path.basename(f),b.is_watertight,round(b.volume/1000,2),b.bounds.round(1).tolist())
I=np.eye(4)[:3];N='cargo_cover_holder'
for s,k,a,f in((S,R,I,O+'part/'+N+'_right'),(S1,m,np.c_[D,[0,0,0]],O+'part/'+N+'_left'),(S,R,MR,O+'car/'+N+'_right'),(S1,m,ML,O+'car/'+N+'_left')):
  st(tr(s,a),f+'.step');sl(k,a,f+'.stl')
b=cq.importers.importStep(O+'car/'+N+'_right.step').val();bb=b.BoundingBox();print(b.isValid(),b.Volume()/1000,bb.xmin,bb.ymin,bb.zmin)
H='name,title,area,side,color,material,detail,version,source,replaces,position,catalog_folder,switch,bmw_numbers'.split(',')
W=csv.writer(open(O+'parts.csv','w'));W.writerow(H)
for side in('left','right'): W.writerow([N+'_'+side,'Cargo cover holder, '+side,'Cargo area',side,'#26282b','ABS+PC','detailed','draft 1',"the owner's three phone scans of the real right-hand part, scaled from the printed grid sheet, about 1 mm; "+('left is its mirror image; ' if side=='left' else '')+'boss floor and screw hole rebuilt',f'trim_luggage_cover_support_{side}; f_blind_support','over the seam between the rear pillar trim and the side rail, fitted to those trims and one photo, about 1 to 2 cm','roller-blind-support','stock trunk pieces','51478400115 51478401697' if side=='left' else '51478400116 51478401698 51478399648'])
