"""moves work/p463 parts (local axes) to car axes, work/n463/{stl,light}"""
import sys,os;sys.path[:0]=['project/w/s3','project/w/cad3/sheets','work']
import fin462 as F,trimesh
from sdfkit import decimate
F.O='work/n463/';[os.makedirs(F.O+d,exist_ok=True) for d in('stl','light','step')]
def one(a):
    n,f,c1,c2=a;t=trimesh.load(f)
    for d,c in(('stl',c1),('light',c2)):
        if c:F.put(decimate(t,c,.35) if len(t.faces)>c else t,n,d)
J=[('cylinder-head','work/p463/head_full.stl',19600,70000),('lower-timing-case','work/p463/case_full.stl',19400,60000),('lower-timing-case-gasket','work/p463/case_gasket.stl',12000,20000)]
if __name__=='__main__':
    from multiprocessing import Pool
    sel=sys.argv[1:]
    with Pool(3) as p:p.map(one,[j for j in J if not sel or j[0] in sel])
    for d in('stl','light'):
        for f in sorted(os.listdir('work/p463/'+d)):
            if not sel or f[:-4] in sel:F.put(trimesh.load('work/p463/%s/%s'%(d,f)),f[:-4],d)
