"""pairs of parts that touched in 4.2 and stand apart in 4.3"""
import json,trimesh,numpy as np,sys
from scipy.spatial import cKDTree as KD
from multiprocessing import Pool
K=json.load(open('kind43.json'))
def S(a):
    D,n=a;m=trimesh.load(f'/home/user/w/{D}/light/{n}.stl');k=int(min(20000,max(500,m.area/12)));return D,n,np.r_[m.vertices,trimesh.sample.sample_surface(m,k,seed=1)[0]]
def P(a):
    x,y,p,q,p2,q2=a;d=KD(q).query(p,distance_upper_bound=6)[0];i=d.argmin()
    if d[i]>2.5:return None
    e=KD(q2).query(p2)[0].min();return (round(float(e),1),round(float(d[i]),1),x,y,p[i].round().tolist()) if e-d[i]>2 else None
if __name__=='__main__':
    with Pool(4) as p:r=p.map(S,[(D,n) for D in('d3','d4') for n in K],chunksize=20)
    A={(D,n):v for D,n,v in r};B={k:(v.min(0),v.max(0)) for k,v in A.items()};J=[]
    M=[n for n in K if K[n]!='B'];N=[n for n in K]
    for x in M:
        for y in N:
            if x==y or (K[x]==K[y]=='E') or (K[y]!='B' and y<x):continue
            a,b=B['d3',x],B['d3',y]
            if (a[0]<b[1]+3).all() and (b[0]<a[1]+3).all():J.append((x,y,A['d3',x],A['d3',y],A['d4',x],A['d4',y]))
    with Pool(4) as p:o=[z for z in p.imap_unordered(P,J,chunksize=8) if z]
    o.sort(reverse=True);print(len(J),len(o))
    for z in o:print(z)
