"""Draft 6.2.1: lighter cap centered in the shifter surround's hole, with its collar."""
import sys; sys.argv=['x','0','1']
exec(open('step7.py').read().split("R=[(os.path")[0])
import shutil
from OCP.gp import gp_Vec,gp_Ax2,gp_Pnt,gp_Dir
from OCP.BRepPrimAPI import BRepPrimAPI_MakeCylinder
from OCP.BRepAlgoAPI import BRepAlgoAPI_Cut
from OCP.StlAPI import StlAPI_Writer
o='switch_row.step' if os.path.exists('st7/switch_row.step') else 'dash_switch_row.step'
if not os.path.exists('st7b/'+o): shutil.copy('st7/'+o,'st7b/'+o)
S=smap(rd('st7b/'+o),TopAbs_SOLID); k=max(range(len(S)),key=lambda i:cen(S[i])[0]); print(len(S),'cap at',np.round(cen(S[k]),1))
m=trimesh.load('b9/switch_row.stl'); m.merge_vertices(digits_vertex=4); c=max(m.split(only_watertight=False),key=lambda x:x.bounds[0][0]); 
hf=c.facets_normal[c.facets_area.argmax()]; n=hf*np.sign(hf[2]); print('axis',n.round(3))
# hole in the surround: rays along the axis
g=trimesh.load('interior/stl/shifter_surround.stl'); u=np.cross([0,0,1.],n); u/=np.linalg.norm(u); t=np.cross(n,u); C=c.vertices.mean(0); r=np.arange(-20,20.1,.4); G=np.stack(np.meshgrid(r,r),-1).reshape(-1,2); P=C+G[:,:1]*u+G[:,1:]*t+30*n
hit=np.zeros(len(P),bool); l,i,_=g.ray.intersects_location(P,np.tile(-n,(len(P),1)),multiple_hits=False); top=np.median((l-C)@n); hit[i]=True
import cv2; lab=cv2.connectedComponents((~hit).reshape(len(r),-1).astype(np.uint8))[1]; j=lab[len(r)//2,len(r)//2]; H=G[(lab==j).ravel()]; ctr=(H.max(0)+H.min(0))/2; R=np.ptp(H,axis=0)/2; print('hole center offset',ctr.round(2),'radius',R.round(2),'face height',round(top,2)); q=np.array([(c.vertices-C)@u,(c.vertices-C)@t]).T; cc=(q.max(0)+q.min(0))/2; cr=np.ptp(q,axis=0).max()/2; ct=((c.vertices-C)@n).max(); print('cap offset',cc.round(2),'radius',round(cr,2),'top',round(ct,2))
assert 12<R.mean()<16 and abs(R[0]-R[1])<1
d=(ctr-cc)@np.array([u,t]); T=gp_Trsf(); T.SetTranslation(gp_Vec(*map(float,d))); S[k]=BRepBuilderAPI_Transform(S[k],T,True).Shape()
A=C+ctr@np.array([u,t])+(top-9)*n; ax=gp_Ax2(gp_Pnt(*map(float,A)),gp_Dir(*map(float,n))); ro=float(R.mean()-.25); ri=float(cr+.3); Z=BRepAlgoAPI_Cut(BRepPrimAPI_MakeCylinder(ax,ro,9.8).Shape(),BRepPrimAPI_MakeCylinder(ax,ri,9.8).Shape()).Shape(); S+=smap(Z,TopAbs_SOLID); save(S,o)
BRepMesh_IncrementalMesh(Z,.03,False,.15,True); StlAPI_Writer().Write(Z,'work/col.stl'); W=[x for x in m.split(only_watertight=False)]; 
for x in W:
    if x.bounds[0][0]==c.bounds[0][0]: x.vertices=x.vertices+d
M=trimesh.util.concatenate(W+[trimesh.load('work/col.stl')]); M.merge_vertices(digits_vertex=4); M.export('n7/switch_row.stl'); print('moved',d.round(2),'ring',round(ri,2),round(ro,2),'closed',M.is_watertight,round(M.volume/1e3,2),round(sum(vol(x) for x in S),2))
