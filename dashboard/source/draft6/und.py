from t3 import *; import numpy as np,trimesh,sys
C={'side_duct_left':'c06040','side_duct_right':'c06040','center_duct':'4080c0','side_vent_left':'60a060','side_vent_right':'60a060','window_outlet_left':'c0a040','window_outlet_right':'c0a040','instrument_cluster':'8060a0','gauge_backing':'909090','vent_bracket':'b0b0b0','window_duct_left':'d0a0a0','window_duct_right':'d0a0a0','front_panel':'8a9098','side_vent_seal':'e0e0d0','center_vent_seal':'e0e0d0','cover_brackets':'e0d080','cluster_face':'a9adb0','cluster_markings':'ffffff'}
A=[]
D=sys.argv[1] if len(sys.argv)>1 else 'out'; mn=json.load(open('out/parts.json'))
for n,m in mn.items():
    for i in range(m['n']):
        try: s=trimesh.load(f'{D}/{n}.{i}.stl')
        except Exception: continue
        A.append(actor(s.vertices,s.faces,C.get(n,'7c8288'),op=.12 if n=='cluster_lens' else 1))
S=(1100,800)
v=[shot(A,((0,250,-900),(0,860,800),(0,1,0)),S,fov=38),shot(A,((420,350,-300),(400,880,800),(0,1,0)),S,fov=38),shot(A,((-420,350,-300),(-400,880,800),(0,1,0)),S,fov=38),shot(A,((500,-300,500),(430,950,800),(0,0,1)),S,fov=34)]
cv2.imwrite('work/ph/und.png',np.vstack([np.hstack(v[:2]),np.hstack(v[2:])])[...,::-1])
