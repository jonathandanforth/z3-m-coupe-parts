import trimesh,os
from multiprocessing import Pool
D='project/w/d3/'
def f(n):
    o=[]
    for k in('stl/','light/'):
        m=trimesh.load(D+k+n)
        if not hasattr(m,'faces'):o.append((k+n,'EMPTY'));continue
        if not m.is_watertight:o.append((k+n,'open',len(m.faces)))
        if k=='stl/' and len(m.faces)>=20000:o.append((k+n,len(m.faces)))
        if m.volume<=0:o.append((k+n,'vol',m.volume))
    return o
with Pool(3) as p:print([x for r in p.imap_unordered(f,os.listdir(D+'stl'),8) for x in r])
