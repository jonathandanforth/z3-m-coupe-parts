import space,json,trimesh,numpy as np,manifold3d as M
from space import mf
D=space.load(); J=json.load(open('gbo/parts.json')); D={k:v for k,v in D.items() if k.split('/')[1].split('.')[0] not in J}
N={}
for n,m in J.items():
    for i in range(m['n']):
        t=trimesh.load(f'gbo/{n}.{i}.stl'); t.merge_vertices(digits_vertex=4); x=mf(t); N[f'{n}.{i}']=x
        
        if not(x.volume()>0 and t.is_watertight): print('BAD',n,i,x.volume())
K=list(N)
for a in K:
    for r in space.clash(N[a],D,lim=3): print(a,'x',r)
for i,a in enumerate(K):
    for b in K[i+1:]:
        v=(N[a]^N[b]).volume()
        if v>1: print(a,'x',b,round(v,1),[round(q) for q in (N[a]^N[b]).bounding_box()])
# swing the lid open
HA=np.array([-571,869.2,0]); 
import re
# swing open about the hinge
from scipy.spatial.transform import Rotation as Ro
s=np.array([869.2,571.8]); HA=np.array([-571,869.2,571.8]); HB=np.array([-243,985.7,629.8]); U=(HB-HA)/np.linalg.norm(HB-HA)
L=[N[k] for k in N if k.startswith(('glove_box.','glove_box_handle','glove_box_lock','glove_box_cover'))]
lid=M.Manifold.batch_boolean(L,M.OpType.Add); fix={**{'new/'+k:(v,None) for k,v in N.items() if not k.startswith(('glove_box.','glove_box_handle','glove_box_lock','glove_box_cover','glove_box_pins'))},**D}
for a in(3,8,15,30,45,60,70):
  for sg in(-1,):
    R=Ro.from_rotvec(U*np.radians(a*sg)).as_matrix(); T=np.c_[R,HA-R@HA]; x=lid.transform(T); o=[]
    b=x.bounding_box()
    for k,(y,c) in fix.items():
        v=(x^y).volume()
        if v>5: o.append((k,round(v)))
    print('open',a*sg,[round(q) for q in b],o)
