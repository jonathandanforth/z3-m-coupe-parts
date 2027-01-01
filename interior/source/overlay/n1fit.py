from n1cam import *
CIR,SL=pickle.load(open('o/n1geo.pkl','rb'))
from scipy.spatial import cKDTree
def ring(k,r,h=0,n=240): o,x,y,z=CIR[k]; t=np.linspace(0,2*np.pi,n); return o+h*z+r*(np.cos(t)[:,None]*x+np.sin(t)[:,None]*y)
def seg(p,q):  # distance of points to closed polyline
    a=q[:-1]; b=q[1:]; d=b-a; o=[]
    for u in p: t=np.clip(((u-a)*d).sum(1)/(d*d).sum(1),0,1); o.append(np.linalg.norm(u-(a+t[:,None]*d),axis=1).min())
    return np.array(o)
W,H=1536,2048; S0=1.035
def mk(x): return Cam(x[:3],x[3:6]*100,1500*np.exp(x[6]),W,H,None,None,x[9]/10 if len(x)>9 else 0)
def res(x,det=False):
    c=mk(x); rh,ro=x[7]*10,x[8]*10; e=[]; D={}; DD={}
    for k in('BL','BM','BR'): d=seg(P[k],c.pj(ring(k,rh))); D[k]=d; e+=list(d/3)
    for k in('TM','TR'):
        A=[c.pj(ring(k,ro,h)) for h in(0,2.)]; d=np.min([seg(P[k],a) for a in A],0); D[k]=d; DD[k]=d; e+=list(d/4)
    q=c.pj(SL); a,b=q[0],q[-1]; n=(b-a)/np.linalg.norm(b-a); d=np.array([n[0]*(u-a)[1]-n[1]*(u-a)[0] for u in SEAM]); D['seam']=d; e+=list(d/5)
    e+=[x[6]/.15,(rh-24.5*S0)/2,(ro-30*S0)/2]+([x[9]/.5] if len(x)>9 else [])
    return D if det else np.array(e)
if __name__=='__main__':
    # start: view from above the shifter toward the panel, rolled
    c3=np.array([CIR['BM'][0],CIR['BR'][0],CIR['BL'][0],CIR['TR'][0],CIR['TM'][0]]); c2=np.array([(643,1026),(1044,690),(200,1495),(785,130),(200,330)])/1.4
    K=np.array([[1500,0,W/2],[0,1500,H/2],[0,0,1.]]); ok,rv,tv=cv2.solvePnP(c3,c2,K,None,flags=cv2.SOLVEPNP_EPNP); ok,rv,tv=cv2.solvePnP(c3,c2,K,None,rv,tv,True); R=cv2.Rodrigues(rv)[0]; C=(-R.T@tv).ravel(); print('start eye',C.round())
    x=np.r_[rv.ravel(),C/100,0,2.54,3.1,0]
    S=least_squares(res,x,loss='soft_l1',x_scale='jac',max_nfev=400); x=S.x; c=mk(x); D=res(x,True); print('cost',round(S.cost,1),'eye',c.C.round(),'f',round(c.f),'hole r',round(x[7]*10,2),'ring r',round(x[8]*10,2),'k1',round(x[9]/10,3)); print({k:(round(float(np.abs(d).mean()),1),round(float(np.abs(d).max()),1)) for k,d in D.items()})
    J=S.jac; print('sd',(np.sqrt(np.diag(np.linalg.pinv(J.T@J)))*[57,57,57,100,100,100,1,10,10,.1]).round(2)); print('seam',D['seam'].round(1))
    print({k:D[k].round(0) for k in('TM','TR','BM')}); c.save('o/n1_fit.npz')
