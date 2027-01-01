"""Where each cable holder sits: on a real cable of the model, pointing at the nearest sheet metal. Writes clips.json."""
import json,sys,trimesh,numpy as np
from cablepos import *
from scipy.spatial import cKDTree as KD
W=[('01','fender-harness',1,-196),('02','engine-loom-right',1,310),('03','right-harness',1,-107),('04','right-harness',1,5),('05','fender-cable',1,-68),('06','fuse-box-loom',1,195),('08','control-loom',0,-549),('09','control-loom',0,-475),('10','throttle-cable',2,656),('11','cruise-cable',0,474),('12','fender-harness',1,-245),('13','right-sensor-branch',0,-587),('14','ground-wire',2,643),('15','fender-harness',1,-64),('16','fender-harness',1,69),('17','fuel-pipe',2,340),('18','rear-conduit',2,700),('20','ac-line',1,-250),('19','brake-pipe-front-left',1,201),('21','right-ribbed-cable',1,-187),('22','right-headlight-wires',1,-272),('23','engine-loom',0,364),('24','ac-line',1,-133),('26','right-harness',1,117),('27','fender-branch',1,-174),('28','charge-cable',2,741)]
o={}
for k,n,ax,v in W:
    L=[]
    for dv in (0,-10,10,-20,20,-32,32,-44,44,-56,56):
        g=grab(n,ax,v+dv)
        if g is None:continue
        q,d,nn=wall(g[0])
        if any(np.linalg.norm(np.array(l['p'])-g[0])<4 for l in L):continue
        L.append(dict(p=g[0].round(2).tolist(),d=g[1].round(4).tolist(),r=round(float(g[2]),2),rmax=round(float(g[4]),2),q=q.round(2).tolist(),w=round(d,2),n=nn.round(4).tolist()))
    o[k]=dict(cable=n,at=L)
    print(k,n,[(l['w'],l['r']) for l in L])
json.dump(o,open('clips.json','w'))
