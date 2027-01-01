import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
    exec(open('wh2.py').read().split("if __name__=='__main__':")[0])
import lin,joint as Jn,pose,time; from pose import cur,dr,rep,TT_
from picks import PK
KS=os.environ.get('KS','0446,0484,0469,0434').split(','); DC={k:np.zeros(7) for k in OD}
def prj2(k,X,dz=None):
    j=OD[k]; d=DC[k]; q=(np.asarray(X)-j['position_mm']-d[3:6])@cv2.Rodrigues(np.array(j['rotation_vector']))[0].T@rot(d[:3]).T; x=q[:,:2]/q[:,2:]; r=(x**2).sum(1,keepdims=True); return j['focal_px']*(1+d[6])*x*(1+j['k1']*r)+np.array(j['center_px'])
if os.path.exists('rimpicks.npz') and os.environ.get('RP','1')=='1':
    for k_,v_ in np.load('rimpicks.npz').items(): W[k_[1:]]=v_
    z_=W['0434']; lo_=z_[:,0].min(); W['0434']=z_[~((z_[:,0]<lo_+32)&(z_[:,1]>405)&(z_[:,1]<500))]
prj=prj2; lin.prj=prj2; pose.prj=prj2; Jn.prj=prj2
n0=Jn.n0; SC=np.array([.007]*3+[10.]*3+[.01]); WN=1.3
AN=np.array([(0,1000,850),(0,1150,600),(0,1350,500),(-500,950,830),(600,980,780),(340,900,900),(-400,1000,500.)]); AS=float(os.environ.get('AS','4')); A0={k:lin.prj(k,AN) for k in KS}
PP=dict(PK); 
if 'pnear' not in PK['0446']['C']: PK['0446']['C']['pnear']=PK['0446']['S'][:7]; PK['0446']['S']=PK['0446']['S'][7:]
WW={k:np.sqrt(24/len(W[k]))*1.2 for k in KS}
# all parameters: shape and the six loose photos, skew, covers' pose (6), wheel (7), four cameras (7 each, in sigmas)
def F2(w,rp=None):
    v=w[:n0]; Jn.CUR[:]=w[n0:n0+5]; y=w[n0+5:n0+11]; wh=w[n0+11:n0+18]; cs=w[n0+18:].reshape(-1,7)
    for k,c_ in zip(KS,cs): DC[k]=c_*SC
    if rp is not None: rp.update(M.fun(v,True))
    a=M.fun(v); s,_=Jn.split(v); C=cur(s); P=np.vstack([s.surf('up'),s.surf('low')]); C['pnear']=C['pcurve'][:21]
    R=[a]+[dr(k,C,P,TT_(y),rp)*WN for k in KS]
    X,n=torus(wh); 
    for k in KS:
        p=prj2(k,X); h=p[ConvexHull(p).vertices]; h=np.vstack([h,h[:1]]); z=W[k]; d=np.linalg.norm(dline(h,z),axis=1)*np.array([cv2.pointPolygonTest(h.astype(np.float32),(float(e),float(g_)),False) for e,g_ in z]); R.append(d*WW[k]); 
        if rp is not None: rp[k,'wheel']=d
    ua=rot(y[:3])@PL[:3,:3]@np.array([0,1,0.]); rn=rot(y[:3])@PL[:3,:3]@np.array([-s.xR,1,0.]); rn/=np.linalg.norm(rn)
    if rp is not None: rp['info']=(ua,rn,n,X.mean(0))
    R.append(np.r_[w[n0:n0+5]*np.array([SK,SK,SK,1,1]),y[:3]/.06,y[3:]/10,cs.ravel()/2,np.concatenate([(prj2(k,AN)-A0[k]).ravel() for k in KS])/AS,(wh[5]-Rm)/2,(wh[6]-r0)/1.5,wh[:3]/15,(rn-n)/.012]); return np.concatenate(R)
M=Jn.M; SK=float(os.environ.get('SK','3'))
if __name__=='__main__':
    w0=np.load(os.environ['INI']) if 'INI' in os.environ else np.r_[np.load('wx.npy')[:n0+11],np.zeros(5),Rm,r0,np.zeros(28)]
    m=Jn.m; xs=np.r_[np.ones(m),np.tile([.05,.05,.05,20,20,20,.1],4),np.ones(7),np.ones(5),[.02]*3,[3]*3,[3]*3,[.02]*2,2,1,np.ones(7*len(KS))]; lo=np.r_[-3*np.ones(m),-np.inf*np.ones(len(w0)-m)]; hi=-lo.copy(); exec(os.environ.get('BND','pass')); t=time.time(); print('start',round(float((F2(w0)**2).sum())))
    o=least_squares(F2,np.clip(w0,lo+1e-9,hi-1e-9),bounds=(lo,hi),loss='soft_l1',f_scale=3,x_scale=xs,max_nfev=int(os.environ.get('NF','30'))); w=o.x; np.save(os.environ.get('OUTW','w2.npy'),w); print('cost',round(o.cost,1),o.nfev,round(time.time()-t)); rp={}; F2(w,rp); s,_=Jn.split(w[:n0]); print({k:round(float(getattr(s,k)),2) for k in s.d}); print(dict(zip(Jn.XN,(w[n0:n0+5]*Jn.XS).round(3).tolist())),'covers turn',np.degrees(w[n0+5:n0+8]).round(2),'move',w[n0+8:n0+11].round(1)); ua,rn,n,cw=rp['info']; A_=lambda n:(round(np.degrees(np.arctan2(n[0],n[1])),2),round(np.degrees(np.arcsin(n[2])),2)); print('axis covers',A_(ua),'rim normal',A_(rn),'wheel',A_(n),'wheel centre',cw.round(1),'R r',w[n0+16:n0+18].round(1)); print('far points moved px',{k:np.linalg.norm(prj2(k,AN)-A0[k],axis=1).round(1).tolist() for k in KS}); print('cams',{k:(DC[k]*[57.3]*1).round(2).tolist()[:3]+DC[k][3:].round(3).tolist() for k in KS})
    rep({k:(d if d.ndim==2 else d) for k,d in rp.items() if isinstance(k,tuple) and isinstance(k[0],str) and k[1]!='wheel'}); print({k[0]:round(float(np.sqrt((d**2).mean())),2) for k,d in rp.items() if isinstance(k,tuple) and k[1]=='wheel'})
    for i in range(6): print(i,round(float(np.mean(np.concatenate([np.abs(e) for k,e in rp.items() if isinstance(k,tuple) and k[0]==i]))),2),{k[1]:round(float(np.abs(e).mean()),1) for k,e in rp.items() if isinstance(k,tuple) and k[0]==i})
