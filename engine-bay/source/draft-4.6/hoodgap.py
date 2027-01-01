"""gap between every part (master heights) and the closed hood, bumper, gill, side panel, windshield"""
import trimesh,numpy as np,os,sys
from trimesh.ray.ray_triangle import RayMeshIntersector
D='project/w/d3/stl/';H=trimesh.load('work/body/hood.stl')
# height map of the hood's underside on a 4 mm grid
xs=np.arange(-824,825,4.);ys=np.arange(-748,877,4.);X,Y=np.meshgrid(xs,ys);o=np.c_[X.ravel(),Y.ravel(),np.full(X.size,1200.)]
import pyvista as pv
# rasterize lowest and highest surface by sampling
P=trimesh.sample.sample_surface(H,6000000)[0];ix=np.round((P[:,0]+824)/4).astype(int);iy=np.round((P[:,1]+748)/4).astype(int);k=(ix>=0)&(ix<len(xs))&(iy>=0)&(iy<len(ys));Zu=np.full((len(ys),len(xs)),np.inf);Zt=np.full_like(Zu,-np.inf);np.minimum.at(Zu,(iy[k],ix[k]),P[k,2]);np.maximum.at(Zt,(iy[k],ix[k]),P[k,2]);np.savez('work/hoodmap.npz',Zu=Zu,Zt=Zt)
r=[]
for f in sorted(os.listdir(D)):
    m=trimesh.load(D+f);V=m.vertices-[0,0,10] if len(m.vertices)>3000 else trimesh.sample.sample_surface(m,3000)[0]-[0,0,10];i=np.round((V[:,0]+824)/4).astype(int);j=np.round((V[:,1]+748)/4).astype(int);k=(i>=0)&(i<len(xs))&(j>=0)&(j<len(ys));V=V[k]
    if not len(V):continue
    u=Zu[j[k],i[k]];g=u-V[:,2];g=np.where(np.isfinite(g),g,99);q=np.argmin(g)
    if g[q]<4:r.append((round(float(g[q]),1),f[:-4],V[q].round(0).astype(int).tolist(),int((g<0).sum()),len(g)))
for a in sorted(r):print(a)
