"""second step: rays lean along the handle where the foot and the housing stand out toward the door, so that their end walls are hit squarely"""
import sys,math,os; sys.path.insert(0,'work/w/build')
import numpy as np, bspl
from scipy.interpolate import CubicSpline,PchipInterpolator
from scipy.ndimage import map_coordinates,spline_filter
Zf=np.load('work/w/c13/hfield.npz'); d,x,y,z,SC=[Zf[k] for k in('d','x','y','z','SC')]; h=x[1]-x[0]; say=lambda *a:print(*a,flush=True)
smax=lambda a,b,k:np.maximum(a,b)+np.maximum(k-np.abs(a-b),0)**2/(4*k); d=smax(d,x[:,None,None]-674.,5.); dF=spline_filter(d,order=3,mode='nearest')
D=lambda P:map_coordinates(dF,np.stack([(P[...,i]-o)/h for i,o in enumerate((x[0],y[0],z[0]))]),order=3,mode='nearest',prefilter=False)
s0=np.r_[0,np.cumsum(np.linalg.norm(np.diff(SC,axis=0),axis=1))]; hc=np.array([1258.6,686.5]); T0=SC[1]-SC[0]; T0/=np.linalg.norm(T0); Te=np.array([-.34,.94]); n0=58
S_p=np.r_[s0[0:n0:6],s0[n0-6]+np.linalg.norm(hc-SC[n0-6])*1.02]; cs=CubicSpline(S_p,np.vstack([SC[0:n0:6],hc]),bc_type=((1,T0),(1,Te))); Lc=S_p[-1]; xc=PchipInterpolator([0,40,75,120,Lc-45,Lc],[634,630,623,624,634,644]); say('length',round(Lc,1))
P=dict(a1=1.1,f0=2.,f1=40.,f2=58.,a2=-1.1,p0=132.,p1=150.,p2=185.,pw=1.5); P.update({k:float(v) for k,v in (q.split('=') for q in sys.argv[1:] if '=' in q)})
A1=PchipInterpolator([-1,P['f0'],P['f1'],P['f2'],Lc+1],[0,0,P['a1'],0,0]); A2=PchipInterpolator([-1,P['p0'],P['p1'],P['p2'],Lc+1],[0,0,P['a2'],0,0])
NS,NA,NF=int(P.get('ns',210)),180,24; th=np.linspace(0,2*np.pi,NA+1)[:-1]; r_=np.arange(0,90,.5); w=np.cos(th/2)**2; w=w**P['pw']
# denser stations where the rays lean
q=np.linspace(.25,Lc,4000); den=1+1.2*np.exp(-((q-P['f1'])/16)**2)+P.get('dd',2.5)*np.exp(-((q-(P['p1']+10))/18)**2); cu=np.cumsum(den); ss=np.interp(np.linspace(cu[0],cu[-1],NS),cu,q)
def shoot(O,U):
    Q=O[...,None,:]+U[...,None,:]*r_[:,None]; v=D(Q); i=np.argmax(v>0,axis=-1); ok=(v>0).any(-1)&(v[...,0]<0); lo=r_[np.maximum(i-1,0)]; hi=r_[i]
    for _ in range(22): m=(lo+hi)/2; k=D(O+U*m[...,None])>0; hi=np.where(k,m,hi); lo=np.where(k,lo,m)
    return O+U*((lo+hi)/2)[...,None],ok
C2=cs(ss); T2=cs(ss,1); T2/=np.linalg.norm(T2,axis=1)[:,None]; O=np.c_[xc(ss),C2]; T3=np.c_[np.zeros(NS),T2]; N3=np.c_[np.zeros(NS),-T2[:,1],T2[:,0]]
def U(i,extra=None):
    t=(A1(ss[i])+A2(ss[i]))*w if extra is None else np.full(NA,extra); b=np.cos(th)[:,None]*np.array([1.,0,0])+np.sin(th)[:,None]*N3[i]; return b*np.cos(t)[:,None]+T3[i]*np.sin(t)[:,None]
R=[shoot(np.repeat(O[i][None],NA,0),U(i)) for i in range(NS)]+[shoot(np.repeat(O[-1][None],NA,0),U(-1,p)) for p in np.linspace(0,np.pi/2,NF+1)[1:]]
G=np.array([a for a,b in R]); say('missed',sum((~b).sum() for a,b in R)); G[-1]=G[-1].mean(0); G=np.concatenate([G,G[:,:1]],1); n,m=G.shape[:2]
st=np.linalg.norm(np.diff(G,axis=0),axis=2); say('longest step between stations',st.max().round(1),'at',G[np.unravel_index(st.argmax(),st.shape)].round(0).tolist(),'over 5:',int((st>5).sum()))
from scipy.interpolate import make_lsq_spline,BSpline
mc=np.linalg.norm(np.diff(G,axis=0),axis=2); mc=np.sqrt((mc**2).mean(1)); mc=np.maximum(mc,.15*np.median(mc)); uu=np.r_[0,np.cumsum(mc)]; uu/=uu[-1]; vv=np.linspace(0,1,m)
nk=int(P.get('ku',120)); ku=np.r_[[0]*4,np.interp(np.linspace(0,1,nk+1)[1:-1],np.linspace(0,1,n),uu),[1]*4]; kv=bspl.knots(int(P.get('kv',64)))
wu=np.ones(n); wu[[0,-1]]=60; wv=np.ones(m); wv[[0,-1]]=6
def fit2(G): 
    a=make_lsq_spline(uu,G.reshape(n,-1),ku,3,w=wu).c.reshape(-1,m,3); a[0],a[-1]=G[0],G[-1]; return make_lsq_spline(vv,a.transpose(1,0,2).reshape(m,-1),kv,3,w=wv).c.reshape(-1,a.shape[0],3).transpose(1,0,2)
c=fit2(G); c[:,-1]=c[:,0]=(c[:,0]+c[:,-1])/2; c[-1]=c[-1].mean(0); c[0,:,1:]=(lambda q:q-((q-C2[0])@T2[0])[:,None]*T2[0])(c[0,:,1:]); E=np.linalg.norm(bspl.ev(c,ku,kv,uu,vv)-G,axis=2); keep=G[...,0]<668; np.savez('work/w/c13/hsurf.npz',c=c,ku=ku,kv=kv)
say('fit mean',E[keep].mean().round(3),'max',E[keep].max().round(2),'at',G[np.unravel_index(np.where(keep,E,0).argmax(),E.shape)].round(0).tolist(),'over .15:',int((E[keep]>.15).sum()),'front (x<630) max',E[G[...,0]<630].max().round(3))
np.save('work/w/c13/hgrid2.npy',G)
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
fig,ax=plt.subplots(1,3,figsize=(19,6)); ax[0].imshow(np.clip(E,0,.5).T,aspect='auto',origin='lower'); B=E>.15
ax[1].plot(G[...,1].T[::3].T,G[...,0].T[::3].T,c='k',lw=.3); ax[1].plot(G[...,1].T,G[...,0].T,c='b',lw=.2); ax[1].scatter(G[B][:,1],G[B][:,0],c='r',s=4); ax[2].plot(G[...,1].T,G[...,2].T,c='b',lw=.2); ax[2].plot(G[...,1],G[...,2],c='k',lw=.2); ax[2].scatter(G[B][:,1],G[B][:,2],c='r',s=4); ax[2].set_aspect('equal'); plt.tight_layout(); plt.savefig('work/w/c13/hfit.png',dpi=70)
