from rect import *
from scipy.optimize import least_squares
def pose(k,o,u,v,P,S,w,h,nm):
    """P: px in the straightened picture (w x h mm, S px/mm) of a rectangle's TL,TR,BR,BL"""
    o,u,v=map(lambda q:np.array(q,float),(o,u,v)); P=np.array(P,float); X=o+((P[:,0]/S-w/2)[:,None])*u+((h/2-P[:,1]/S)[:,None])*v; uv=proj(C[k],X); n0=np.cross(u,v)
    c0=X.mean(0)
    def pts(q): R=Ro.from_rotvec(q[:3]).as_matrix()@np.array([u,v,n0]); return np.array([c0+q[3:6]+sx*q[6]/2*R[0]+sy*q[7]/2*R[1] for sx,sy in((-1,1),(1,1),(1,-1),(-1,-1))]),R
    f=lambda q: np.r_[(proj(C[k],pts(q)[0])-uv).ravel(),(q[3:6]@n0)*3]
    s=least_squares(f,np.r_[0,0,0,0,0,0,80,50.],x_scale=[.1]*3+[5]*3+[10]*2); A,R=pts(s.x); print(nm,'size',s.x[6:].round(1),'px err',np.abs(f(s.x)).max().round(2),'n',R[2].round(3),'u',R[0].round(3),'v',R[1].round(3),'c',A.mean(0).round(1)); return A.mean(0),R,s.x[6:]
if __name__=='__main__':
    n=np.array([.36,.929,.081]); u=np.cross([0,0,1],n); u/=np.linalg.norm(u); v=np.cross(n,u); v/=np.linalg.norm(v); o=np.array([565.2,1086.8,758])
    L=pose('ta',o,u,v,[(168,610),(760,500),(800,880),(172,1030)],9,200,130,'left slots r1-r5')
    SV=np.array([(-509,980,791),(-611,967,789),(-513,991,713),(-627,942,691)],float)+OFF; o=SV.mean(0); ux=SV[1]-SV[0]+SV[3]-SV[2]; uy=SV[0]-SV[2]+SV[1]-SV[3]; ux/=np.linalg.norm(ux); uy-=ux*(uy@ux); uy/=np.linalg.norm(uy)
    P=np.array([(1228,328),(1772,318),(1848,612),(1272,612)],float)*1.12; P[:,0]-=1120
    Rr=pose('qx',o,ux,uy,P,8,140,130,'right slots r2-r6')
    P=np.array([(1045,165),(1835,130),(1975,770),(1140,765)],float)*1.12; P[:,0]-=1120
    Rf=pose('qx',o,ux,uy,P,8,140,130,'right frame')
    P=[(5,390),(955,245),(1040,1060),(25,1250)]; pose('ta',np.array([565.2,1086.8,758]),u,v,P,9,200,130,'left frame')
    pickle.dump((L,Rr,Rf),open('work/ov/vpose.pkl','wb'))
    a=rect('ta',L[0],L[1][0],L[1][1],210,120,9); b=rect('qx',Rf[0],Rf[1][0],Rf[1][1],150,120,9); cv2.imwrite('work/ov/lr.png',np.hstack([a,b]))
