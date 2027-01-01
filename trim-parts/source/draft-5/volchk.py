import cadquery as cq,trimesh,os,sys
from multiprocessing import Pool
def f(n):
    v=cq.importers.importStep(f'car/{n}.step').solids().vals(); m=trimesh.load(f'car/{n}.stl')
    # independent: signed-distance-free estimate from sliced area
    b=m.bounds; import numpy as np
    return n,sum(s.Volume() for s in v),m.volume,min(s.Volume() for s in v),m.is_winding_consistent
if __name__=='__main__':
    N=sys.argv[1:] or [x[:-5] for x in sorted(os.listdir('car')) if x.endswith('.step')]
    with Pool(8) as p:
        for n,a,b,c,w in p.map(f,N,chunksize=1):
            if abs(a-b)>abs(a)*.01+2 or c<=0 or not w or sys.argv[1:]: print(f'{n:28s} step {a:10.1f} mesh {b:10.1f} smallest {c:8.1f} {w}')
