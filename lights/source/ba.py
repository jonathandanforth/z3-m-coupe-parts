import numpy as np,json,sys; sys.path.insert(0,'work/w')
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as R
from cam import res
from lib import outline,HL
import warnings; warnings.filterwarnings('ignore')
L0=outline('headlamp'); E=np.asarray(L0.exterior.coords); E3=res(np.c_[E[:,0],HL.y(E[:,0],E[:,1]),E[:,1]],160)
C=(800,602)
edge={'22':[(122,755),(340,777),(590,782),(840,775),(1090,757),(1257,719),(1390,673),(1457,615),(1507,515),(1544,398),(1552,340),(1340,373),(1173,398),(1007,419),(798,433),(590,433),(448,440),(365,469),(290,519),(240,582),(190,648),(122,755)],
'27':[(90,696),(423,712),(673,717),(923,707),(1090,687),(1257,650),(1348,604),(1390,525),(1423,417),(1465,295),(1340,300),(1173,329),(1048,350),(923,362),(798,373),(673,379),(490,387),(398,392),(332,421),(257,462),(198,525),(140,608),(90,696)],
'18':[(162,863),(332,858),(563,842),(794,809),(986,773),(1102,750),(1217,692),(1294,631),(1355,542),(1402,446),(1432,350),(1332,381),(1217,427),(1063,500),(909,546),(755,577),(602,600),(448,623),(355,646),(294,685),(217,769),(162,863)]}
low={'33':[(1370,891),(1200,884),(1000,869),(800,844),(600,794),(500,755),(400,701),(364,659),(346,587),(325,544)],
'23':[(1550,491),(1354,565),(1093,657),(833,739),(659,783),(485,798),(380,787),(311,757),(207,665)]}
pts={'BI':dict(z22=(665,219),z27=(580,219),z18=(536,358),z21=(1146,711),z31=(1157,621)),
'BO':dict(z22=(1207,202),z27=(1098,179),z18=(1088,250),z21=(657,754),z31=(631,687)),
'AI':dict(z22=(915,166),z18=(808,188),z21=(891,984),z31=(897,924)),
'AO':dict(z18=(1138,200),z21=(550,918),z31=(514,859)),
'KI':dict(z33=(816,334),z23=(585,157),z21=(873,1015),z31=(872,968)),
'KO':dict(z33=(555,355),z21=(536,957),z31=(504,900)),
'GE':dict(z18=(1075,200),z21=(604,921),z31=(578,861)),
'VI':dict(z22=(952,232),z18=(840,292),z21=(868,832),z31=(865,769)),
'TS':dict(z21=(414,886),z31=(367,843),z18=(1286,250),z33=(429,372),z23=(228,416)),
'TI':dict(z22=(740,327),z27=(636,307),z18=(627,475),z21=(1053,646),z31=(1060,569)),
'TO':dict(z22=(1365,307),z27=(1233,271),z18=(1217,354),z21=(557,700),z31=(523,637)),
'B1':dict(z33=(1136,651),z23=(1102,339)),'B2':dict(z33=(771,594),z23=(643,491)),'B3':dict(z33=(382,534),z23=(215,622)),
'TB':dict(z33=(1275,648),z23=(1283,252)),'TW':dict(z33=(464,449)),
'FB':dict(z33=(1353,719),z23=(1437,287),z21=(1371,756),z31=(1402,700)),
'TIP':dict(z33=(1370,891),z23=(1550,491),z21=(1368,621),z31=(1394,569),z22=(122,755),z27=(90,696),z18=(162,863)),
'RO':dict(z22=(1552,258),z27=(1465,230),z18=(1448,205),z21=(265,895),z31=(200,865)),
'BH':dict(z21=(1086,893),z31=(1106,858),z33=(985,462)),'BL':dict(z31=(743,873),z21=(771,905))}
V=['22','27','18','21','31','33','23']
tip=E3[np.argmin(E3[:,0]+E3[:,2]*1.)]; P0=E3.mean(0)
init={'22':((0,-2.2,1.2),1.0),'27':((0,-2.,.7),1.0),'18':((0,-1.6,1.7),1.0),'21':((.0,1.0,1.6),1.),'31':((0,1.0,1.7),1.),'33':((.0,-1.,-2.),1.),'23':((0,-1.,-2.),1.)}
ups={'22':(0,0,1),'27':(0,0,1),'18':(0,0,1),'21':(0,-.8,.6),'31':(0,-.8,.6),'33':(0,1,0.3),'23':(-.3,1,.3)}
def look(d,up,dist=850.):
    d=np.array(d,float); d/=np.linalg.norm(d); z=-d; x=np.cross(z,np.array(up,float)); x/=np.linalg.norm(x); y=np.cross(z,x); M=np.stack([x,y,z]); return np.r_[1.2,R.from_matrix(M).as_rotvec(),-M@(P0+d*dist)]
