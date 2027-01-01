import trimesh,numpy as np
from scipy import ndimage
P=[trimesh.load(f'n7/{n}.stl') for n in('dash_body','passenger_cover','airbag_lid','airbag_lid_frame','driver_cover','window_outlet_right','window_outlet_left','cover_flange','side_vent_left','side_vent_right','switch_panel_left','instrument_tunnel','instrument_cluster','defrost_strip_left','defrost_strip_center','defrost_strip_right','dash_screw_cap')]
X,Y=np.meshgrid(np.arange(-640,640,2.),np.arange(790,1100,2.)); o=np.c_[X.ravel(),Y.ravel(),np.full(X.size,1000.)]; z=np.full(len(o),-1.)
for m in P: l,r,_=m.ray.intersects_location(o,np.tile([0,0,-1.],(len(o),1))); len(r) and np.maximum.at(z,r,l[:,2])
b=(z<650).reshape(X.shape); L,k=ndimage.label(b,np.ones((3,3))); d=ndimage.distance_transform_edt(b)*2
for i in range(1,k+1):
    w=L==i
    if w.sum()>4 and Y[w].min()>830: j=np.argmax(np.where(w,d,0)); print('hole',w.sum()*4,'mm2 half width',round(d.flat[j],1),'at',X.flat[j],Y.flat[j])
