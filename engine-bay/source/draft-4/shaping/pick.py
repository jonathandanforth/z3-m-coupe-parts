"""pick.py ex,ey,ez,fx,fy,fz,fov u,v u,v ...  : points of the scan under pixels (750 x 640 picture) with the surface normal"""
import sys,numpy as np,trimesh
A=sys.argv;sys.argv=['x']
from persp import *
def scan():
    sm=scanmesh();return trimesh.Trimesh(np.asarray(sm.points),np.asarray(sm.faces).reshape(-1,4)[:,1:],process=False)
def pick(S,cam,uv,size=(750,640)):
    e,f,fv=np.array(cam[:3]),np.array(cam[3:6]),cam[6];d=(f-e)/np.linalg.norm(f-e);r=np.cross(d,(0,0,1));r/=np.linalg.norm(r);u=np.cross(r,d);k=np.tan(np.radians(fv/2))/(size[1]/2)
    D=np.array([d+r*(a-size[0]/2)*k-u*(b-size[1]/2)*k for a,b in uv]);D/=np.linalg.norm(D,axis=1)[:,None]
    T=S.triangles;o=[]
    for q in D:
        h,it=mt(T,e,q)
        o.append((h,it))
    return o
def mt(T,e,q):
    a=T[:,0];e1=T[:,1]-a;e2=T[:,2]-a;p=np.cross(q,e2);det=(e1*p).sum(1);det[abs(det)<1e-9]=1e-9;t=e-a;u=(t*p).sum(1)/det;w=np.cross(t,e1);v=(w@q)/det;s=(e2*w).sum(1)/det
    ok=np.where((u>=0)&(v>=0)&(u+v<=1)&(s>1))[0]
    if not len(ok):return None,None
    i=ok[np.argmin(s[ok])];n=np.cross(e1[i],e2[i]);n/=np.linalg.norm(n);n=n if n@q<0 else -n;return e+q*s[i],n
if __name__=='__main__':
    S=scan();c=list(map(float,A[1].split(',')))
    for a in A[2:]:
        uv=tuple(map(float,a.split(',')));(h,n),=pick(S,c,[uv]);print(a,'->',None if h is None else (h.round(1).tolist(),n.round(2).tolist()))
