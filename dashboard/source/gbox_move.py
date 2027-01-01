"""Moves three parts that hang on the glove box surround to its new place (rigid moves of the shapes in gaps2.py)."""
import sys; sys.path.insert(0,'project/dash'); sys.argv=['x']
import numpy as np,trimesh,json,shutil
from brep import *
from OCP.BRepTools import BRepTools
from OCP.BRep import BRep_Builder
from OCP.TopoDS import TopoDS_Shape
from OCP.gp import gp_Trsf,gp_Ax3,gp_Pnt,gp_Dir
def tf(o,x,z): t=gp_Trsf(); t.SetTransformation(gp_Ax3(gp_Pnt(*map(float,o)),gp_Dir(*map(float,z)),gp_Dir(*map(float,x))),gp_Ax3()); return t
CL=trimesh.load('gbo/dash_lower_closing.0.stl'); LE=trimesh.load('gbo/dash_lower_end.0.stl'); O={}
def under(x,y): p,_,_=CL.ray.intersects_location([[x,y,400.]],[[0,0,1.]]); return p[p[:,2].argmin()]
def near(m,p): q,_,i=trimesh.proximity.closest_point(m,[p]); return q[0],m.face_normals[i[0]]
def rel(a,b): t=b.Multiplied(a.Inverted()); return t
U_=lambda v:np.array(v,float)/np.linalg.norm(v)
def frame(o,x,z): z=U_(z); x=np.array(x,float); x=U_(x-z*(x@z)); return tf(o,x,z)
# lower trim: its bosses reach the closing panel from below
a,b,c,d=under(-545,850),under(-353,850),under(-353,715),under(-545,715); c0=(a+b+c+d)/4; n=np.cross((b+c-a-d),(a+b-c-d)); n=n if n[2]>0 else -n; n=U_(n); x=U_((b+c-a-d)); q=c0; h=min((np.array(p)-c0)@n for p in(a,b,c,d,under(-449,780),under(-449,850),under(-449,715)))
O['dash_lower_trim_right']=[(0,rel(frame((-449,902,544.5),(1,0,0),(0,-46,180)),frame(c0+n*(h-9.05),x,n)))]
# small cover: against the closing panel, same X and Y
m=trimesh.load('gout/dash_small_cover.0.stl'); b0=m.bounds; cx,cy=b0.mean(0)[:2]; cy-=22; u=under(cx,cy); w1,w2,w3=under(cx-10,cy),under(cx+10,cy),under(cx,cy-12); n2=np.cross(w2-w1,u-w3); n2=U_(n2 if n2[2]>0 else -n2)
print('small cover',b0.round(),'panel',u.round(1),n2.round(3)); SC=(cx,cy,u,n2)
import glob
json.dump(None,open('work/x','w'))
def rd(f): s=TopoDS_Shape(); BRepTools.Read_s(s,f,BRep_Builder()); return s
src=rd('gout/dash_small_cover.0.brep')
FL=[(k,m.face_normals[i],m.area_faces[i]) for k,i in enumerate(np.argsort(-m.area_faces)[:6])]; print(FL)
if __name__=='__main__':
    J=json.load(open('gout/parts.json')); NJ=json.load(open('gbo/parts.json')); 
    g=max(range(len(m.faces)),key=lambda i:m.area_faces[i]); nz=m.vertices[:,2]; top=m.vertices[nz>nz.max()-.01]; print('top pts',top.round(1)[:4])
    f0=U_(np.linalg.svd((m.vertices-m.vertices.mean(0)))[2][-1]); f0=f0 if f0[2]>0 else -f0; pr=(m.vertices@f0).max(); c1=m.vertices.mean(0); c1=c1+f0*(pr-c1@f0); O['dash_small_cover']=[(0,rel(frame(c1,(1,0,0),f0),frame(u-n2*.05,(1,0,0),n2)))]
    O['dash_trim_screw_caps']=[]      # the cap at the glove box is dash_lower_end_button; only the one at the knee panel stays
    for nme,L in O.items():
        N=J[nme]['n']; sk=1 if nme=='dash_trim_screw_caps' and N==2 else 0; N-=sk
        for i in range(N):
            s=rd(f'gout/{nme}.{i+sk}.brep'); t=dict(L).get(i); me=trimesh.load(f'gout/{nme}.{i+sk}.stl')
            if t:
                s=mv(s,t); T=np.array([[t.Value(r,c) for c in(1,2,3,4)] for r in(1,2,3)]+[[0,0,0,1]]); me.apply_transform(T)
            BRepTools.Write_s(s,f'gbo/{nme}.{i}.brep'); me.export(f'gbo/{nme}.{i}.stl'); print(nme,i,me.bounds.round().tolist())
        NJ[nme]=dict(title=J[nme]['title'],n=N,col=J[nme]['col'],mat='plastic',det='approximate',src='',area='Cabin details')
    json.dump(NJ,open('gbo/parts.json','w'),indent=1)
