"""free room round a pipe: nearest surface of every part near its line"""
import csv,os,numpy as np,trimesh
from scipy.spatial import cKDTree
D='project/w/d3/stl/';N='work/n51/'
def cloud(lo,hi,skip=(),n=0.8):
    P=[];L=[]
    for r in csv.DictReader(open('work/ex45/parts.csv')):
        a=r['name']
        if a in skip:continue
        f=N+a+'.stl' if os.path.exists(N+a+'.stl') else D+a+'.stl';m=trimesh.load(f);b=m.bounds
        if (b[0]>hi).any() or (b[1]<lo).any():continue
        t=m.triangles;k=((t.max(1)>=lo)&(t.min(1)<=hi)).all(1)
        if not k.any():continue
        s=m.submesh([np.where(k)[0]],append=True,repair=False)
        c=int(min(s.area/n**2*2,400000))+10;p,_=trimesh.sample.sample_surface(s,c,seed=1);p=p[((p>=lo)&(p<=hi)).all(1)];P.append(p);L+=[a]*len(p)
    return cKDTree(np.vstack(P)),np.array(L)
