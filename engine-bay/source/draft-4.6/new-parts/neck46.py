"""4.6: filler neck of the valve cover moved under the cap, whose place comes from two close photos (4 mm in, 9 mm to the rear)"""
import trimesh,numpy as np
S='project/w/d3_451/';O='project/w/s2/t46/old46/'
import sys;sys.path.insert(0,'.')
from field46 import TE,M as R,PV,TR
inv=lambda p:(np.asarray(p,float)-PV-TR)@R+PV
c=inv([-145.,-27.3,770.]);n=np.array([0,np.sin(np.arctan(.0396)),np.cos(np.arctan(.0396))]);print('neck, frame of 4.5.1',c.round(1),TE(c[None]))
for d in('stl/','light/'):
    for k in('valve-cover',):
        m=trimesh.load(S+d+k+'.stl');V=np.asarray(m.vertices);r=np.linalg.norm((V-c)-np.outer((V-c)@n,n),axis=1);w=np.clip((95-r)/45,0,1);w=(w*w*(3-2*w));h=(V-c)@n;w=w*np.clip((h+60)/25,0,1);m.vertices=V+w[:,None]*[-4,9.3,-.4];m.export(O+d+k+'.stl');print(k,m.is_watertight,(r<40).sum())
