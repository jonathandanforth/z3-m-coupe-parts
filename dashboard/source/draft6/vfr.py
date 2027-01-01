"""planes and corners of the vent openings after the reshaping"""
import numpy as np,pickle,ffd,sys
sys.modules['__main__'].Lat=ffd.Lat; L=pickle.load(open('ffd.pkl','rb'))
import trimesh
D='dashboard/stl/'
def corners(n,x0=None,x1=None):
    m=trimesh.load(D+n+'.stl'); V=m.vertices; f=V[V[:,1]>V[:,1].max()-70]
    # front rim = vertices of the front frame: use the opening of the cover instead
    return m
for side,s in(('right',-1),('left',1)):
    m=trimesh.load(D+f'side_vent_{side}.stl'); 
    a=[] 
    # plane of the front face: largest facets facing the driver
    k=(m.face_normals[:,1]>.6); c=m.triangles_center[k]; A=m.area_faces[k]; N=(m.face_normals[k]*A[:,None]).sum(0); N/=np.linalg.norm(N)
    h=m.vertices@N; F=m.vertices[h>h.max()-3]; u=np.cross([0,0,1],N); u/=np.linalg.norm(u); v=np.cross(N,u); q=np.c_[F@u,F@v]; print(side,'normal',N.round(3),'size',(q.max(0)-q.min(0)).round(1))
    o=N*h.max(); cc=[o+u*x+v*z for x in(q[:,0].min(),q[:,0].max()) for z in(q[:,1].min(),q[:,1].max())]; print(np.array(cc).round()); W=L(np.array(cc)); print('->\n',W.round())
