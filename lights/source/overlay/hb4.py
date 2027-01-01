import sys; sys.path[:0]=['work/ov','work/w']
from hb import *
z1=lambda x,y:(30+x/4.6,55+y/4.6); z2=lambda x,y:(30+x/4.5,75+y/4.5)
pr.update(HCr=((388,-463,569),(1.5,5,1.5)),LCr=((537.5,-401,564),(1.5,5,1.5)),WIu=((463,-362,592),(15,60,15)),WOu=((605.5,-337,587),(15,60,15)),VSu=((455,-436,567),(20,40,20)),LVu=((480,-431,632),(15,30,8)),DIu=((463,-394,630),(15,40,15)),DOu=((605,-368,625),(15,40,15)),SOu=((581,-372,623),(15,40,15)),B1=((393,-523,647),(12,15,12)),VH=((351,-440,586),(12,30,12)),TBu=((652,-335,569),(15,40,15)))
C5=dict(HCr=z1(1245,245),LCr=z1(700,315),PB=z1(1015,245),WIu=z1(880,78),WOu=z1(445,225),C1=z1(255,650),C2=z1(950,590),C3=z1(1570,520),Sl1=z1(825,595),Sl2=z1(1440,510),TI=z1(1772,455),TO=z1(355,468),S1=z1(165,585),AH=z1(553,262),TIP=z1(1957,777),TBu=z1(265,400))
D2=dict(HCr=z2(1385,505),PB=z2(1065,660),WIu=z2(893,440),WOu=z2(380,355),VSu=z2(1085,510),LVu=z2(965,238),DIu=z2(935,320),DOu=z2(420,255),SOu=z2(495,265),TI=z2(1835,675),TO=z2(480,610),B1=z2(1460,90),VH=z2(1600,425),TBu=z2(290,330))
N=list(pr); X0=np.array([pr[n][0] for n in N],float); S=np.array([pr[n][1] for n in N],float)
c0,P0,_=pickle.load(open('hb.pkl','rb')); Xi=X0.copy()
for i,n in enumerate(N):
    if n in P0: Xi[i]=P0[n]
W=[(A,1,5.),(B,-1,5.),(C5,1,1.3),(D2,1,1.3)]
def c512(pos,tgt,up,f): return np.r_[rot(np.array(tgt,float)-pos,up),pos,f,256,171]
def res(t,full=0):
    X=t[36:].reshape(-1,3); r=[]
    for j,(O,s,w) in enumerate(W):
        k=[N.index(n) for n in O]; r.append((proj(t[9*j:9*j+9],X[k]*[s,1,1])-np.array(list(O.values()),float)))
    if full: return r
    f=t[[6,15,24,33]]; return np.r_[np.concatenate([a/w[2] for a,w in zip(r,W)]).ravel(),((X-X0)/S).ravel(),(f-[1500,1500,700,700])/[200,200,250,250],(t[[7,16]]-1024)/40,(t[[8,17]]-461)/40,(t[[25,34]]-256)/12,(t[[26,35]]-171)/12]
best=None; tg=np.array([490,-470,560.])
for d in ((0,300,-900),(0,600,-800)):
  for e in ((0,900,150),(-300,850,250)):
    t0=np.r_[c0,c512(tg+d,tg,(0,1,.3),700),c512(tg+e,tg,(0,0,1),700),Xi.ravel()]
    s=least_squares(res,t0,x_scale=np.r_[np.tile(np.r_[[.05]*3,[60]*3,150,20,20],4),np.full(X0.size,8.)],loss='soft_l1',max_nfev=1500); print(d,e,s.cost)
    if best is None or s.cost<best.cost: best=s
s=best; r=res(s.x,1); X=s.x[36:].reshape(-1,3); sd=np.sqrt(np.diag(np.linalg.pinv(s.jac.T@s.jac)))[36:].reshape(-1,3)
for j in range(4): print('cam',s.x[9*j+3:9*j+9].round(0),'rms',np.sqrt((r[j]**2).sum(1).mean()).round(2))
for i,n in enumerate(N): print(f'{n:4s}',X[i].round(1),'+-',sd[i].round(1),'d model',(X[i]-X0[i]).round(1),*[r[j][list(O).index(n)].round(1) if n in O else '-' for j,(O,_,_) in enumerate(W)])
pickle.dump((s.x[:36],dict(zip(N,X)),dict(zip(N,sd))),open('hb4.pkl','wb'))
