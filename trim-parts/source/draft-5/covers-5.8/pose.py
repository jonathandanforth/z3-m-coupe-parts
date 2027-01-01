from lin import *; from picks import PK
def cur(s):
    C=dict(s.curves()); n=len(C['urim'])//2
    C['urimL'],C['urimR']=C['urim'][:n+1],C['urim'][n:]; C['creaseL'],C['creaseR']=C['crease'][:n+1],C['crease'][n:]; return C
def dr(k,C,P,T,F=None,w=1.,only=None):
    R=[]
    for n,z in PK[k]['C'].items(): d=dline(prj(k,T(C[n])),z); R.append(d.ravel()*w); 
    for n,z in PK[k]['C'].items():
        if F is not None: d=dline(prj(k,T(C[n])),z); F[k,n]=d
    o=outl(prj(k,T(P)),PK[k]['S']); R.append(o*w)
    if F is not None: F[k,'outline']=o
    return np.concatenate(R)
PIV=toc(np.array([[0,60,0.]]))[0]
def TT_(y): 
    R=rot(y[:3]); return lambda X:(toc(X)-PIV)@R.T+PIV+y[3:6]
def rep(F):
    for k,d in F.items(): print(*k, (np.round(d.mean(0),1).tolist(),round(float(np.linalg.norm(d,axis=1).max()),1)) if d.ndim==2 else np.round(d,1).tolist())
if __name__=='__main__':
    s=split(np.load('project/w/n9/p6.npy'))[0]; C=cur(s); P=np.vstack([s.surf('up'),s.surf('low')]); 
    f=lambda y,F=None:np.concatenate([dr(k,C,P,TT_(y),F) for k in PK]+[np.r_[y[:3]/.05,y[3:6]/10]])
    F={}; f(np.zeros(6),F); print('now rms',np.sqrt((f(np.zeros(6))**2).mean())); rep(F)
    o=least_squares(f,np.zeros(6),x_scale=[.02]*3+[3]*3,loss='soft_l1',f_scale=3); y=o.x; print('turn deg (car axes)',np.degrees(y[:3]).round(2),'move',y[3:6].round(1),'rms',np.sqrt((f(y)**2).mean())); F={}; f(y,F); rep(F); np.save('y0.npy',y)
