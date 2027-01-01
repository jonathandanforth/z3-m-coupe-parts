from t3 import *
C=['ff3333','33ff33','3355ff','ffff33','ff33ff','33ffff']; A=[]
for k,n in enumerate(['driver_cover','window_outlet_left','side_vent_left','dash_body','window_duct_left','cover_flange']):
    for i in range(man[n]['n']): s=trimesh.load(f'out/{n}.{i}.stl'); A.append(actor(s.vertices,s.faces,C[k]))
cv2.imwrite('work/ph/tab.png',shot(A,((610,1350,1000),(605,930,800)),(900,640),fov=18)[...,::-1])
