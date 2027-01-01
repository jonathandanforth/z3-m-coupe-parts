"""where the shrunk scan sits: same contacts as before (headlight glass, hood gap), for scale 1 and .988"""
import numpy as np,trimesh
from scipy.spatial import cKDTree
from scipy.interpolate import LinearNDInterpolator as LI
from matplotlib.path import Path
D='/home/user/w/';z=np.load(D+'car.npz');v=z['v'];f=z['f'];c=z['c'];n=trimesh.Trimesh(v,f,process=False).vertex_normals
S=lambda q,k=80000:cKDTree(trimesh.sample.sample_surface(trimesh.load(D+f'mstl/{q}.stl'),k,seed=1)[0])
H=S('headlight_left');B=S('front_bumper');F=S('front_fender_left')
hm=trimesh.load(D+'mstl/hood.stl');hv=hm.vertices[hm.vertex_normals[:,2]<-.1];HI=LI(hv[:,:2],hv[:,2])
z0=np.load(D+'bay.npz')['v'];px=np.c_[850-z0[:,0]/.6333,750-(z0[:,2]-50)/.6333]
lens=(n[:,2]>.2)&(z0[:,1]>200)&Path([(445,300),(445,210),(600,185),(830,150),(1000,150),(1000,170),(850,185),(640,225),(500,290)]).contains_points(px)
yel=(n[:,2]>.3)&(c[:,2]<130)&(c[:,0]>150);L=v[lens];Y=v[yel];rng=np.random.default_rng(0);L=L[rng.permutation(len(L))[:3000]];Y=Y[rng.permutation(len(Y))[:20000]]
A=np.array([0,23.,0])
for s in(1,.988):
    print('scale',s);l=(L-A)*s+A;y=(Y-A)*s+A;R=[]
    for dy in range(-16,17,4):
        for dz in range(-24,25,2):
            d=H.query(l+[0,dy,dz])[0];g=HI((y+[0,dy,0])[:,:2])-y[:,2]-dz;R.append((np.median(d),np.percentile(d,90),dy,dz,np.nanpercentile(g,1),np.nanpercentile(g,5),np.nanmedian(g)))
    R.sort()
    for r in R[:6]:print(np.round(r,1))
    for dy in(-8,-4,0,4,8):r=min([r for r in R if r[2]==dy]);print('  dy',dy,np.round(r,1))
    i=[r for r in R if r[2]==0 and r[3] in(-4,0,4,8,10,12)]
    for r in sorted(i,key=lambda r:r[3]):print('  dz',np.round(r,1))
print('--- detail at .988');s=.988;l=(L-A)*s+A;y=(Y-A)*s+A
for dy in(-10,-8,-6):print(dy,[(dz,round(float(np.median(H.query(l+[0,dy,dz])[0])),1)) for dz in range(-2,17,2)])
import sys;sys.path.insert(0,D+'cad')
for q in('hood-stop','radiator-latch','control-box-seal','cowl-seal','fuse-box-lid','front-panel','brake-reservoir-cap','valve-cover','oil-filler-cap'):
    p=trimesh.load(D+f'cad/out/{q}.stl').sample(8000)
    P=(p-A)*s+A;o=[]
    for t in((0,0),(-8,0),(-8,2),(-8,4),(-8,6),(-8,10)):
        X=P+[0,*t];g=HI(X[:,:2])-X[:,2];o.append(round(float(np.nanmin(g)),1))
    print(q,'now',round(float(np.nanmin(HI(p[:,:2])-p[:,2])),1),'after (dy,dz) (0,0) (-8,0) (-8,2) (-8,4) (-8,6) (-8,10)',o)
