import trimesh,numpy as np,preg,run,glob,os
from scipy.spatial import cKDTree
from PIL import Image
z=np.load('/home/user/w/samp.npz');k=list(z.keys());P=z[k[0]];C=z[k[1]];rng=np.random.default_rng(1);i=rng.permutation(len(P))[:250000];P=P[i];C=C[i]
S=[];N=[]
for n,p in preg.R.items():
    if 'airbox' in p['group'] or not os.path.exists(f'out/{n}.stl'):continue
    m=trimesh.load(f'out/{n}.stl');q=m.sample(min(60000,max(3000,int(m.area/12))));S.append(q);N+=[n]*len(q)
S=np.concatenate(S);d,j=cKDTree(S).query(P,workers=4);N=np.array(N)
w=(P[:,1]>-600)&(P[:,1]<60)&(P[:,0]<700)&(P[:,2]>430)
print('scan points within 5 / 10 / 20 mm of a modeled part: %.2f %.2f %.2f, median %.1f mm'%(*[(d[w]<x).mean() for x in(5,10,20)],np.median(d[w])))
for n in 'front-apron front-panel air-meter alternator alternator-pulley upper-radiator-hose rail-hose oil-filter-cap oil-filter-housing radiator air-duct fender-harness intake-boot fuel-hose steering-reservoir airbox-dome radiator-latch idle-valve intake-manifold'.split():
    e=d[(N[j]==n)&(d<20)];print(f'{n:22s} {len(e):6d} pts median {np.median(e):.1f} 90% {np.percentile(e,90):.1f}' if len(e) else n)
im=np.full((720,700,3),255,'u1');o=np.argsort(P[:,2]);x=(700-P[o,0]).astype(int);y=(P[o,1]+620).astype(int);ok=(x>=0)&(x<699)&(y>=0)&(y<719);dd=np.clip(d[o]/25,0,1);col=np.c_[255*dd,200*(1-dd),60+0*dd].astype('u1')
for a in(0,1):
    for b in(0,1):im[y[ok]+a,x[ok]+b]=col[ok]
Image.fromarray(im).resize((1050,1080)).save('cover.png')
for (a,b,c,e) in((284,302,-180,-140),(284,302,-120,-80),(284,302,-240,-210),(255,275,-290,-265)):
    q=P[(P[:,0]>a)&(P[:,0]<b)&(P[:,1]>c)&(P[:,1]<e)&(P[:,2]>480)];print((a,c),np.percentile(q[:,2],[5,50,95]).round() if len(q) else None,np.percentile(q[:,0],[5,95]).round() if len(q) else None)
