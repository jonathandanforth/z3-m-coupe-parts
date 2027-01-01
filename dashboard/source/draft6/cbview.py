from t3 import *; import json,sys,cv2,numpy as np
J={k:v for k,v in json.load(open('cb/parts.json')).items() if k not in('instrument_cluster','instrument_tunnel','cluster_lens')}; O,x,y,n=np.load('cb/frame.npy'); LT={'17181a':'4a4b50','1c1d1f':'2e2f33','1b1c1f':'3a3b40','232427':'26272b'}
M=np.array([-x,n,y]); T=lambda v:(v-O)@M.T
def A(ex=()):
    o=[]
    for k,m in J.items():
        for i in range(m['n']): s=trimesh.load(f'cb/{k}.{i}.stl'); o.append(actor(T(s.vertices),s.faces,LT.get(m['col'],m['col'])))
    for f,c in ex: s=trimesh.load(f); o.append(actor(T(s.vertices),s.faces,c))
    return o
E_=[('cb/instrument_cluster.0.stl','5a5b60')]
v=[shot(A(E_),((0,900,30+a),(0,0,56),(0,0,1)),(1700,720),fov=9) for a in(130,)]+[shot(A(E_),((420,520,330),(20,0,50),(0,0,1)),(1700,720),fov=11.5)]
cv2.imwrite('work/gb/cb1.png',np.vstack(v)[...,::-1])
