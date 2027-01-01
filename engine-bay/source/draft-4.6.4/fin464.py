import sys;from apron464 import *
import trimesh
from scipy.spatial import cKDTree
def dev(a,b):
    """how far the thinned mesh lies from the full one"""
    p,i=trimesh.sample.sample_surface(b,20000,seed=2);_,d,_=trimesh.proximity.closest_point(a,p[:3000]);return np.percentile(d,[50,99,100]).round(3)
def out(m,n,caps):
    for w,c in caps:
        t=decimate(m,c);k=man(t);u=unman(k);f=f'work/n464/{w}/{n}.stl';u.export(f);r=trimesh.load(f);print(n,w,len(r.faces),r.is_watertight,'bodies',len(k.decompose()),'genus',k.genus(),'volume %.4f'%(r.volume/m.volume),'off',dev(r,m))
if __name__=='__main__':
    for n,c in(('front-apron',44000),('front-apron-right',44000),('front-panel',52000)):
        if len(sys.argv)>1 and n not in sys.argv[1:]:continue
        out(trimesh.load(f'work/fit_{n}.stl'),n,(('light',c),('stl',19600)))
