import trimesh,numpy as np,json
from scipy.spatial import cKDTree
T=cKDTree(trimesh.sample.sample_surface(trimesh.load('/tmp/w/ctx/car_tires.stl'),400000,seed=0)[0]); I=json.load(open('info.json')); th={'in':5.4,'mid':5.4,'out':5.4,'arm':5.4-2.2*.32,'top':3.2}
for k,o,v in I['screws']:
    v=np.array(v); u=np.cross(v,[0,0,1.]); u/=np.linalg.norm(u); w=np.cross(v,u); a=np.linspace(0,6.28,40)[:,None]
    P=np.r_[np.array(o)-v*(th[k]/2+1.2)+9.5*(np.cos(a)*u+np.sin(a)*w),np.array(o)-v*(th[k]/2+4.2)+3.6*(np.cos(a)*u+np.sin(a)*w)]; print(k,round(T.query(P)[0].min(),1),end='  ')
print()
