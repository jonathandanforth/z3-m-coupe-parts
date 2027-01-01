import numpy as np, trimesh, shapely, doorfield as F, glob, os, sys
D='work/w/nt/doorstl23/'
ys=np.arange(950,1290,10.); zs=np.arange(528,392,-8.); G=np.array([(560.,y,z) for z in zs for y in ys])
def toM(Q): P=F.tocar(Q); P[:,1]=1820+1.0147*(P[:,1]-1820); return P+np.c_[0*P[:,0],11+9*(P[:,1]-904)/930,0*P[:,0]+4]
o=toM(G); e=toM(G+[1,0,0])-o; best=np.full(len(G),np.inf); who=np.full(len(G),'',dtype=object)
# each place looks at a 10 x 8 mm patch, so that small nuts are not missed
for f in glob.glob(D+'*.stl'):
    n=os.path.basename(f)[:-4]; t=trimesh.load(f); b=t.bounds
    if b[1][1]<950 or b[0][1]>1330 or b[1][2]<390 or b[0][2]>545 or b[1][0]<600 or 'card' in n or 'panel' in n: continue
    for dy in(-5,0,5):
        for dz in(-4,0,4):
            l,i,_=t.ray.intersects_location(o+[0,dy,dz],e,multiple_hits=True)
            for p,k in zip(l,i):
                v=(p-o[k])@e[k]
                if v<best[k]: best[k]=v; who[k]=n
S=(560+best-668).reshape(len(zs),len(ys)); W=who.reshape(S.shape); np.savez('work/w/b137/s23.npz',S=S,ys=ys,zs=zs)
L={n:chr(97+i) for i,n in enumerate(sorted(set(who)))}; print(L); print('depth behind the flat face of the first thing met'); print('z\\y ',*(f'{int(y):5d}' for y in ys[::2])); [print(int(z),*(f'{v:4.1f}{L[w]}' if v<90 else '    .' for v,w in zip(r[::2],q[::2]))) for z,r,q in zip(zs,S,W)]
