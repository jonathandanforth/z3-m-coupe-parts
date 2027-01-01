"""heater outlet at the rear of the head after the loose elbow in photo 4 (two screws 29 mm apart, neck 21.5 mm with five ridges), and its hose led to it. Engine coordinates."""
import sys;sys.path[:0]=['project/w/cad3','project/w/cad3/sheets','work']
import numpy as np,trimesh
from sdfkit import *
from pan5 import tocar
from pump5 import many,hexbolt
from ef2 import W
UR=-361.2;C0=np.array((UR,38.,262.));N=np.array((0,.985,.17));N/=np.linalg.norm(N);L=46.
HB=[(36.,276.4),(40.,247.6)];E0=C0+(-19.5,0,0);E1=E0+N*L
def elbow(h=.45):
    P,lo,n=grid((-397,18,236),(-359,90,290),h);u,q,z=P[...,0],P[...,1],P[...,2]
    A=smin(seg(P,C0+(2,0,0),E0,12.2,11.6),seg(P,E0,E0+N*24,11.6,10.4),6.);A=smin(A,seg(P,E0,E1+N*3,9.9),1.5)
    for a,b in HB:A=smin(A,np.maximum(np.hypot(q-a,z-b)-7.6,np.maximum(u-UR,UR-9.-u)),3.)
    A=smin(A,np.maximum(np.maximum(np.abs(q-38-(z-262)*-.14)-7.,np.abs(z-262)-15),np.maximum(u-UR,UR-7-u)),4.)
    A=np.maximum(np.maximum(A,u-UR),(P-E1.astype('f4'))@N.astype('f4'))
    I=smin(seg(P,C0+(6,0,0),E0,8.2),seg(P,E0,E1+N*6,7.9),2.);A=np.maximum(A,-I)
    k=man(polish(mesh(A,lo,h,n),A,lo,h,n));T=np.eye(4)[:3];T[:3,:3]=trimesh.geometry.align_vectors((0,0,1),-N)[:3,:3];T[:,3]=E1;R=M.Manifold()
    for i in range(5):R=R+M.Manifold.cylinder(1.2,9.6,10.8,72).translate((0,0,.3+4.1*i))+M.Manifold.cylinder(1.1,10.8,10.8,72).translate((0,0,1.499+4.1*i))+M.Manifold.cylinder(1.2,10.8,9.6,72).translate((0,0,2.598+4.1*i))
    k=k+(R-M.Manifold.cylinder(40,8.6,8.6,72).translate((0,0,-2))).transform(T)
    for a,b in HB:k=k-M.Manifold.cylinder(40,3.3,3.3,32).rotate((0,90,0)).translate((-385,a,b))-M.Manifold.cylinder(30,7.2,7.2,48).rotate((0,90,0)).translate((UR-9.05-30,a,b))
    return big(unman(k))
t=elbow();print(t.is_watertight,t.bounds.round(1).tolist(),round(t.volume/1e3,2));t.export('work/lo_heater-outlet.stl');save(tocar(t),'heater-outlet',12000,fine=40000)
many([hexbolt((UR-9.1,a,b),(-1,0,0),17,hh=5.6,fl=6.6) for a,b in HB],'heater-outlet-bolts',5000)
# hose: from the neck along the head's rear face into its old line
import hlp
sys.argv=['x']
src=open('project/w/cad3/p3_zi.py').read()
import importlib,ast
lp=[np.ravel(W(*(E1-N*d))) for d in(20,10,0)]+[np.ravel(W(*p)) for p in((-379.5,97,272.5),(-377.5,112,274),(-372,130,274),(-364.5,148,270.5))]
IN2=[(22,407,617),(62,425,615),(95,448,625),(131,470.4,643),(147,477.4,662),(160,480,677),(173,480.5,677),(180,477,667.5),(177.5,471,659),(172.5,463,654.4)]
np.save('work/hosein.npy',np.array([list(map(float,p)) for p in lp]+IN2))
