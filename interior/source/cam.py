import numpy as np
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as Ro
W,H=1210,908
# 3D (X,Y,Z) -> px, weight u, weight v
PT=[((777,1848,300),(190,770),1,1),((772,828,300),(1112,736),.6,1),((690,1950,801),(56,202),1,1),((754,1954,733),(67,300),1,0),((813,1942,607),(88,420),1,0),((816,1932,553),(98,470),1,0),((811,1915,490),(115,550),1,0),((803,1896,433),(136,640),.7,0),((800,818,480),(1138,480),.7,0),((775,1450,297),(478,755),0,1),((775,1070,297),(850,743),0,1)]
B=np.array([[0,-1,0],[0,0,-1],[1,0,0]],float)      # camera looking along +X: image right = -Y (front), down = -Z
def proj(p,X):
    R=Ro.from_rotvec(p[:3]).as_matrix(); q=(np.atleast_2d(X)-p[3:6])@B.T@R.T; return np.c_[W/2+p[6]*q[:,0]/q[:,2],H/2+p[6]*q[:,1]/q[:,2]]
def res(p,f=None):
    if f: p=np.r_[p,f]
    r=[]
    for X,u,a,b in PT:
        e=proj(p,X)[0]-u; r+=[a*e[0],b*e[1]]
    return np.r_[r,p[:3]*20,(p[2])*60]
def back(p,u,x=672.):
    """pixel -> (Y,Z) on the plane X=x"""
    R=Ro.from_rotvec(p[:3]).as_matrix(); u=np.atleast_2d(u).astype(float); d=np.c_[(u[:,0]-W/2)/p[6],(u[:,1]-H/2)/p[6],np.ones(len(u))]@R@B; t=(np.asarray(x)-p[3])/d[:,0]; return p[4]+t*d[:,1],p[5]+t*d[:,2]
if __name__=='__main__':
    for f in(700,900,1100,1400,1800,2400):
        o=least_squares(lambda q:res(q,f),[0,0,0,-900,1400,600],x_scale=[.1,.1,.1,100,100,100]); p=np.r_[o.x,f]
        g=[np.array(back(p,a,x)).T for a,x in(((844,292),655),((1046,248),655))]; tl,tr,bl=[np.array(back(p,a,664)).T[0] for a in((612,365),(716,365),(612,440))]
        print(f,'rms %.1f'%np.sqrt(np.mean(o.fun**2)),'cam',p[3:6].round(),'rot',np.degrees(p[:3]).round(1),'grille len',np.linalg.norm(g[0]-g[1]).round(1),'handle',np.linalg.norm(tl-tr).round(1),np.linalg.norm(tl-bl).round(1),'grille at',g[0].round(),g[1].round())
        r=o.fun[:2*len(PT)].reshape(-1,2).round(1).tolist()
    print(r)
