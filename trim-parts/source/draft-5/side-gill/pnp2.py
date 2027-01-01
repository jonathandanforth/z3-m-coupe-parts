import sys; sys.argv=['x']
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): from trin import *
X3={n:None for n in('bf','br','D','C','B','u1o','u1i','u2o','u2i','u3o','u3i','l1o','l2o','l3o','TL','BL','BR')}
with contextlib.redirect_stdout(io.StringIO()):
    for n in X3: X3[n]=tri(n,{k:v[n] for k,v in CAR.items() if n in v})
    X3['nose']=tri('nose',ny)
G1=dict(g1,D=(2525,358),nose=(37,410)); G2=dict(g2,D=(1803,785),nose=(313,1077)); G2.pop('TR',None)
def pnp(G,f0,wh,k0,free,skip=()):
    ks=[k for k in G if k in X3 and k not in skip]; A=np.array([X3[k] for k in ks]); U=np.array([G[k] for k in ks],float); c=np.array(wh)/2
    best=None
    R0=np.array([[0,1.,0],[0,0,-1],[-1,0,0]])
    for dr in(0,.3,-.3):
        r0=cv2.Rodrigues(cv2.Rodrigues(np.array([dr,0.,0.]))[0]@R0)[0].ravel(); t0=-cv2.Rodrigues(r0)[0]@np.array([1200.,560,660])
        g=lambda q:((cam((q[6] if free else 1)*f0,q[:3],q[3:6]*100,A,c,k0)-U)).ravel()
        s=LS(lambda q:np.r_[g(q),(q[6]-1)*3],np.r_[r0,t0/100,1.],loss='soft_l1',f_scale=3.); best=s if best is None or s.cost<best.cost else best
    q=best.x; e=g(q).reshape(-1,2); Rr_=cv2.Rodrigues(q[:3])[0]; C=-Rr_.T@(q[3:6]*100); print('f',round(f0*(q[6] if free else 1)),'cam',C.round(0),'rms',np.sqrt((e**2).sum(1).mean()).round(2)); return q,f0*(q[6] if free else 1)
    print('  ',{k:tuple(v) for k,v in zip(ks,e.round(1).tolist())})

if __name__=='__main__':
    q1,_=pnp(G1,F1,(W,H),K1,0); q2,f2n=pnp(G2,1500,(W2,H2),0,1)
    # right gill in the second photo, seen as a mirrored left one: points X*MX
    Xs=X3; X3={k:v*np.array([-1.,1,1]) for k,v in X3.items()}
    G3=dict(g2r,D=(446,694),nose=(1728,600)); R0b=np.array([[0,-1.,0],[0,0,-1],[1,0,0]])
    ks=[k for k in G3 if k in X3]; A=np.array([X3[k] for k in ks]); U=np.array([G3[k] for k in ks],float); c=np.array([W2/2,H2/2]); best=None
    for dr in(0,.4,-.4,.8,-.8):
        r0=cv2.Rodrigues(cv2.Rodrigues(np.array([dr,0.,0.]))[0]@R0b)[0].ravel(); t0=-cv2.Rodrigues(r0)[0]@np.array([-1400.,560,660])
        s=LS(lambda q:(cam(f2n,q[:3],q[3:6]*100,A,c,0)-U).ravel(),np.r_[r0,t0/100],loss='soft_l1',f_scale=3.); best=s if best is None or s.cost<best.cost else best
    e=(cam(f2n,best.x[:3],best.x[3:]*100,A,c,0)-U); print('right gill rms',np.sqrt((e**2).sum(1).mean()).round(2),{k:tuple(v) for k,v in zip(ks,e.round(1).tolist())})
    np.savez('init.npz',c1=q1[:6],c2=q2[:6],c3=best.x,f2=f2n/1000,pt=np.array([Xs.get(k,np.zeros(3)*np.nan) for k in PTS]))
