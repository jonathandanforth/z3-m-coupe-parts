from tape import *
WD={'fb':[(31.5,122.4),(18,121.5),(12.25,120.7),(.6,122.3)],'an':[(4,118.6),(7,117.),(16,112.4),(19,112.),(25,109.3)],
    'fr':[(11,108.),(14,112.8),(17,118.),(20,123.),(23,127.2),(26,133.),(29,142.2),(32,154.2),(35,164.8)]}
def fit(k,deg):
    c=np.array(sorted(T[k]));uv=np.array([T[k][i] for i in c]);C,d=ray(k,uv);R,t,f=cam(k);dc=d@R.T;s=c*10.;m=150.;w=np.array(WD[k])
    zf=lambda a,s:np.polyval(a,(s-m)/150)*100
    def F(p):
        a=p[:-1];X=dc*zf(a,s)[:,None];g=np.diff(s);L=np.linalg.norm(np.diff(X,axis=0),axis=1);return np.r_[(L-g)/.12,(p[-1]*1e4/zf(a,w[:,0]*10)-w[:,1])/1.]
    a=np.zeros(deg+1);a[-1]=4.2;a[-2]={'fr':-1.,'fb':0,'an':.1}[k]
    r=least_squares(F,np.r_[a,5.],loss='soft_l1');cov=np.linalg.pinv(r.jac.T@r.jac)*max(1,2*r.cost/len(r.fun));return s,uv,C,d,dc,zf,r.x,cov,r.fun
if __name__=='__main__':
    for k in T:
        zm=zmap(k)
        for deg in(1,2,3):
            s,uv,C,d,dc,zf,p,cov,e=fit(k,deg);a=p[:-1];sd=lambda q:100*np.sqrt(np.array([((q-150)/150)**i for i in range(deg,-1,-1)])@cov[:-1,:-1]@np.array([((q-150)/150)**i for i in range(deg,-1,-1)]))
            print(k,deg,'rms %.2f'%np.sqrt(np.mean(e**2)),'width mm %.1f'%(p[-1]*1e4/1795),{int(q/10):(round(float(zf(a,q)),1),round(float(sd(q)),1)) for q in(0,50,100,200,280,310,380) if q<=s.max()+5})
        q=[]
        for u,v in uv:
            w=zm[int(v)-4:int(v)+5,int(u)-4:int(u)+5];w=w[np.isfinite(w)&(w>50)];q.append(np.median(w) if len(w) else np.nan)
        print('   scan depth under the tape / tape depth:',{int(x/10):round(float(y/zf(a,x)),3) for x,y in zip(s,q)})
