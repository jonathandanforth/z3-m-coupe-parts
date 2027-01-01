"""head 4.6.2: takes the neighbours out of the raw head; writes local work/p463/head_full.stl"""
import sys,os;sys.path[:0]=['project/w/s3','project/w/cad3/sheets','work']
import numpy as np,manifold3d as M,trimesh
from lo import lo
from sdfkit import man,unman
from dec63 import closed,good
from manifold462 import cyl3
import time;t0=time.time()
def mm(t):
    g=M.Manifold()
    for b in t.split(only_watertight=False):
        q=M.Mesh(np.asarray(b.vertices,'f4'),np.asarray(b.faces,'u4'));q.merge();k=M.Manifold(q)
        if k.status()==M.Error.NoError:g=g+(k if k.volume()>0 else M.Manifold())
    return g
K=man(trimesh.load('work/h463_raw.stl'));v0=K.volume()
K=K-cyl3((226.5,61.5,342.3),(1,0,0),9.6,49.8,n=180)                         # room for the camshaft's trigger wheel
for n in('cylinder-head-studs','valve-cover-bolts','cylinder-head-rear-plug','oxygen-cable-shield-bolt','intake-port-seals','timing-chain-tensioner','cylinder-head-front-plug','cylinder-head-side-plug','lower-timing-case-bolts','cam-adjuster','intake-stud-sleeves','coolant-plug','manifold-nuts','heater-hose-in','heater-outlet-bolts','thermostat-housing-bolts','camshaft-sensor','camshaft-sensor-bolt','valve-guides','spark-plugs','coolant-sensor','thermostat','thermostat-ring','lifting-eye-bolt','cylinder-head-bolts','upper-timing-case-nuts','camshaft-sprocket-intake','timing-chain-camshafts','camshaft-sprocket-exhaust','vacuum-pipe','intake-stud-sleeves','exhaust-manifold-studs','exhaust-gaskets','timing-chain-main','thermostat-housing'):
    f='work/p463/stl/%s.stl'%n;t=trimesh.load(f) if os.path.exists(f) else lo(n);c=mm(t);v=(K^c).volume()
    if v>1:K=K-c;print(n,round(v),end='; ')
d=sorted(K.decompose(),key=lambda x:-x.volume());print('\nbodies',[round(x.volume()/1e3,2) for x in d[:5]],'from',round(v0/1e3,1));t=closed(d[0]);t.export('work/p463/head_full.stl');print(t.is_watertight,len(t.faces),round(time.time()-t0))
