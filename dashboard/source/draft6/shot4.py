from t3 import *
man=json.load(open('fin/parts.json')); A=[]
for n,m in list(man.items()):
    for i in range(m['n']): s=trimesh.load(f'fin/{n}.{i}.stl'); A.append(actor(s.vertices,s.faces,{'232528':'54585e','1b1c1f':'3a3d42','26282b':'5a5e64'}.get(m['col'],m['col']),op=.12 if n=='cluster_lens' else 1))
S=(1100,620); v=[shot(A,((330,1700,960),(330,1040,835)),(1100,620),fov=36),shot(A,((-520,1620,930),(-480,1000,800)),S,fov=34)]
cv2.imwrite('dashboard/preview-gauges.png',np.vstack(v)[...,::-1])
