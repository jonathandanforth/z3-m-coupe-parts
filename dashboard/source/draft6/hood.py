from t3 import *; import numpy as np,trimesh
m=trimesh.load('stl3d/driver_cover.stl'); A=[actor(m.vertices,m.faces,'7a8088')]
cv2.imwrite('work/ph/hood.png',shot(A,((700,300,1500),(400,930,870)),(1300,900),fov=28)[...,::-1])
