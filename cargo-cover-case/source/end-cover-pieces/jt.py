import numpy as np
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as Ro
from scipy.spatial import cKDTree
import asm;from asm import *
rc=slide(e['E_low'],e['C_e'],lo=-2,hi=2,show=0)
def R0(r): return np.r_[Ro.from_matrix(r[5]).as_rotvec(),r[6]]
def dn(X,st=.5): return rsm(*X,st=st)
S={k:dn(v) for k,v in e.items()}
def mv(p,X): R=Ro.from_rotvec(p[:3]).as_matrix();return (R@X[0].T).T+p[3:],(R@X[1].T).T
def pair(X,Y,wi=4.,trim=0):
    """both ways nearest distance vectors + normals facing"""
    t=cKDTree(Y[0]);d,i=t.query(X[0]);r=(X[0]-Y[0][i]);
    n=(X[1]+Y[1][i])*wi
    k=slice(None,None,4);return r[k].ravel(),n[k].ravel(),d
def run(pairs,free,P0,wi=4.,lips=[]):
    P=dict(P0);n=[f for f in free]
    def un(v): Q=dict(P);[Q.__setitem__(k,v[6*i:6*i+6]) for i,k in enumerate(n)];return Q
    def res(v):
        Q=un(v);o=[]
        for a,b in pairs:
            X,Y=mv(Q[a[0]],S[a]),mv(Q[b[0]],S[b]);
            r,m,_=pair(X,Y,wi);o+=[r,m*.5];r,m,_=pair(Y,X,wi);o+=[r]
        for a,i,b,j,w in lips: o.append(w*(mv(Q[a[0]],S[a])[0][i]-mv(Q[b[0]],S[b])[0][j]))
        return np.concatenate(o)
    s=least_squares(res,np.concatenate([P[k] for k in n]),loss='soft_l1',f_scale=1.);Q=un(s.x)
    for a,b in pairs:
        X,Y=mv(Q[a[0]],S[a]),mv(Q[b[0]],S[b]);_,m,d=pair(X,Y,1);_,_,d2=pair(Y,X,1);print('  %s-%s mean %.2f p90 %.2f / %.2f %.2f'%(a,b,d.mean(),np.percentile(d,90),d2.mean(),np.percentile(d2,90)))
    print('  cost %.1f'%s.cost);return Q
if __name__=='__main__':
    P={'E':np.zeros(6),'C':R0(rc)}
    rb=slide(e['E_up'],e['B_t'],lo=5,hi=11,show=0);P['B']=R0(rb)
    co=ap(rc,e['C_o']);rd=slide(co,e['D_l'],lo=-12,hi=4,show=1,minlen=.7);P['D']=R0(rd)
    print('J: C,D,B round the clip piece')
    Q=run([('E_low','C_e'),('B_t','E_up'),('D_l','C_o'),('D_b','B_s')],['C','B','D'],P)
    np.save('Q.npy',Q,allow_pickle=True)
    from vis import M,show
    T=lambda n:((Ro.from_rotvec(Q[n][:3]).as_matrix()@M[n][0].T).T+Q[n][3:],M[n][1])
    show({n:T(n) for n in 'ECBD'},'jt.png',[((0,0,1),(0,1,0)),((1,-.3,.4),(0,0,1)),((.2,-1,.3),(0,0,1))])
