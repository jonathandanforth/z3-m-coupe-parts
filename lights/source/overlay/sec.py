import sys; sys.path[:0]=['work/ov','work/ov/scan']
from rect import *
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
B='m-coupe-master/body-current-2026-12-29/'
bod=[trimesh.load(B+n+'.stl') for n in('hood','front_bumper')]
sc={}
for n,c in (('95e8fc98','r'),('984a12fe','b')):
    d=np.load(f'scan/{n}.npz'); t=np.load(f'scan/T_{n}.npz'); V=float(t['s'])*d['P']@t['R'].T+t['t']; T=V[d['F']]; k=(T[:,:,1].min(1)<100); sc[n]=(trimesh.Trimesh(T[k].reshape(-1,3),np.arange(3*k.sum()).reshape(-1,3),process=False),c)
fig,ax=plt.subplots(2,3,figsize=(16,11)); 
for a,x in zip(ax.ravel(),(320,360,450,560,660,695)):
    for m in bod:
        s=trimesh.intersections.mesh_plane(m,[1,0,0],[x,0,0]); [a.plot(q[:,1],q[:,2],'k',lw=.8) for q in s]
    for n,(m,c) in sc.items():
        for sg,ls in ((1,'-'),(-1,':')):
            s=trimesh.intersections.mesh_plane(m,[1,0,0],[sg*x,0,0]); [a.plot(q[:,1],q[:,2],c+ls,lw=1) for q in s]
    z=np.linspace(508,618,40); a.plot(S.y(np.full(40,x),z),z,'m',lw=2)
    y0=float(S.y(x,565)); a.set_xlim(y0-90,y0+130); a.set_ylim(470,680); a.set_aspect('equal'); a.set_title(f'X {x}'); a.grid(alpha=.3)
plt.tight_layout(); plt.savefig('out/sec.png',dpi=70)
