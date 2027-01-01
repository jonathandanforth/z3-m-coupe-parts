import numpy as np,sys
src=open('work/w/fit2.py').read().split("N=['bez_ft'")[0]; exec(src)
def edgeS(vals,ax,pick): 
    o=[]
    for v in vals:
        w=d.section([0,1,0] if ax else [0,0,1],[0,v,0] if ax else [0,0,v]).vertices; o.append(pick(w))
    return np.array(o)
frontE=edgeS(np.linspace(303,760,60),0,lambda w:w[w[:,1]<w[:,1].min()+1.5].mean(0))
botE=edgeS(np.linspace(826,1845,60),1,lambda w:w[w[:,2]<w[:,2].min()+1.5].mean(0))
CC=dict(a=(768,1024),b=(1024,682.5),c=(1024,682.5),d=(768,1024))
def cv(p,c,o,cc=(768,1024)):
    q=pj(p,c,cc); return cKDTree(np.vstack([q[:-1]+(q[1:]-q[:-1])*k for k in np.linspace(0,1,8)])).query(o)[0]
k=1.024; mb=lambda u,v:(u*k,v*k); mc=lambda u,v:(2048-u*k,v*k); md=lambda u,v:(1536-u,v)
q2=lambda x,y:((x/1.9+540),(y/1.9+880))     # already in original pixels of photo a
mr=lambda u,v:(2048-u,v); aa=lambda u,v:(u*k,v*k)
D=dict(bez_f=((668,1339,657),q2(455,330),mb(1182,580),mc(822,583),None),bez_r=((668,1447,657),q2(460,571),mb(1010,580),mc(1002,585),None),bez_t=((668,1393,690),q2(385,451),mb(1097,517),mc(912,521),None),bez_b=((668,1393,622),q2(530,450),mb(1095,642),mc(915,647),None),
 dome_f=((715,1066,350),(1267,677),(1615,1106),mr(424,1097),md(777,1031)),dome_m=((715,1326,350),(1205,1040),(1222,1124),mr(830,1112),md(1104,910)),dome_r=((715,1583,350),(1162,1362),(778,1140),mr(1276,1131),md(1362,817)),
 em_f=((710,1690,350),(1153,1500),(568,1160),(563,1152),None),em_rt=((710,1810,420),(1037,1608),(360,1042),(357,1044),None),
 lat_u=((690,1861,589),None,(238,726),mr(1828,743),None),lat_l=((690,1861,549),None,(251,790),mr(1812,807),None),
 cf=((773,826,298),None,(1908,1155),mr(128,1133),md(400,1286)),cr=((776,1847,298),(1175,1595),(309,1220),mr(1714,1202),None),slot_f=((770,838,304),None,(1876,1132),mr(166,1113),md(447,1254)),slot_r=((770,1832,304),None,(368,1188),mr(1671,1172),md(1523,838)),
 foot_f=((772,1066,306),None,None,None,md(800,1127)),foot_m=((772,1326,306),None,None,None,md(1110,999)),foot_r=((772,1583,306),None,None,None,md(1360,897)),
 n1=((762,873,407),(1210,373),None,None,md(407,1192)),n2=((762,873,441),(1158,367),None,None,md(390,1165)),n3=((762,873,650),(831,363),None,None,md(291,1031)),n4=((762,873,684),(786,362),None,None,md(280,1013)),
 h1=((740,1110,320),None,None,None,md(849,1059)),h2=((740,1530,320),None,None,None,md(1294,907)),h3=((740,1722,320),None,None,None,md(1483,819)),
 facer=((700,1850,360),None,None,None,md(1502,767)),facef=((700,900,360),None,None,None,md(481,1106)))
