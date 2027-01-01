import sys;sys.path.insert(0,'work');from astar import *
import time,pickle;t=time.time();lo,h,n,D=pickle.load(open('work/free.pkl','rb'));occ=D<=0
import manifold3d as M
for k in('alternator-belt','ac-belt','belt-main','belt-ac','drive-belt','v-belt','serpentine-belt'):
    pass
for f in glob.glob('project/w/d3/stl/*belt*.stl'):
    k=os.path.basename(f)[:-4]
    if 'tension' in k:continue
    g=f'work/n45/{k}.stl';m=trimesh.load(g if os.path.exists(g) else f)
    from sdfkit import man
    K=man(m);sl=m.vertices;y0,y1=np.percentile(sl[:,1],[1,99]);print(k,m.bounds.round(0).tolist())
    # fill the loop: outline in x,z
    s=m.section((0,1,0),(0,(y0+y1)/2,0))
    if s is None:continue
    d=max(s.discrete,key=lambda q:np.ptp(q[:,0])+np.ptp(q[:,2]))[:,[0,2]]
    from matplotlib.path import Path
    X,Z=np.meshgrid(lo[0]+h*np.arange(n[0]),lo[2]+h*np.arange(n[2]),indexing='ij');ins=Path(d).contains_points(np.c_[X.ravel(),Z.ravel()]).reshape(X.shape)
    a,b=np.clip(np.round((np.array((y0-4,y1+4))-lo[1])/h).astype(int),0,n[1]-1);occ[:,a:b+1,:]|=ins[:,None,:]
m=trimesh.load('project/w/d3/stl/engine-fan.stl');b=m.bounds;cx,cz=b[:,0].mean(),b[:,2].mean();R=np.ptp(b[:,0])/2+6;X,Z=np.meshgrid(lo[0]+h*np.arange(n[0]),lo[2]+h*np.arange(n[2]),indexing='ij')
a,b_=np.clip(np.round((np.array((b[0][1]-6,b[1][1]+6))-lo[1])/h).astype(int),0,n[1]-1);occ[:,a:b_+1,:]|=(np.hypot(X-cx,Z-cz)<R)[:,None,:]
D=edt(~occ)*h
for r in(16.5,14,12):
    P,c=way((lo,h,n,D),(-296,-282,425),(-6,-139.5,577),r,40)
    if P is None:print(r,'no way; closest',c);continue
    print(r,len(P),np.round(P[::6]).astype(int).tolist(),'least room',round(min(c[8:-8]),1));np.save('work/way1.npy',P);break
print(round(time.time()-t))
