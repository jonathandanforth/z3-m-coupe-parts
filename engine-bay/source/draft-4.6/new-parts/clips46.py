import sys,json,os,numpy as np
sys.path[:0]=['project/w/s2','project/w/cad3'];os.chdir('project/w/s2')
from cablepos import *
W=[('01','fender-harness',1,-196),('05','fender-cable',1,-68),('12','fender-harness',1,-222),('15','fender-harness',1,-64),('16','fender-harness',1,55),('27','fender-branch',1,-200)]
o=json.load(open('clips.json'))
for k,n,ax,v in W:
    L=[]
    for dv in (0,-6,6,-12,12,-20,20,-30,30):
        g=grab(n,ax,v+dv)
        if g is None:continue
        q,d,nn=wall(g[0]);L.append(dict(p=g[0].round(2).tolist(),d=g[1].round(4).tolist(),r=round(float(g[2]),2),rmax=round(float(g[4]),2),q=q.round(2).tolist(),w=round(d,2),n=nn.round(4).tolist()))
    o[k]=dict(cable=n,at=L);print(k,n,[(l['w'],l['r'],l['rmax']) for l in L])
json.dump(o,open('work/clips46.json','w'))
