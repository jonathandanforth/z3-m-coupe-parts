import sys;sys.path.insert(0,'work')
import numpy as np,trimesh,matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
from ef2 import *
d=np.load('project/w/s2/car3.npz');v=d['v'].copy();print(v.min(0),v.max(0))
S=trimesh.Trimesh(v,d['f'],process=False);D='project/w/d3/stl/'
us=[160,77,-14,-60,-110,-198,-250,-300,-320];fig,ax=plt.subplots(3,3,figsize=(24,20))
M=[(n,trimesh.load(D+n+'.stl'),c) for n,c in(('valve-cover','b'),('valve-cover-bolts','m'),('ignition-coils','g'),('cylinder-head','c'),('intake-manifold','orange'),('coil-plate','y'),('engine-cover-left','r'),('oil-filler-cap','brown'))]
for a,u in zip(ax.ravel(),us):
    o=O+Fw*u
    for n,m,c in [('scan',S,'k')]+M:
        s=trimesh.intersections.mesh_plane(m,Fw,o)
        if len(s):
            q=np.c_[(s.reshape(-1,3)-O)@Q,(s.reshape(-1,3)-O)@H].reshape(-1,2,2)
            for x in q:a.plot(x[:,0],x[:,1],c,lw=1.6 if n=='scan' else .7)
    a.plot([107,116,83,-107],[365,356,268,365],'r+',ms=14);a.set_xlim(-180,240);a.set_ylim(230,480);a.set_aspect('equal');a.grid(alpha=.4);a.set_title('u=%d'%u)
plt.tight_layout();plt.savefig('work/vcsec.png',dpi=70)
