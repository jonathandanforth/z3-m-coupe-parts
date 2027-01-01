import sys;sys.argv=['x'];exec(open('work/w/edge/f.py').read().split("Y0,Y1,Z0,Z1")[0])
def sol(k,p,X):
    r=R.from_rotvec(p[:3]).inv(); C=r.apply(-p[3:6])+[740,1385,560]; d=r.apply(np.r_[(np.array(p0_[k])-CC[k])/p[6],1]); return (C+d*(X-C[0])/d[0])[1:].round(1)
# latch mouth read in both yellow photos, hinge nuts in the black one; same 7-photo cameras
q=1.024; obs=dict(b=dict(mouth_u=(238,726),mouth_l=(251,790),cr=(309,1220),cf=(1908,1155)),c=dict(mouth_u=(2048-1828,743),mouth_l=(2048-1812,807),cr=(2048-1714,1202),cf=(2048-128,1133)))
for k in 'bc':
    for n,uv in obs[k].items():
        p0_={k:uv}; X=776 if n[0]=='c' else 679; print(k,n,'at X',X,sol(k,z[k],X))
import numpy as np
d=np.load('work/w/ov/cams7_good.npz',allow_pickle=True); [print(n,x.round(1)) for n,x in zip(d['N'],d['X']) if n[:3] in('lat','cf','cr','n1','n3','bez','cli')]
S=trimesh.load('work/w/out/door_shell.stl'); print('model latch: Y 1865-1890, Z 543-575')
I='interior/stl/'
m=trimesh.load(I+'door_lock_button.stl'); bb=m.bounds; X=bb[:,0].mean(); print('button model',bb.round(1).tolist())
for k,uv in dict(b=(413*q,256*q),c=(2048-1631*q,263*q)).items():
    p0_={k:uv}; print(k,'button tip at X',round(X,1),sol(k,z[k],X),'X+10',sol(k,z[k],X+10))
m=trimesh.load(I+'door_airbag_tag.stl'); bb=m.bounds; X=bb[:,0].mean(); print('tag model',bb.round(1).tolist())
for k,uv in dict(b=(376*q,683*q),c=(2048-1649*q,700*q)).items(): p0_={k:uv}; print(k,'tag center',sol(k,z[k],X))
# skin edges in both photos against the skin of the car model
sk=trimesh.load('work/w/m/Door_left.stl'); print('skin',sk.bounds.round(1).tolist())
