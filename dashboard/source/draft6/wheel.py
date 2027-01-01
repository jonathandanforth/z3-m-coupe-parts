import sys; sys.argv=['x']
from ov6 import *
from scipy.optimize import least_squares
from scipy.spatial import ConvexHull
S='interior/stl/steering_wheel_'
rim=trimesh.load(S+'rim.stl').vertices+WH; bad=trimesh.load(S+'badge.stl').vertices+WH; mp=trimesh.load(S+'m_plate.stl').vertices+WH; ins=trimesh.load(S+'spoke_inserts.stl').vertices+WH
rc=rim.mean(0); U,s,V=np.linalg.svd((rim-rc)[::20],full_matrices=False); ax=V[2]; ax=ax if ax[1]>0 else -ax; print('rim centre',rc.round(1),'axis',ax.round(3),'tilt',np.degrees(np.arcsin(ax[2])).round(1),'R out',np.linalg.norm((rim-rc)-np.outer((rim-rc)@ax,ax),axis=1).max().round(1),'badge ahead',((bad.mean(0)-rc)@ax).round(1), 'M', ((mp.mean(0)-rc)@ax).round(1))
rs=rim[::7]; bs=bad.mean(0); ms=mp.mean(0); xl=ins[ins[:,0]>300]; xr=ins[ins[:,0]<300]
ex=np.array([1.,0,0]); up=np.cross(ex,ax)
def pose(q,P):
    dx,dz,da,pit,yaw,ph=q[:6]; R=Ro.from_rotvec(ax*np.radians(ph)).as_matrix(); R=Ro.from_rotvec(up*np.radians(yaw)).as_matrix()@Ro.from_rotvec(ex*np.radians(pit)).as_matrix()@R
    return (np.atleast_2d(P)-rc)@R.T+rc+ex*dx+up*dz+ax*da
A=np.radians(np.arange(0,360,15)); D=np.c_[np.cos(A),np.sin(A)]
# rim outline clicked on the photo (outer edge), px
O=np.array([(235,480),(252,340),(300,235),(385,160),(500,108),(625,90),(745,107),(860,165),(945,245),(998,350),(1017,480),(1003,600),(955,700),(880,780),(780,840),(640,868),(500,846),(400,790),(320,700),(263,610)],float)
def res(q,full=False):
    c=C['dv']; h=proj(c,pose(q,rs)); H=h[ConvexHull(h).vertices]; r=[]
    seg=np.roll(H,-1,0)-H
    for p in O:
        t=np.clip(((p-H)*seg).sum(1)/(seg**2).sum(1),0,1); d=H+seg*t[:,None]-p; k=np.linalg.norm(d,axis=1).argmin(); r+=list(d[k])
    e=proj(c,pose(q,[bs,ms]))-np.array([(630.5,497),(608.5,771)]); 
    return np.r_[r,e.ravel()*2] if not full else (np.linalg.norm(np.array(r).reshape(-1,2),axis=1).round(1),e.round(1))
print('before',res(np.zeros(6),1))
W=np.array([.05,.05,.03,.3,.3,.05])
f=lambda q:np.r_[res(q),q*W]
r=least_squares(f,np.zeros(6),x_scale=[5,5,5,1,1,2],diff_step=1e-2); print('after',r.x.round(1),res(r.x,1))
r2=least_squares(lambda q:np.r_[res(np.r_[q[:3],0,0,q[3]]),q*.03],np.zeros(4),x_scale=[5,5,5,2],diff_step=1e-2); print('no tilt',r2.x.round(1),res(np.r_[r2.x[:3],0,0,r2.x[3]],1))
pickle.dump(r.x,open('work/ov/wheel.pkl','wb'))
