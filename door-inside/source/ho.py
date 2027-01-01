# seven photos of the same pressing solved together: a black door, b/c yellow doors in listing photos, d masked door, h/l/r close-ups of that door
import sys; sys.path[:0]=['work/w','work/w/src']; ARG=sys.argv[1:]; sys.argv=['x']
s=open('work/w/ba4.py').read(); s=s[:s.index("N=list(D)")]; exec(s)
import remap
sys.path[:0]=['work/w/src']; import geo
for k_ in('bez_f','bez_r','bez_t','bez_b'): del D[k_]
Z4=np.load('work/w/cams4.npz')
def pa(y,z,X=691.): kk=(X+352)/1058.; return tuple(remap.pj(remap._o,[[X,962+(y-962)*kk,601+(z-601)*kk]])[0]+np.array([768,1024]))   # pixel in photo a of a straightened reading
mh=lambda u,v:(2048-u*1.024,v*1.024)
D={n:(v[0],*v[1:],None,None,None) for n,v in D.items()}
def add(n,x,**o):
    old=list(D.get(n,(x,)+(None,)*7)); 
    for c_,q in o.items(): old[1+'abcdhlr'.index(c_)]=q
    D[n]=tuple(old)
add('n2',0,h=mh(700,597));add('n1',0,h=mh(825,712));add('n3',0,h=mh(87,38));add('slot_f',0,h=mh(1212,1058));add('cf',0,h=mh(1187,1240))
add('cr',0,r=mh(1415,1225));add('slot_r',0,r=mh(1222,1025));add('em_f',0,r=mh(625,262));add('em_rt',0,r=mh(1622,45))
add('foot_m',0,l=mh(978,968))
add('clip2',(691,937,412),a=pa(937,411),h=mh(1130,212))
add('clip4',(691,1067,437),a=pa(1055,436,709),h=None) if 0 else None
add('low0',(691,1324,402),a=pa(1325,406.6),l=mh(1000,385));add('low1',(691,1477,402),a=pa(1480,407),l=mh(1675,397))
add('tab1',(709,1347,440),a=pa(1338,446,709),l=mh(1047,355));add('tab0',(709,1507,442),a=pa(1500,449,709),l=mh(1685,365));add('tab2',(709,1215,425),a=pa(1206,430,709),l=mh(438,392))
add('six',(709,1300,606),a=pa(1288,611,709),l=mh(822,60));add('b',(709,1166,522),a=pa(1156,526,709),l=mh(320,233));add('h9',(705,1499,600),a=pa(1486,607,706),l=mh(1432,146))
add('h2',0,l=mh(1905,870)); add('h3',0,r=mh(897,715))
N=list(D);X0=np.array([D[n][0] for n in N],float)
SG=np.array([(3,3,3) if n in('cf','cr') else (5,60,4) if n[:4] in('slot','foot') else (40,60,60) if n[0]=='n' else (80,200,200) for n in N],float)
C7='abcdhlr'; CC.update(h=(1024,768),l=(1024,768),r=(1024,768))
O={c_:(np.array([i for i,n in enumerate(N) if D[n][1+j]]),np.array([D[n][1+j] for n in N if D[n][1+j]],float)) for j,c_ in enumerate(C7)}
_s=open('work/w/ba4.py').read(); i0=_s.index("cBot=");i1=_s.index("def un(x)"); exec(_s[i0:i1])
def un(x): return {c_:x[7*i:7*i+7] for i,c_ in enumerate(C7)},x[49:].reshape(-1,3)
def res(x):
    c,X=un(x); r=[cv(c['a'],fr,top),cv(c['a'],bot,rgt),cv(c['b'],botE,bB,CC['b']),cv(c['b'],rear,rB,CC['b']),cv(c['c'],botE,cBot,CC['c']),cv(c['c'],rear,cRear,CC['c']),cv(c['d'],frontE,dFr),cv(c['d'],botE,dBot),
      cv(c['h'],np.vstack([frontE,botE]),hE,CC['h'])*.6,cv(c['l'],botE,lE,CC['l'])*.6,cv(c['r'],np.vstack([botE,rear]),rE,CC['r'])*.6,
      (pj(c['a'],np.array([(773,825,300),(776,1847,300)]))-np.array([(1353,293),(1149,1557)])*K).ravel()]
    for n in C7: r.append((pj(c[n],X[O[n][0]],CC[n])-O[n][1]).ravel()*(.6 if n in 'hlr' else 1))
    r+=[((X-X0)/SG*2).ravel(),[(c['a'][6]-1540)/60,(c['b'][6]-c['c'][6])/60,(c['b'][6]-1800)/200,(c['d'][6]-1540)/60]+[(c[n][6]-1500)/60 for n in 'hlr']]
    return np.concatenate(r)
