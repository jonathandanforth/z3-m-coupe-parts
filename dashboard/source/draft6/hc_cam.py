import numpy as np,cv2,pickle,sys
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as R
K=1.024
A=np.array([(860,1450),(1000,1335),(1120,1312),(1262,1352),(1335,1530),(1300,1690),(905,1990),(790,1920),(720,1780),(712,1695)],float)*K
B=np.array([(1500,392),(1330,510),(1245,700),(1228,860),(1270,1000),(1380,1100),(1500,1140)],float)*K
E1=np.array([(1480,60),(1205,535),(985,935),(820,1235),(620,1600),(430,1950)],float)*K  # sharp corner between face and upper edge
def back(q,uv,z=0): M=R.from_rotvec(q[:3]).as_matrix(); d=np.c_[(uv-[768,1024])/q[6],np.ones(len(uv))]@M; return q[3:6]+d*((z-q[5])/d[:,2])[:,None]
def res(q):
    a=back(q,A); b=back(q,B); e=back(q,E1); return np.r_[np.hypot(a[:,0]+65.2,a[:,1])-q[7],np.hypot(b[:,0],b[:,1])-q[7],(e[:,1]-e[:,1].mean())*.5,(q[7]-25.8)*2,(q[6]-1600)/400]
if __name__=='__main__':
    best=None
    for th in np.radians([50,60,70,-60,-120,120]):
      for tl in(-.6,-.3,0,.3,.6):
       for ax in(0,1):
        # look along -z, image x axis turned by th
        M=np.array([[np.cos(th),np.sin(th),0],[np.sin(th),-np.cos(th),0],[0,0,-1.]]); M=(R.from_rotvec([tl,0,0] if ax else [0,tl,0]).as_matrix()@M)
        pos=np.array([-30,10,0])-M[2]*170
        try: s=least_squares(res,np.r_[R.from_matrix(M).as_rotvec(),pos,1600,25.8],x_scale=[.1]*3+[30]*3+[300,2],loss='soft_l1',max_nfev=300)
        except Exception: continue
        if s.x[5]>0 and (best is None or s.cost<best.cost): best=s
    q=best.x; print('cost',best.cost,'f',q[6].round(),'pos',q[3:6].round(),'r',q[7].round(2)); print(res(q).round(2)); pickle.dump(q,open('work/ov/hc_cam.pkl','wb'))
    print('edge y',back(q,E1).round(1).tolist())
    M=R.from_rotvec(q[:3]).as_matrix(); S=10; W,H=170,90; x,y=np.meshgrid((np.arange(W*S)+.5)/S-120,55-(np.arange(H*S)+.5)/S)
    for z,nm in((0,'f'),):
        X=np.stack([x,y,x*0+z],-1)-q[3:6]; Y=X@M.T; u=768+q[6]*Y[...,0]/Y[...,2]; v=1024+q[6]*Y[...,1]/Y[...,2]; r=cv2.remap(cv2.imread('work/ov/hc.png'),u.astype('f4'),v.astype('f4'),cv2.INTER_CUBIC)
        for g in range(-120,50,10): cv2.line(r,((g+120)*S,0),((g+120)*S,9999),(0,200,0) if g else (0,0,255),1)
        for g in range(-30,55,10): cv2.line(r,(0,(55-g)*S),(9999,(55-g)*S),(0,200,0) if g else (0,0,255),1)
        cv2.imwrite(f'work/ov/hc_{nm}.png',r)
