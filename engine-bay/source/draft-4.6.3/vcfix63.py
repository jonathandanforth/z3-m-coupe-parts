import sys;sys.path[:0]=['project/w/s3','project/w/cad3/sheets','work']
import trimesh;from untangle63 import untangle;from dec63 import good,re;from sdfkit import man
from multiprocessing import Process
t=trimesh.load('work/p463/valve-cover-full.stl');r=untangle(t,16,.3,'full');r.export('work/p463/valve-cover-full2.stl')
def j(n,d):
    g=good(re(r) if 0 else r,n);p=[q for q in g.split(only_watertight=False) if q.volume>0];g=max(p,key=lambda q:q.volume);g=untangle(g,24,.25,d);g.export('work/n463/%s/valve-cover.stl'%d);q=trimesh.load('work/n463/%s/valve-cover.stl'%d);print(d,q.is_watertight,len(q.faces),round(q.volume/t.volume,5))
P=[Process(target=j,args=a) for a in((19800,'stl'),(120000,'light'))];[p.start() for p in P];[p.join() for p in P]
