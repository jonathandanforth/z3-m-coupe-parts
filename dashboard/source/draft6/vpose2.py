from vpose import *
def fit(k,o,u,v,P,S,w,h,nm,n_pri,size,vc):
    P=np.array(P,float); X=o+((P[:,0]/S-w/2)[:,None])*u+((h/2-P[:,1]/S)[:,None])*v; uv=proj(C[k],X)
    n=np.array(n_pri,float); n/=np.linalg.norm(n); uu=np.cross([0,0,1],n); uu/=np.linalg.norm(uu); vv=np.cross(n,uu); B=np.array([uu,vv,n]); c0=X.mean(0)
    def pts(q): R=B@Ro.from_rotvec(q[:3]).as_matrix().T; return np.array([c0+q[3:6]+sx*q[6]/2*R[0]+sy*q[7]/2*R[1] for sx,sy in((-1,1),(1,1),(1,-1),(-1,-1))]),R
    f=lambda q: np.r_[(proj(C[k],pts(q)[0])-uv).ravel()/3,q[:3]/.06,(q[3:6]@n)/5,(q[6:]-size)/1.5]
    s=least_squares(f,np.r_[0,0,0,0,0,0,size],x_scale=[.1]*3+[5]*3+[3]*2); A,R=pts(s.x); print(nm,'size',s.x[6:].round(1),'px err',np.abs(proj(C[k],A)-uv).max().round(2),'depth move',(s.x[3:6]@n).round(1),'turn deg',np.degrees(np.linalg.norm(s.x[:3])).round(1),'n',R[2].round(3),'c',A.mean(0).round(1)); return A.mean(0),R,s.x[6:]
if __name__=='__main__':
    n=np.array([.36,.929,.081]); u=np.cross([0,0,1],n); u/=np.linalg.norm(u); v=np.cross(n,u); v/=np.linalg.norm(v); o=np.array([565.2,1086.8,758])
    L=fit('ta',o,u,v,[(168,610),(760,500),(800,880),(172,1030)],9,200,130,'left r1-r5',(.36,.92,.14),(57.5,37.6),0)
    SV=np.array([(-509,980,791),(-611,967,789),(-513,991,713),(-627,942,691)],float)+OFF; o=SV.mean(0); ux=SV[1]-SV[0]+SV[3]-SV[2]; uy=SV[0]-SV[2]+SV[1]-SV[3]; ux/=np.linalg.norm(ux); uy-=ux*(uy@ux); uy/=np.linalg.norm(uy)
    P=np.array([(1228,328),(1772,318),(1848,612),(1272,612)],float)*1.12; P[:,0]-=1120
    Rr=fit('qx',o,ux,uy,P,8,140,130,'right r2-r6',(-.30,.94,.10),(72,37.6),0)
    pickle.dump((L,Rr),open('work/ov/vpose.pkl','wb'))
    cv2.imwrite('work/ov/lr.png',np.hstack([rect('ta',L[0],L[1][0],L[1][1],210,120,9),rect('qx',Rr[0],Rr[1][0],Rr[1][1],150,120,9)]))