hE=np.array([mh(*q) for q in((0,475),(190,650),(400,820),(800,1080),(1000,1170),(1500,840),(1750,475),(1980,160))],float)
lE=np.array([mh(*q) for q in((20,1080),(600,1068),(1300,1040),(1950,1018))],float)
rE=np.array([mh(*q) for q in((60,675),(400,840),(800,1000),(1200,1145),(1660,985),(1800,770),(1950,520))],float)
import cv2
def start(n,f0):
    ix,u=O[n]; Xs=X4[ix]; b=None
    for fl in(cv2.SOLVEPNP_SQPNP,cv2.SOLVEPNP_EPNP):
        ok,rv,tv=cv2.solvePnP(Xs-[740,1385,560],u,np.array([[f0,0,CC[n][0]],[0,f0,CC[n][1]],[0,0,1.]]),None,flags=fl); p=np.r_[rv.ravel(),tv.ravel(),f0]
        s_=least_squares(lambda p:np.r_[(pj(p,Xs,CC[n])-u).ravel(),(p[6]-f0)/20],p,x_scale=[.05]*3+[50]*4,loss='soft_l1',f_scale=8)
        if b is None or s_.cost<b.cost:b=s_
    print('start',n,round(b.cost,1)); return b.x
X4=X0.copy();X4[[N.index(q) for q in('foot_m',)]]=0+X0[N.index('foot_m')]; n4=list(Z4['N'])
for i,n in enumerate(N):
    if n in n4: X4[i]=Z4['X'][n4.index(n)]
st=np.r_[Z4['a'],Z4['b'],Z4['c'],Z4['d'],start('h',1500),start('l',1500),start('r',1500),X4.ravel()]
HOLD=float(ARG[0]) if ARG else None      # hold the steel's face at 675+HOLD - .054(z-400)
res0=res
if HOLD is not None:
    ff=[N.index(n) for n in('clip2','low0','low1','em_rt','lat_u','lat_l')]
    ez=lambda y:geo.ease(y)
    def res(x): X=un(x)[1][ff]; return np.r_[res0(x),(X[:,0]-(675+HOLD-.054*(X[:,2]-400)-ez(X[:,1])))/1.]
HO=[('dome_m','a'),('em_f','b'),('dome_r','c'),('n2','d'),('n1','h'),('slot_f','h'),('em_f','r'),('foot_m','l'),('dome_f','b'),('n3','a')]
KEEP={k:(v[0].copy(),v[1].copy()) for k,v in O.items()}
for n_,k_ in HO: i_=N.index(n_); m_=O[k_][0]!=i_; O[k_]=(O[k_][0][m_],O[k_][1][m_])
g_=np.load('work/w/ov/cams7_good.npz'); st=np.r_[tuple(g_[k_] for k_ in C7)+(g_['X'].ravel(),)]
s=least_squares(res,st,x_scale=np.r_[([.05]*3+[50]*4)*7,np.full(X0.size,20.)],loss='soft_l1',f_scale=4,max_nfev=40)
c,X=un(s.x); 
import trimesh
for n_,k_ in HO:
    i_=N.index(n_); u=KEEP[k_][1][list(KEEP[k_][0]).index(i_)]; q=R.from_rotvec(c[k_][:3]).apply(X[i_]-[740,1385,560])+c[k_][3:6]; e_=np.hypot(*(pj(c[k_],X[[i_]],CC[k_])[0]-u)); print(n_,k_,'px',round(e_,1),'mm',round(e_*q[2]/c[k_][6],1))
for k_ in C7:
    o=O[k_]; q=R.from_rotvec(c[k_][:3]).apply(X[o[0]]-[740,1385,560])+c[k_][3:6]; e_=np.hypot(*(pj(c[k_],X[o[0]],CC[k_])-o[1]).T); print('fit',k_,len(e_),'px',round(float(np.median(e_)),1),'mm',round(float(np.median(e_*q[:,2]/c[k_][6])),1))
