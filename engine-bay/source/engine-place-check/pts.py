"""triangulated points of the nine open-hood photos against the parts of 4.6.4: which part is next, how far and which way"""
import numpy as np,trimesh,json,csv,os
P=np.loadtxt('overlay-check/cameras/open-hood-points.csv',delimiter=',',skiprows=1);X=P[:,:3].copy();X[:,2]+=10
D='project/w/d3/light/';R=json.load(open('work/R464.json'))
def bb(f):d=np.fromfile(f,dtype=np.uint8)[84:].reshape(-1,50)[:,12:48].copy().view('<f4').reshape(-1,3);return d.min(0),d.max(0)
q=(abs(X[:,0])<330)&(X[:,1]>-250)&(X[:,1]<520)&(X[:,2]>450);X=X[q];print(len(X),'points over the engine')
best=np.full(len(X),1e9);who=['']*len(X);vec=np.zeros((len(X),3));S=None
for n in R:
    l,h=bb(D+n+'.stl');k=((X>l-25)&(X<h+25)).all(1)
    if not k.any():continue
    m=trimesh.load(D+n+'.stl');c,d,_=trimesh.proximity.closest_point(m,X[k])
    for i,cc,dd in zip(np.where(k)[0],c,d):
        if dd<best[i]:best[i]=dd;who[i]=n;vec[i]=X[i]-cc
from collections import defaultdict
G=defaultdict(list)
for i,w in enumerate(who):
    if w:G[w].append(i)
for w,i in sorted(G.items(),key=lambda a:-len(a[1])):print(f'{w:34s} n {len(i):3d} median dist {np.median(best[i]):5.1f}  mean offset {vec[i].mean(0).round(1)}')
np.savez('pts.npz',X=X,best=best,who=np.array(who),vec=vec)
