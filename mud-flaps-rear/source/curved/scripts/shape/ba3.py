import numpy as np
exec(open('ba.py').read().split("if __name__")[0])
del O[6]; O[0]['R2h4']=(1391,625); O[11]['R2h4']=(1344,294); O[10].pop('cBR')
O[14]=dict(R4h1=(1409,1137),R4h2=(1125,1061),R4h3=(974,868),R4h4=(930,545),R4n=(1523,1207),R4w=(964,504),R3h1=(192,1129),R3h2=(480,1050),R3h3=(626,856),R3h4=(668,536),R3n=(87,1202),R3w=(632,490),F4h=(1298,635),F4m=(1123,293),F4a=(1186,582),F4b=(1205,633),F4c=(1136,341),F4d=(1142,385),F3h=(304,657),F3m=(460,307))
names=sorted({n for o in O.values() for n in o}); ix={n:i for i,n in enumerate(names)}
parts={'F':['a','b','c','d','h','l','m'],'R':['h1','h2','h3','h4','n','t','w']}
SH=[('F',k) for k in parts['F']]+[('R',k) for k in parts['R']]; si={k:i for i,k in enumerate(SH)}; NS=len(SH)
PO=['F1','F2','R1','R2','F3','F4','R3','R4']; M=np.array([-1,1,1.])
card=np.array([[0,0,0],[127,0,0],[127,76.2,0],[0,76.2,0]],float); cn=['cTL','cTR','cBR','cBL']
def pose(P,k,s): return Ro.from_rotvec(P[k,:3]).apply(s*(M if PO[k][1] in '24' else 1))+P[k,3:]
def world(q):
    S=q[:3*NS].reshape(NS,3); P=q[3*NS:].reshape(8,6); W=np.zeros((len(names),3))
    for n,i in ix.items(): W[i]=card[cn.index(n)] if n[0]=='c' else pose(P,PO.index(n[:2]),S[si[(n[0],n[2:])]])
    return W
def solve(q,C,use,nfev=200,rob=3.):
    obs=[(a,ix[n],*uv) for a,i in enumerate(use) for n,uv in O[i].items()]; oa=np.array([o[0] for o in obs]); on=np.array([o[1] for o in obs]); ou=np.array([o[2:] for o in obs],float); nc=len(use)
    isc=np.array([n[0]=='c' for n in names]); lay=np.array([n[1] in '12' for n in names])
    def res(p):
        C=p[:7*nc].reshape(nc,7); W=world(p[7*nc:]); r=np.empty((len(obs),2))
        for a in range(nc): k=oa==a; r[k]=proj(C[a],W[on[k]])[0]-ou[k]
        P=p[7*nc+3*NS:].reshape(8,6); h=-W[lay,2]; h2=-W[~lay&~isc,2]
        return np.r_[r.ravel()/rob,(C[:,6]-np.log(2400))/.3,np.minimum(h,0)/1.5,np.minimum(h2,0)/1.5,np.maximum(np.r_[h,h2]-90,0)/5,P[:4,:2].ravel()/.1,P[:4,2]/.5,(P[1,:2]-P[0,:2]*[1,-1])/.05,(P[3,:2]-P[2,:2]*[1,-1])/.05]
    o=least_squares(res,np.r_[C.ravel(),q],loss='soft_l1',x_scale='jac',max_nfev=nfev); C=o.x[:7*nc].reshape(nc,7); q=o.x[7*nc:]; r=res(o.x)[:2*len(obs)].reshape(-1,2)*rob
    return q,C,o.cost,obs,r
if __name__=='__main__':
    d=np.load('ba2.npz'); q0=d['q']; S0=q0[:39].reshape(13,3); P0=q0[39:].reshape(4,6); C0={int(u):c for u,c in zip(d['use'],d['C'])}
    S=np.zeros((NS,3)); old=[('F',k) for k in ['a','b','c','d','h','l','m']]+[('R',k) for k in ['h1','h2','h3','n','t','w']]
    for i,k in enumerate(old): S[si[k]]=S0[i]
    S[si[('R','h4')]]=S[si[('R','w')]]+[-20,50,0]
    use=[0,3,4,1,2,11,10,12]; best=None
    P=np.zeros((8,6)); P[:4]=P0; q,C,cost,obs,r=solve(np.r_[S.ravel(),P.ravel()],np.array([C0[i] for i in use]),use,200); print('8 imgs',cost)
    S=q[:3*NS].reshape(NS,3); P=q[3*NS:].reshape(8,6)
    # picture 14: same camera style, flaps turned over
    for f in(1700,2300,3000):
      for tilt in(30,45):
        c14,_=init(f,tilt); c14=c14.copy(); c14[3:6]=[0,0,900*f/2300]; P1=P.copy(); Rc=Ro.from_rotvec(c14[:3]).as_matrix()
        def back(uv):
            dr=Rc.T@np.array([(uv[0]-800)/f,(uv[1]-800)/f,1]); o=-Rc.T@c14[3:6]; return o-dr*o[2]/dr[2]
        for k,g in((4,'F'),(5,'F'),(6,'R'),(7,'R')):
            nm=[n for n in O[14] if n[:2]==PO[k]]; s=np.array([S[si[(g,n[2:])]] for n in nm]); t=np.array([back(O[14][n]) for n in nm]); s=s*(M if PO[k][1] in '24' else 1)
            flip=s*[-1,1,-1]; A=flip-flip.mean(0); B=t-t.mean(0); U=A[:,:2].T@B[:,:2]; an=np.arctan2(U[0,1]-U[1,0],U[0,0]+U[1,1]); R=Ro.from_euler('z',an)*Ro.from_euler('y',180,degrees=True); P1[k,:3]=R.as_rotvec(); P1[k,3:]=t.mean(0)-R.apply(s).mean(0)+[0,0,-20]
        q1,C1,cost,obs,r=solve(np.r_[S.ravel(),P1.ravel()],np.vstack([C,c14]),use+[14],150); print(f,tilt,round(cost,1),flush=True)
        if best is None or cost<best[0]: best=(cost,q1,C1,obs,r)
    cost,q,C,obs,r=best; use=use+[14]
    print({i:round(float(np.sqrt((r[[ob[0]==a for ob in obs]]**2).sum(1).mean())),1) for a,i in enumerate(use)},'f',np.exp(C[:,6]).round())
    for ob,e in zip(obs,r):
        if np.hypot(*e)>9: print('big',use[ob[0]],names[ob[1]],e.round())
    S=q[:3*NS].reshape(NS,3)
    for g in 'FR':
        A=np.array([S[si[(g,k)]] for k in parts[g]]); print(g,parts[g]); print(np.linalg.norm(A[:,None]-A[None],axis=2).round(0).astype(int))
    np.savez('ba3.npz',C=C,q=q,use=use)
