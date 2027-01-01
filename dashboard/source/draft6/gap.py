import trimesh,numpy as np
m=trimesh.util.concatenate([trimesh.load(f'n6/{n}.stl') for n in('dash_body','passenger_cover','airbag_lid','airbag_lid_frame')])
X,Y=np.meshgrid(np.arange(-330,-90,2.),np.arange(795,1075,2.)); o=np.c_[X.ravel(),Y.ravel(),np.full(X.size,1000.)]
h=np.zeros(len(o),bool); z=np.full(len(o),-1.)
l,r,_=m.ray.intersects_location(o,np.tile([0,0,-1.],(len(o),1)))
np.maximum.at(z,r,l[:,2]); b=z<800; print('see-through or deep cells',b.sum()); q=o[b]; q=q[q[:,1]>800]; print(len(q)); print(q[:10,:2].tolist())
exec(open('pad61.py').read().split("if __name__=='__main__'")[0]) if 0 else None
import re
cr=q
u={}
for x,y in q[:,:2]: u.setdefault(y,[]).append(x)
print([(float(y),[float(a) for a in v]) for y,v in list(u.items())[:60:3]])
