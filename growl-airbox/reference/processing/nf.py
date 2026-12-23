import numpy as np
from scipy.spatial import ConvexHull
B=np.load('B.npy',allow_pickle=True).item()
w=B['mafw'];y=-np.array([w[0],0,w[2]]);y/=np.linalg.norm(y);u=np.array([0,1.,0]);x=np.cross(y,u);M=np.array([x,y,u])
o=B['dome'];n=lambda P:(np.asarray(P,float)-o)@M.T
for k in('dome','maf','fun','tab'):print(k,n(B[k]).round(1))
for k in('mafw','funw','tabn'):print(k,(M@B[k]).round(3))
D=np.load('bscan.npz');v=n(D['v']);f=D['f'];c=D['c'].astype(float)
import sys;from r import samp
m=((v[f].mean(1)>[-260,-240,-90])&(v[f].mean(1)<[260,230,420])).all(1);S=samp(v,f[m],c,1.0)
np.savez('bayN.npz',P=S[0].astype(np.float32),C=S[1].astype(np.uint8),N=S[2].astype(np.float32))
T=np.load('Tb.npz');b=np.load('car.npz')['v'];X=np.stack([-b[:,1],b[:,0],b[:,2]],-1)+[0,0,183];st=n((X-T['t'])@T['R']);np.savez('stN.npz',v=st,f=np.load('car.npz')['f'])
print('stock range',st.min(0).round(),st.max(0).round())
def hull(P):
    h=ConvexHull(P);e=h.equations;e=e[e[:,2]>1e-6];return lambda x,y:np.min([-(q[0]*x+q[1]*y+q[3])/q[2] for q in e],0)
# drop loose flying scan bits: use the panels, tower, engine vertices only
near=(v[:,0]>-330)&(v[:,0]<330)&(v[:,1]>-260)&(v[:,1]<330)
H=hull(v[near]);Hs=hull(st);np.save('nearv.npy',v[near])
def tab(F,n_):
    print(n_,'X→',*[f'{x:4d}' for x in range(-160,201,20)])
    for yy in range(140,-201,-20):print(f'y{yy:5d}',*[f'{F(x,yy):4.0f}' for x in range(-160,201,20)])
tab(H,'hull of scan')
def hm(P,x,y,g=10):
    k=(abs(P[:,0]-x)<g)&(abs(P[:,1]-y)<g);return P[k,2].max() if k.any() else np.nan
tab(lambda x,y:hm(st,x,y),'stock top')
