import sys; A=sys.argv[1:]; sys.argv=['x']
from ov6 import *
# view from above/behind onto the pad
def cam(eye,at,f,W=1300,H=900):
    eye=np.array(eye,float); z=np.array(at,float)-eye; z/=np.linalg.norm(z); x=np.cross(z,[0,0,1.]); x/=np.linalg.norm(x); y=np.cross(z,x); return np.r_[Ro.from_matrix(np.array([x,y,z])).as_rotvec(),eye,f,W/2,H/2,0]
P=[p for p in parts()]
P=[(v,f,c) for v,f,c in P if v[:,0].min()<0]
im,*_=render(P,cam((-330,1350,1250),(-350,940,840),1500),(1300,900)); im=np.clip(255*(im/255.)**.45,0,255); cv2.imwrite('work/t1.png',im)
