import sys; sys.path[:0]=['work/ov','work/w']
from ov import *; from surf import TL
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
B='m-coupe-master/body-current-2026-12-29/'; bod=[trimesh.load(B+n+'.stl') for n in('quarter','rear_bumper','hatch')]
pts,sd=pickle.load(open('rear_pts.pkl','rb')); sc={}
for n,c in (('d0334af9','g'),('95e8fc98','r'),('984a12fe','b')):
    d=np.load(f'scan/r_{n}.npz'); t=np.load(f'scan/Tr_{n}.npz'); V=float(t['s'])*d['P']@t['R'].T+t['t']; T=V[d['F']]; k=T[:,:,1].max(1)>2600; sc[n]=(trimesh.Trimesh(T[k].reshape(-1,3),np.arange(3*k.sum()).reshape(-1,3),process=False),c)
fig,ax=plt.subplots(2,3,figsize=(16,11))
for a,x in zip(ax.ravel(),(400,450,505,600,677,700)):
    for m in bod:
        s=trimesh.intersections.mesh_plane(m,[1,0,0],[x,0,0]); [a.plot(q[:,1],q[:,2],'k',lw=.8) for q in s]
    for n,(m,c) in sc.items():
        for sg,ls in ((1,'-'),(-1,':')):
            s=trimesh.intersections.mesh_plane(m,[1,0,0],[sg*x,0,0]); [a.plot(q[:,1],q[:,2],c+ls,lw=1) for q in s]
    z=np.linspace(572,755,60); a.plot(TL.y(np.full(60,x),z),z,'m',lw=2)
    for n,p in pts.items():
        if abs(p[0]-x)<18: a.errorbar(p[1],p[2],xerr=sd[n][1],fmt='ko'); a.text(p[1],p[2]+3,n)
    y0=float(TL.y(x,660)); a.set_xlim(y0-90,y0+110); a.set_ylim(540,790); a.set_aspect('equal'); a.set_title(f'X {x}'); a.grid(alpha=.3)
plt.tight_layout(); plt.savefig('out/sec2.png',dpi=70)
