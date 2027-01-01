"""lengthwise sections through the front of the engine: scan (black), parts (colors), planes read from the photos (red)"""
import sys;sys.path.insert(0,'work')
import numpy as np,trimesh,matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
from ef2 import *
d=np.load('project/w/s2/car3.npz');S=trimesh.Trimesh(loc(d['v']),d['f'],process=False);D='project/w/d3/stl/'
N=[('timing-cover','b'),('chain-housing-nose','r'),('valve-cover','c'),('cam-adjuster','m'),('thermostat-housing','g'),('lower-timing-case','orange'),('cylinder-head','0.6'),('water-pump','y'),('oil-filter-housing','brown'),('camshaft-intake','k'),('cam-adjuster-cylinder','pink'),('upper-radiator-hose','lime'),('lower-radiator-hose','lime'),('timing-chain-camshafts','0.3')]
M=[]
for n,c in N:
    m=trimesh.load(D+n+'.stl');m.vertices=loc(m.vertices);M.append((n,m,c))
Q0=[-110,-60,-20,20,62,85,110,140];fig,ax=plt.subplots(2,4,figsize=(34,20))
for a,q in zip(ax.ravel(),Q0):
    for n,m,c in [('scan',S,'k')]+M:
        s=trimesh.intersections.mesh_plane(m,(0,1,0),(0,q,0))
        for i,x in enumerate(s):a.plot(x[:,0],x[:,2],c,lw=2 if n=='scan' else 1,label=n if i==0 else None)
    a.axvline(269.5,color='r',ls=':');a.axvline(283.5,color='r',ls=':');a.axvline(199.4,color='r',ls=':');a.axhline(211.4,color='r',ls=':');a.axhline(351.4,color='r',ls=':');a.set_xlim(140,350);a.set_ylim(190,460);a.set_aspect('equal');a.grid(alpha=.4);a.set_title('q=%d'%q);a.legend(fontsize=7)
plt.tight_layout();plt.savefig('work/frsec.png',dpi=56)
