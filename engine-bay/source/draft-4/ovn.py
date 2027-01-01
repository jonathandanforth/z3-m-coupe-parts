import sys,glob,os,json,trimesh
import clipfit as cf
from multiprocessing import Pool
N=[os.path.basename(f)[:-4] for f in glob.glob('out/*.stl') if not os.path.exists(cf.DD+os.path.basename(f))]
def mir(n):return None
def go(n):
    m=trimesh.load(f'out/{n}.stl');cf.BB=B;o=cf.ov(m,skip=(n,'control-unit-fairing'));b=m.bounds;a=cf.man(m)
    for k in N:
        if k<=n:continue
        q=trimesh.load(f'out/{k}.stl');c=q.bounds
        if (c[0]>b[1]).any() or (c[1]<b[0]).any():continue
        v=(a^cf.man(q)).volume()
        if v>1:o['+'+k]=round(v)
    return n,{k:v for k,v in o.items() if v>60}
if __name__=='__main__':
    B=cf.boxes()
    N=[n for n in N if n not in('fan-shroud',)]
    with Pool(4) as p:
        for n,o in p.imap_unordered(go,N):
            if o:print(n,dict(sorted(o.items(),key=lambda t:-t[1])))
    print(len(N),'new')
