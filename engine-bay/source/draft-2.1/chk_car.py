"""checks: overlaps between parts, clearance to the master body, distance scan->model"""
import numpy as np,trimesh,glob,os,manifold3d as M,preg,run,itertools,sys
def mf(p,mir=False):
    m=trimesh.load(p);v=np.asarray(m.vertices,'f4').copy();f=np.asarray(m.faces,'u4')
    if mir:v[:,0]*=-1;f=f[:,::-1]
    me=M.Mesh(v,np.ascontiguousarray(f));me.merge();return M.Manifold(me)
A={}
for n,p in preg.R.items():
    A[n]=mf(f'car/{n}.stl')
    if p['side']=='left':A[n+'~R']=mf(f'car/{n}.stl',1)
bb={k:np.array(a.bounding_box()).reshape(2,3) for k,a in A.items()}
print('--- overlaps > 1 cm3')
o=[]
for a,b in itertools.combinations(A,2):
    if {preg.R[a.split('~')[0]]['group'],preg.R[b.split('~')[0]]['group']}>={'airbox: growl','airbox: stock'}:continue
    if (bb[a][0]<bb[b][1]).all() and (bb[b][0]<bb[a][1]).all():
        v=(A[a]^A[b]).volume()/1e3
        if v>1:o.append((v,a,b))
for v,a,b in sorted(o)[::-1]:print(f'{v:8.1f} {a} | {b}')
print('--- with body')
for f in sorted(glob.glob('/home/user/w/mstl/*.stl')):
    m=trimesh.load(f);b=m.bounds
    if b[0][1]>620 :continue
    try:k=mf(f)
    except Exception as e:print('skip',os.path.basename(f));continue
    for a in A:
        if (bb[a][0]<b[1]).all() and (b[0]<bb[a][1]).all():
            v=(A[a]^k).volume()/1e3
            if v>.3:print(f'{v:8.1f} {a} | {os.path.basename(f)[:-4]}')
