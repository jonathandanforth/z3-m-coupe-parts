from rect import *
LV=np.array([(550,1066,800),(636,1030,788),(632,1040,706),(503,1080,800),(505,1088,716)],float)+OFF; n=np.array([.36,.929,.081]); u=np.cross([0,0,1],n); u/=np.linalg.norm(u); v=np.cross(n,u); o=LV.mean(0); print('left frame',o,u,v)
a=rect('ta',o,u,v,200,130,9); cv2.imwrite('work/ov/lv.png',a)