N=list(D);X0=np.array([D[n][0] for n in N],float); SG=np.array([(3,3,3) if n in('cf','cr') else (5,60,4) if n[:4] in('slot','foot') else (40,60,60) if n[0]=='n' else (80,200,200) for n in N],float)
if len(sys.argv)>1: X0[:,0]+=np.where(SG[:,0]>50,float(sys.argv[1]),0)
O={c:(np.array([i for i,n in enumerate(N) if D[n][1+j]]),np.array([D[n][1+j] for n in N if D[n][1+j]],float)) for j,c in enumerate('abcd')}
cBot=np.array([mr(*q) for q in((130,1133),(210,1134),(435,1138),(835,1153),(1272,1176),(1620,1196),(1712,1201))],float);cRear=np.array([mr(*q) for q in((1714,1201),(1750,1120),(1775,1050),(1800,980),(1830,890))],float)
bB=np.array([(735,1198),(805,1194),(1190,1176),(1245,1173),(1580,1160),(1640,1157),(1800,1156),(1900,1155),(480,1212)],float);rB=np.array([(152,690),(170,760),(185,820),(218,950),(238,1010),(262,1090),(285,1150),(305,1215)],float)
dFr=np.array([md(*q) for q in((179,1002),(185,1060),(195,1102),(222,1152),(281,1231),(343,1268))],float); dBot=np.array([md(*q) for q in((577,1220),(860,1120),(1110,1029),(1360,923),(1530,848))],float)
def un(x): return {c:x[7*i:7*i+7] for i,c in enumerate('abcd')},x[28:].reshape(-1,3)
def res(x):
    c,X=un(x); r=[cv(c['a'],fr,top),cv(c['a'],bot,rgt),cv(c['b'],botE,bB,CC['b']),cv(c['b'],rear,rB,CC['b']),cv(c['c'],botE,cBot,CC['c']),cv(c['c'],rear,cRear,CC['c']),cv(c['d'],frontE,dFr),cv(c['d'],botE,dBot),
      (pj(c['a'],np.array([(773,825,300),(776,1847,300)]))-np.array([(1353,293),(1149,1557)])*K).ravel()]
    for n in 'abcd': r.append((pj(c[n],X[O[n][0]],CC[n])-O[n][1]).ravel())
    r+=[((X-X0)/SG*2).ravel(),[(c['a'][6]-1540)/60,(c['b'][6]-c['c'][6])/60,(c['b'][6]-1800)/200,(c['d'][6]-1540)/60]]
    return np.concatenate(r)
def axis(s,t):   # start pose of the whole-door photo from its points
    ix=[i for i in O['d'][0] if N[i] in('cf','slot_f','slot_r','foot_f','foot_m','foot_r','n1','n3')]; u=np.array([D[N[i]][4] for i in ix],float); best=None
    import cv2
    ok,rv,tv=cv2.solvePnP(X0[ix]-[740,1385,560],u,np.array([[1540,0,768],[0,1540,1024],[0,0,1.]]),None,flags=cv2.SOLVEPNP_SQPNP); return np.r_[rv.ravel(),tv.ravel(),1540]
z=np.load('cams.npz'); d0=axis(0,0); print('start d',d0.round(2),np.hypot(*(pj(d0,X0[O['d'][0]])-O['d'][1]).T).round())
import cv2
ix,u=O['c']; ok,rv,tv=cv2.solvePnP(X0[ix]-[740,1385,560],u,np.array([[1800,0,1024],[0,1800,682.5],[0,0,1.]]),None,flags=cv2.SOLVEPNP_SQPNP); c0=np.r_[rv.ravel(),tv.ravel(),1800]; print('start c',np.hypot(*(pj(c0,X0[ix],CC['c'])-u).T).round())
s=least_squares(res,np.r_[z['a'],z['b'],c0,d0,X0.ravel()],x_scale=np.r_[([.05]*3+[50]*4)*4,np.full(X0.size,20.)],loss='soft_l1',f_scale=4,max_nfev=300)
c,X=un(s.x); print('cost',round(s.cost,1),'f',[round(c[n][6]) for n in 'abcd'],'cams',{n:(-R.from_rotvec(c[n][:3]).inv().apply(c[n][3:6])+[740,1385,560]).round().tolist() for n in c})
sd=np.sqrt(np.diag(np.linalg.pinv(s.jac.T@s.jac)))[28:].reshape(-1,3)
e={n:dict(zip(O[n][0],np.hypot(*(pj(c[n],X[O[n][0]],CC[n])-O[n][1]).T).round(1))) for n in 'abcd'}
for i,n in enumerate(N): print(f'{n:7}',X[i].round(),'sd',sd[i].round(1),{k:float(e[k][i]) for k in e if i in e[k]})
print('edges',{k:v.round(1).tolist() for k,v in dict(a1=cv(c['a'],fr,top),a2=cv(c['a'],bot,rgt),bb=cv(c['b'],botE,bB,CC['b']),br=cv(c['b'],rear,rB,CC['b']),cb=cv(c['c'],botE,cBot,CC['c']),cr=cv(c['c'],rear,cRear,CC['c']),df=cv(c['d'],frontE,dFr),db=cv(c['d'],botE,dBot)).items()})
if len(sys.argv)<2: np.savez('cams4.npz',**c,X=X,N=N)
