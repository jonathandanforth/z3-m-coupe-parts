import sys,os;sys.path[:0]=['project/w/s3','project/w/cad3/sheets','work']
import numpy as np,trimesh
from lo import CARV
from sdfkit import decimate,man,unman
import time
O='work/n462/';[os.makedirs(O+d,exist_ok=True) for d in('stl','light','step')]
def put(t,n,d):
    k=man(t);k=sorted(k.decompose(),key=lambda a:-a.volume())
    import manifold3d as M
    tot=sum(a.volume() for a in k);k=[a for a in k if a.volume()>1.] ;g=M.Manifold()
    for a in k:g=g+a
    t=unman(g);t.vertices=CARV(t.vertices);
    if t.volume<0:t.invert()
    t.export(O+d+'/'+n+'.stl');print(d,n,len(t.faces),t.is_watertight,len(k),round(t.volume/1e3,1),flush=True)
def one(a):
    n,f,c1,c2=a;t=trimesh.load(f)
    for d,c in(('stl',c1),('light',c2)):put(decimate(t,c,.35) if c else t,n,d)
if __name__=='__main__':
    from multiprocessing import Pool
    J=[('cylinder-head','work/p462/head_full.stl',19200,60000)]*(len(sys.argv)<2)+[('exhaust-manifold-front','work/mf_front.stl',19200,58000),('exhaust-manifold-rear','work/mf_rear.stl',19200,52000)]
    with Pool(3) as p:p.map(one,J)
    for d in('stl','light'):
        for f in sorted(os.listdir('work/p462/'+d)):
            t=trimesh.load('work/p462/%s/%s'%(d,f));n=f[:-4]
            if n=='exhaust-gaskets' and d=='stl':t=decimate(t,19000)
            put(t,n,d)
