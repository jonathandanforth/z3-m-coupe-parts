from t3 import *; import cv2,glob,json
O,x,y,n=np.load('cb/frame.npy'); M=np.array([x,-n,y]); T=lambda v:(v-O)@M.T
P=json.load(open('cb/parts.json'))
c={'instrument_cluster':'3a3b40','cluster_face':'6b6c70','cluster_rings':'d4d6d8','cluster_markings':'f0efe9','cluster_needles':'e0412c','cluster_blue_marks':'2f7fc4','instrument_tunnel':'8a8c92'}
def A(t):
    r=[]
    for f in [f'cb/{k}.{i}.stl' for k,p in P.items() for i in range(p['n'])]+[f for k in('cluster_face','cluster_rings','cluster_markings','cluster_needles','cluster_blue_marks') for f in glob.glob(f'fin/{k}.*.stl')]:
        k=f.split('/')[-1].split('.')[0]
        if k=='cluster_lens' or (k=='instrument_tunnel' and not t): continue
        s=trimesh.load(f); r.append(actor(T(s.vertices),s.faces,c.get(k) or P[k]['col']))
    return r
I=[shot(A(0),((0,900,150),(0,0,58),(0,0,1)),(1640,800),fov=10.4),shot(A(1),((150,520,-60),(70,0,75),(0,0,1)),(1640,800),fov=15)]
cv2.imwrite('work/gb/v3.png',np.vstack(I)[...,::-1])
