import sys;sys.path.insert(0,'work')
from p6case import *
P_=62.;FQ_=np.array([1.832-.15,1.832-1.17,1.832-2.19,1.832-3.2])*P_
FX=np.array([cp(*a) for a in((1005,515),(1105,428),(1198,350),(1282,268))])
def solve2():
    best=None;p0=np.load('work/p6case.npy')
    def f(p):
        return np.r_[(pj(p,X)-x).ravel(),((pj(p,np.c_[np.full(4,p[6]),FQ_,np.full(4,-60.3)])-FX)).ravel()]
    s=least_squares(f,np.r_[p0,238.],x_scale=(1,1,1,100,100,100,20),loss='soft_l1',f_scale=4);return s,f(s.x)
if __name__=='__main__':
    s,r=solve2();print(np.hypot(*r.reshape(-1,2).T).round(1),'front hole row u',s.x[6].round(1));p=s.x[:6];np.save('work/p6case.npy',p);R=Ro.from_rotvec(p[:3]).as_matrix();print('eye',(-R.T@p[3:6]).round(0))
    print('corners of the flange',[(n,on(a,'h',-60.3).round(1).tolist()) for n,a in dict(nt=(975,520),nb=(990,550),ft=(1335,115),fb=(1300,235)).items()])
    print('seal edges',[(u,[on(a,'u',u).round(1).tolist()[1:] for a in((870,350),(1088,350),(980,310),(985,390))]) for u in(236,240,245,250)])
