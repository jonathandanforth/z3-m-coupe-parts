from abx import *
from scipy.optimize import least_squares
from scipy.interpolate import PchipInterpolator as PC
Y=np.array([-79,-100,-120,-148,-172,-195,-218,-240.])
# silhouettes: R tube edges between mouth ring and body, T tube edges
SR=[(786.5,571,-1),(788.5,580,-1),(859.5,571,1),(863,585,1),(865.5,598,1)]
def i2p(L):return np.array([((x-842)/4+1600,y/4+840) for x,y in L])
def surf(p,n=72):
    X=PC(Y[::-1],p[0:8][::-1]);Z=PC(Y[::-1],p[8:16][::-1]);r=lambda y:np.full(np.shape(y),p[16]);y=np.linspace(-240,-79,60);a=np.linspace(0,2*np.pi,n,endpoint=False);return X,Z,r,y,a
def res(p,full=0):
    X,Z,r,y,a=surf(p);E=[]
    for k,U in(('R',UR[:9]),('T',UT[:10])):
        q=ontop(k,U);e=np.hypot(q[:,0]-X(q[:,1]),q[:,2]-Z(q[:,1]))-r(q[:,1]);E.append(e*.7)
    v=np.stack([X(y)[:,None]+r(y)[:,None]*np.cos(a),np.repeat(y[:,None],len(a),1),Z(y)[:,None]+r(y)[:,None]*np.sin(a)],2)
    P=pj('R',v[25:].reshape(-1,3)).reshape(-1,len(a),2);s=[]
    for x,yy,sd in SR:
        lo=P[...,0].min(1) if sd<0 else P[...,0].max(1);i=P[...,0].argmin(1) if sd<0 else P[...,0].argmax(1);yc=P[np.arange(len(P)),i,1];o=np.argsort(yc);s.append((np.interp(yy,yc[o],lo[o])-x))
    E.append(np.array(s)*1.)
    reg=[(p[0]-335)*5,(p[8]-711.5)*5,(p[1]-335)*1,(p[9]-712.5)*1,(p[16]-45)*.05];reg+=list(np.diff(p[0:8],2)*.8)+list(np.diff(p[8:16],2)*.8)
    if full:return E
    return np.r_[np.concatenate(E),reg]
p0=np.r_[[334,333,331,324,320,317,316,316],[711,705,698,694,690,686,680,674],[46]]
s=least_squares(res,p0,loss='soft_l1',f_scale=2.)
if __name__=='__main__':
    p=s.x;print(np.c_[Y,p[:8],p[8:16]].round(1),p[16]);E=res(p,1);print([np.round(e,1).tolist() for e in E])
