import sys; sys.path[:0]=['project/w/n9']; from cf13 import *
old=np.load(os.environ.get('INI','u5.npy')); mo=len(old)-28; v=old
v=np.r_[v[:m+28],np.zeros(7)] if len(v)<m+35 else v

if os.environ.get('RE','1')=='1':
    v[:m]=np.where(np.arange(m)<m,v[:m],0); s,q=split(v)
    def p3(X,uv,f=1400,cc=(200,150)):
        X=np.array(X,float); uv=np.array(uv,float); K=np.array([[f,0,cc[0]],[0,f,cc[1]],[0,0,1.]]); b=None
        for fl in(cv2.SOLVEPNP_SQPNP,cv2.SOLVEPNP_EPNP,cv2.SOLVEPNP_ITERATIVE):
            try: ok,r,t=cv2.solvePnP(X,uv,K,None,flags=fl)
            except cv2.error: continue
            if ok and t[2]>0:
                o=least_squares(lambda y:(pj(np.r_[y,f,cc],X)-uv).ravel(),np.r_[r.ravel(),t.ravel()],loss='soft_l1',f_scale=3,x_scale=[.05]*3+[20]*3)
                if b is None or o.cost<b.cost: b=o
        print('pnp',b.cost,(pj(np.r_[b.x,f,cc],X)-uv).round(1).tolist()); return b.x
    rc=s.rs([s.uF],[-25.])[0]; rr=s.rs([s.uR],[0.])[0]; r1=s.rs([s.uF+72],[-25.])[0]
    C=s.curves(); low=lambda u,i:s.low(u)[i]
    q[1][:6]=p3([rc,r1,rr,s.pl(s.s1,s.uF),s.pl(s.s0,s.uF),s.pl(s.s1,s.us),s.pl(s.s0,s.us),s.pl(s.xa,s.ua),s.pl(s.xb,s.ub)],[(107,221),(215,205),(340,195),(104,124),(95.5,106),(197,101),(204,91),(103,125),(137,133)]); q[1][6]=np.log(1400)
    q[2][:6]=p3([rc,(s.W(s.uF),s.uF,0),(s.W(s.uR),s.uR,0),s.pl(s.s1,s.uF),s.pl(s.s0,s.uF),s.pl(s.s1,s.us),s.pl(s.s0,s.us)],[(332.5,213),(112,247),(88,130),(250,179),(215,172),(219,117.5),(197,117)]); q[2][6]=np.log(1400)
    v[m:m+28]=q.ravel(); iz=[N.index(k) for k in('p1x','p1y','p2x','p2y')]; v[iz]=0
xs=np.r_[np.ones(m),np.tile([.05,.05,.05,20,20,20,.1],4),np.ones(7)]; W4=np.tile([1.2,1.2,1.2,400,400,900,1.],4); lo=np.r_[-3*np.ones(m),v[m:m+28]-W4,-4*np.ones(7)]; hi=np.r_[3*np.ones(m),v[m:m+28]+W4,4*np.ones(7)]
print('start',(fun(v)**2).sum().round(),m)
for fs in(8,3): o=least_squares(fun,np.clip(v,lo,hi),bounds=(lo,hi),loss='soft_l1',f_scale=fs,x_scale=xs,max_nfev=40); v=o.x; print('cost',round(o.cost,1),o.nfev,flush=True)
s,q=split(v); print({k:round(float(x),2) for k,x in s.d.items()}); print('f',[round(float(np.exp(a[6]))) for a in q[:3]]); report(v); np.save(OUT,v); print('bk',v[m+28:].round(2))
