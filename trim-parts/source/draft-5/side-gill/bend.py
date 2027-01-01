from gs import *
from gcad import ev,slab,d
import trimesh
from scipy.optimize import least_squares
z=np.load('gC.npy'); o,P,S,kn=model(z); V=views(z)
sh,cF,cB=slab(d['F'],d['B']); fx=lambda Q:np.c_[ev(cF,Q[:,0],Q[:,1]),Q]
D='m-coupe-master/stage-2027-01-01-doors-and-gill-flank/stl/'
a=trimesh.load('trim-parts/car/trim_side_gill_body_left.stl'); g=trimesh.load(D+'gill.stl')
def outer(m,Q):
    l,i,_=m.ray.intersects_location(np.c_[np.full(len(Q),900.),Q],np.tile([-1.,0,0],(len(Q),1)),multiple_hits=True); r=np.full(len(Q),np.nan)
    for p,k in zip(l,i): r[k]=np.nanmax([r[k],p[0]])
    return r
c=np.array([565,657.]); E=[]
for n in('T','L','R'): q=d[n][::4]; E.append(c+(q-c)*[.992,.96])
for n in('PU','PL'): q=d[n][::6,1:]; cc=q.mean(0); E.append(q+(q-c)/np.linalg.norm(q-c,axis=1)[:,None]*2.5)
lab=np.repeat(range(5),[len(e) for e in E]); Q=np.vstack(E); dx=outer(g,Q)-outer(a,Q); ok=np.isfinite(dx); Q,dx,lab=Q[ok],dx[ok],lab[ok]; X=fx(Q); Y=X.copy(); Y[:,0]+=dx
print('bend',[(('T','L','R','PU','PL')[k],dx[lab==k].min().round(1),dx[lab==k].max().round(1)) for k in range(5)])
for v,w,h in(('1',W,H),('2',W2,H2)):
    u=V[v](X); k0=SL['c1'] if v=='1' else SL['c2']; f0=F1 if v=='1' else z[SL['f2']][0]*1000; kd=K1 if v=='1' else z[SL['k2']][0]; C0=z[k0]; cc=np.array([w/2,h/2])
    for free in(0,1):
        pr=lambda p:cam(f0*np.exp(p[6]*free),p[:3],p[3:6]*100,Y,cc,kd+p[7]*free); r=least_squares(lambda p:np.r_[(pr(p)-u).ravel(),p[6]*30,p[7]*30],np.r_[C0,0,0],x_scale=np.r_[[.01]*3,[.1]*3,.01,.01]); e=np.linalg.norm(pr(r.x)-u,axis=1); dpx=f0/np.linalg.norm(r.x[3:6]*100)
        print('photo',v,'zoom free' if free else 'zoom fixed','rms px',np.sqrt((e**2).mean()).round(2),'max',e.max().round(1),'px/mm',round(dpx,2),'mm rms',(np.sqrt((e**2).mean())/dpx).round(2),'max mm',(e.max()/dpx).round(2),'zoom',np.exp(r.x[6]*free).round(3))
# how much of the change is only a turn of the whole part?
mx,my=X.mean(0),Y.mean(0); U_,_,Vt=np.linalg.svd((X-mx).T@(Y-my)); Rr=(Vt.T@np.diag([1,1,np.sign(np.linalg.det(Vt.T@U_.T))])@U_.T); res=Y-my-(X-mx)@Rr.T; rv=np.degrees(cv2.Rodrigues(Rr)[0].ravel()); print('turn deg about x,y,z',rv.round(2),'shift',(my-mx).round(2),'left over mm rms',np.sqrt((res**2).sum(1).mean()).round(2),'max',np.abs(res[:,0]).max().round(1)); print('leftover x along y',[(('T','L','R','PU','PL')[k],[(int(q[0]),float(r)) for q,r in zip(Q[lab==k][::5],res[lab==k][::5,0].round(1))]) for k in range(5)])
print('--- car photos')
pts={'D':o['TF'][0],'C':o['R'][0],'B':o['TF'][-1]}
def shift(p):
    q=np.array([p[1:]]); q=c+(q-c)*[.985,.93]; v=outer(g,q)-outer(a,q); return v[0]
tot=[[],[]]
for k,ob in CAR.items():
    A=CR[k]; M_=np.array([A[3],1,1.]); cc=CB[k]; row=[]
    for n in('D','C','B','TL','TR','BR','BL','u1o','u2o','u3o','l1o','l2o','l3o'):
        if n not in ob: continue
        p=pts[n] if n in pts else P[PTS.index(n)]; s_=shift(p) if n in pts else (outer(g,p[None,1:])-outer(a,p[None,1:]))[0]
        if not np.isfinite(s_) or abs(s_)>9: continue
        t=np.array(ob[n],float)/A[2]+A[:2]; e0=np.linalg.norm(prj(cc,p[None]*M_)[0]-t); e1=np.linalg.norm(prj(cc,(p+[s_,0,0])[None]*M_)[0]-t); row.append(f'{n} dx{s_:.1f}: {e0:.1f}->{e1:.1f}'); tot[0].append(e0**2); tot[1].append(e1**2)
    print(k,row)
print('rms px mine',np.mean(tot[0])**.5,'master',np.mean(tot[1])**.5)
