import numpy as np
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as Ro
W,H=2048,1152
K1=(2397-2380.5)/166.;fy=lambda z:2380.5+(788-z)*K1
P=[('sub L',(393,fy(712.8)+2,712.8),(706,429)),('sub R',(138,fy(712.8)+2,712.8),(907,441)),('sub T',(265.5,fy(773.8)+2,773.8),(800,387)),('sub B',(265.5,fy(651.8)+2,651.8),(808,483)),
('seam',(80,fy(622),622),(953,505)),
('amp L',(-157.3,fy(692),692),(1139,462)),('amp R',(-360.7,fy(692),692),(1296,470)),('amp T',(-259,fy(728.7),728.7),(1220,440)),('amp B',(-259,fy(655.3),655.3),(1216,493)),
('sh L',(540.5,fy(756),756),(608,378)),('sh R',(-540.5,fy(756),756),(1418,409)),
('kn L',(65,1137,633.5),(993,257)),('kn M',(0,1137,633.5),(1017,259)),('kn R',(-65,1137,633.5),(1042,260)),
('loop L',(438,2626,513),(635,671)),('loop R',(-438,2626,513),(1380,693)),
]
def pr(v,X):
    Y=Ro.from_rotvec(v[:3]).apply(np.asarray(X,float))+v[3:6];x=Y[:,:2]/Y[:,2:3];r=(x**2).sum(1,keepdims=True)
    return x*(1+v[9]*r)*v[6]*1000+v[7:9]
def fit(P,free_c=False,free_k=False,f0=1.0):
    X=np.array([p[1] for p in P],float);uv=np.array([p[2] for p in P],float);best=None
    for pitch in (-15,-30,-45):
        R=Ro.from_euler('X',0).as_matrix()
        # cam x=-X, y=-Z, z=-Y
        R=np.array([[-1,0,0],[0,0,-1],[0,-1,0]],float);R=Ro.from_euler('x',-pitch,degrees=True).as_matrix().T@R if False else Ro.from_euler('x',-pitch,degrees=True).as_matrix()@R
        for sg in (1,):
            C=np.array([0,3700,1250.]);v0=np.r_[Ro.from_matrix(R).as_rotvec(),-R@C,f0,W/2,H/2,0]
            def res(v):
                r=(pr(v,X)-uv).ravel();e=[(v[7]-W/2)/(15 if free_c else .01),(v[8]-H/2)/(15 if free_c else .01),v[9]/(.03 if free_k else 1e-6)]
                return np.r_[r,e]
            o=least_squares(res,v0,loss='soft_l1',f_scale=4,x_scale=np.r_[[.05]*3,[50]*3,.05,20,20,.02],max_nfev=400)
            if best is None or o.cost<best.cost: best=o
    return best.x,best.cost
if __name__=='__main__':
    for c,k in ((0,0),(0,1),(1,1)):
        v,cost=fit(P,c,k);R=Ro.from_rotvec(v[:3]).as_matrix();C=-R.T@v[3:6]
        print(c,k,'cost',round(cost,1),'f',round(v[6]*1000),v[7:].round(3),'C',C.round(0),'fwd',R[2].round(2))
        e=pr(v,[p[1] for p in P])-np.array([p[2] for p in P]);print([(p[0],*x.round(0)) for p,x in zip(P,e)])
