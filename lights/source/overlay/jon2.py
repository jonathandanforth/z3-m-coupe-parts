import sys; sys.path[:0]=['work/ov','work/w']
from crops import *; from surf import TL
XZ=dict(W1=(517,747),W2=(512.2,696),S1=(502.6,682.5),S6=(502.6,647.6),S6i=(405.5,649.8),LT=(508.9,755.6),LB=(387.8,574.8),X2=(600.8,688))
OL=dict(W1=(301,790),W2=(324,845),S1=(339,863),S6=(354,906),S6i=(475,918),LT=(311,782),LB=(519,985),X2=(231,848)); OR=dict(W1=(1765,821),W2=(1738,872),S1=(1723,889),S6=(1703,934),S6i=(1581,940),LT=(1756,811),LB=(1532.5,1004),X2=(1842,858))
N=list(XZ); xz=np.array([XZ[n] for n in N],float); y0=TL.y(xz[:,0],xz[:,1]); dist=lambda k,u,pp:u
def res(t,full=0,sy=8.):
    p=t[:9]; Y=t[9:9+len(N)]; k1=t[-1]; r=[]
    for s,O in ((1,OL),(-1,OR)):
        P=np.c_[s*xz[:,0],Y,xz[:,1]]; q=proj(p,P); c=(q-p[7:9])/1600.; q=p[7:9]+(q-p[7:9])*(1+k1*(c**2).sum(1))[:,None]; r.append(q-np.array([O[n] for n in N]))
    r=np.concatenate(r); 
    if full: return r
    return np.r_[r.ravel()/1.5,(Y-y0)/sy,(p[6]-1520)/150,(p[7:9]-[1008,756])/25,k1/.05]
for sy in (8.,25.):
    t0=np.r_[np.load('cJ.npy'),y0,0.]; s=least_squares(res,t0,kwargs=dict(sy=sy),x_scale=np.r_[[.02]*3,[50]*3,100,10,10,[5]*len(N),.02],loss='soft_l1',max_nfev=3000); r=res(s.x,1); cv=np.linalg.pinv(s.jac.T@s.jac); print('cam',s.x[:9].round(2),'k1',s.x[-1].round(3),'rms',np.sqrt((r**2).sum(1).mean()).round(2))
    for i,n in enumerate(N): print(n,'Y',s.x[9+i].round(1),'TL',y0[i].round(1),'d',(s.x[9+i]-y0[i]).round(1),'+-',np.sqrt(cv[9+i,9+i]).round(1),'res',r[i].round(1),r[i+len(N)].round(1))
np.save('cJ2.npy',np.r_[s.x[:9],s.x[-1]])