def proj(p,P):
    Q=R.from_rotvec(p[1:4]).apply(np.atleast_2d(P))+p[4:7]; return np.c_[p[0]*1000*Q[:,0]/Q[:,2]+C[0],p[0]*1000*Q[:,1]/Q[:,2]+C[1]]
names=[n for n in pts if n!='TIP']; nv=len(V)
from scipy.spatial import cKDTree
KE={v:cKDTree(res(edge[v],500)) for v in edge}; KL={v:res(low[v],24) for v in low}
F0=np.concatenate([look(*[init[v][0],ups[v]]) for v in V]); X0=np.tile(P0+[0,60,20],(len(names),1)).ravel()
g={'BI':(400,-540,660),'BO':(570,-480,660),'AI':(480,-430,620),'AO':(600,-400,620),'KI':(480,-410,600),'KO':(600,-390,600),'GE':(580,-400,630),'VI':(490,-470,620),'TS':(650,-400,580),'TI':(420,-560,620),'TO':(630,-480,620),'B1':(360,-560,520),'B2':(480,-540,520),'B3':(640,-480,520),'TB':(320,-560,520),'TW':(610,-460,520),'FB':(290,-560,515),'RO':(725,-400,610),'BH':(390,-440,575),'BL':(520,-420,575)}
X0=np.array([g[n] for n in names],float).ravel()
def err(q,stage):
    cam=q[:7*nv].reshape(nv,7); X=dict(zip(names,q[7*nv:].reshape(-1,3))); X['TIP']=tip; e=[]
    for i,v in enumerate(V):
        p=cam[i]; e.append([(p[0]-1.2)*120])
        for n,o in pts.items():
            if 'z'+v in o: e.append((proj(p,X[n])[0]-o['z'+v])*(1 if n!='TIP' else 1.5)/6)
        if v in edge: d,_=KE[v].query(proj(p,E3)); e.append(d[::2]/5)
        if v in low:
            q3=proj(p,E3); d,_=cKDTree(q3).query(KL[v]); e.append(d/4)
    for n in names: e.append((X[n]-np.array(g[n]))/ (60. if stage else 25.))
    return np.concatenate(e)
import os
if os.path.exists('work/w/ba_seed.npy'): q=np.load('work/w/ba_seed.npy')
else:
    q=np.r_[F0,X0]; r=least_squares(err,q,loss='soft_l1',args=(0,),x_scale=np.r_[np.tile([.2,.1,.1,.1,50,50,100],nv),np.full(len(X0),20.)],max_nfev=60); q=r.x
def one(i,v,XX):
    ks=[n for n in pts if 'z'+v in pts[n] and n!='TIP']; P=np.array([XX[n] for n in ks]+[tip]); Z=np.array([pts[n]['z'+v] for n in ks+['TIP']],float); best=None
    for dx in (-.9,-.5,-.1,.3,.7):
        for dz in (.2,.6,1.1,1.8):
            p0=look((dx,-1.6,dz),(0,0,1),700)
            def e(p,full=1):
                w=[(proj(p,P)-Z).ravel()/8,[(p[0]-1.2)*100]]
                if full: w.append(KE[v].query(proj(p,E3))[0][::2]/5)
                return np.concatenate(w)
            r=least_squares(e,p0,args=(0,),loss='soft_l1',x_scale=[.2,.1,.1,.1,50,50,100],max_nfev=60); r=least_squares(e,r.x,loss='soft_l1',x_scale=[.2,.1,.1,.1,50,50,100],max_nfev=60)
            if best is None or r.cost<best.cost: best=r
    print(v,best.cost); return best.x
XX=dict(zip(names,q[7*nv:].reshape(-1,3)))
for i,v in enumerate(V):
    if v in edge: q[7*i:7*i+7]=one(i,v,XX)
r=least_squares(err,q,loss='soft_l1',args=(1,),x_scale=np.r_[np.tile([.2,.1,.1,.1,50,50,100],nv),np.full(len(X0),20.)],max_nfev=60); q=r.x; print('cost',r.cost); np.save('work/w/ba_seed.npy',q)
cam=q[:7*nv].reshape(nv,7); X=dict(zip(names,q[7*nv:].reshape(-1,3))); X['TIP']=tip
for i,v in enumerate(V):
    p=cam[i]; o=[]; 
    for n,t in pts.items():
        if 'z'+v in t: o.append(f"{n}:{np.linalg.norm(proj(p,X[n])[0]-t['z'+v]):.0f}")
    s=''
    if v in edge: s=f"edge {np.sqrt((KE[v].query(proj(p,E3))[0]**2).mean()):.1f}"
    if v in low: s=f"low {np.sqrt((cKDTree(proj(p,E3)).query(KL[v])[0]**2).mean()):.1f}"
    print(v,'f',p[0].round(3),'cam',(-R.from_rotvec(p[1:4]).as_matrix().T@p[4:7]).round(),s,*o)
for n in names: print(n,X[n].round(1))
np.savez('work/w/ba.npz',cam=cam,V=V,names=list(X),X=np.array(list(X.values())))
