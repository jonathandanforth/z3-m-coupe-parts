import trimesh,numpy as np,sys
P={n:trimesh.load(f'n6/{n}.stl') for n in('dash_body','passenger_cover','airbag_lid','airbag_lid_frame')}
from scipy import ndimage
s=1.;X,Y=np.meshgrid(np.arange(-330,-90,s),np.arange(792,1075,s)); o=np.c_[X.ravel(),Y.ravel(),np.full(X.size,1000.)]
z=np.full(len(o),-1.)
for m in P.values():
    l,r,_=m.ray.intersects_location(o,np.tile([0,0,-1.],(len(o),1))); np.maximum.at(z,r,l[:,2])
b=(z<800).reshape(X.shape); d=ndimage.distance_transform_edt(b)
L,k=ndimage.label(b,np.ones((3,3)))
for i in range(1,k+1):
    w=L==i
    if w.sum()>5: j=np.argmax(np.where(w,d,0)); print('area',w.sum(),'half width',round(d.flat[j],1),'at',X.flat[j],Y.flat[j],'x',X[w].min(),X[w].max(),'y',Y[w].min(),Y[w].max())
