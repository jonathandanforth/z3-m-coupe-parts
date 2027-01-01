import sys; from lin import *; import cf14 as M, time
from pose import cur,dr,rep,PIV,TT_; from picks import PK
# skew: the rim, crease and front edge may stand a little askew (one side further back)
XN=['xF','xC','xR','cyaw','crol']; XS=np.array([.06,.06,.06,2.,2.])
base_split=M.split; m=M.m; BC,BS,BP,BR,BL=Sh.curves,Sh.surf,Sh.pl,Sh.rs,Sh.low
def warp(s,P):
    P=np.array(P,float); P[...,1]+=np.interp(P[...,1],[s.uF,s.uC,s.uR],[s.xF,s.xC,s.xR])*P[...,0]; return P
Sh.curves=lambda s:{k:warp(s,v) for k,v in BC(s).items()}
Sh.surf=lambda s,w:warp(s,BS(s,w))
CUR=np.zeros(5)
def split(v):
    s,q=base_split(v); 
    for n,x in zip(XN,CUR*XS): setattr(s,n,x)
    return s,q
M.split=split
Mcar0=M.car
def car2(s,P): # owner's car: pair may also stand turned a little about the up axis and about the column
    P=np.array(P,float); a,b=np.radians(s.cyaw),np.radians(s.crol); x,u=P[:,0].copy(),P[:,1]-60; P[:,0]=x*np.cos(a)-u*np.sin(a); P[:,1]=60+x*np.sin(a)+u*np.cos(a); x,z=P[:,0].copy(),P[:,2].copy(); P[:,0]=x*np.cos(b)-z*np.sin(b); P[:,2]=x*np.sin(b)+z*np.cos(b); return Mcar0(s,P)
M.car=car2
n0=m+35; WN=float(os.environ.get('WN','1.3'))
def F_(w,rp=None):
    global CUR
    v=w[:n0]; CUR[:]=w[n0:n0+5]; y=w[n0+5:n0+11]
    if rp is not None: rp.update(M.fun(v,True))
    a=M.fun(v); s,_=split(v); C=cur(s); P=np.vstack([s.surf('up'),s.surf('low')]); C['pnear']=C['pcurve'][:21]
    return np.concatenate([a]+[dr(k,C,P,TT_(y),rp)*WN for k in PK]+[w[n0:n0+5],y[:3]/.06,y[3:]/10])
if __name__=='__main__':
    PK['0446']['C']['pnear']=PK['0446']['S'][:7]; PK['0446']['S']=PK['0446']['S'][7:]
    PK['0434']['S']=PK['0434']['S']
    v=np.load('project/w/n9/p6.npy'); ini=os.environ.get('INI'); w=np.load(ini) if ini else np.r_[v,np.zeros(5),np.load('y0.npy')]
    t=time.time(); r0=F_(w); print('one call',time.time()-t,len(w),len(r0),'start',(r0**2).sum().round())
    xs=np.r_[np.ones(m),np.tile([.05,.05,.05,20,20,20,.1],4),np.ones(7),np.ones(5),[.02]*3,[3]*3]; lo=np.r_[-3*np.ones(m),w[m:]-1e3]; hi=np.r_[3*np.ones(m),w[m:]+1e3]; lo[n0:n0+5]=-3; hi[n0:n0+5]=3
    fix=os.environ.get('FIX','') 
    if 'x' in fix: lo[n0:n0+3]=-1e-6; hi[n0:n0+3]=1e-6; w[n0:n0+3]=0
    o=least_squares(F_,np.clip(w,lo,hi),bounds=(lo,hi),loss='soft_l1',f_scale=3,x_scale=xs,max_nfev=int(os.environ.get('NF','12'))); w=o.x; print('cost',round(o.cost,1),o.nfev,round(time.time()-t))
    np.save(os.environ.get('OUTW','w1.npy'),w); rp={}; F_(w,rp); s,_=split(w[:n0]); print({k:round(float(getattr(s,k)),2) for k in list(s.d)}); print(dict(zip(XN,(w[n0:n0+5]*XS).round(3))),'pose deg',np.degrees(w[n0+5:n0+8]).round(2),'move',w[n0+8:].round(1)); rep({k:d for k,d in rp.items() if isinstance(k,tuple) and isinstance(k[0],str)})
    for i in range(6): print(i,round(float(np.mean(np.concatenate([np.abs(e) for k,e in rp.items() if isinstance(k,tuple) and k[0]==i]))),2),{k[1]:round(float(np.abs(e).mean()),1) for k,e in rp.items() if isinstance(k,tuple) and k[0]==i})
