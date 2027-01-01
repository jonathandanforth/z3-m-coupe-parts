import json,sys,time
from scipy.interpolate import CubicSpline
import skin as SK
from ba import *
S0=SK.S
E=json.load(open('edges.json')); E={k:np.array(e) for k,e in E.items()}
E['T_2']=np.array([(325,1035),(335,1027),(350,1018),(375,1008),(400,1003),(500,983),(600,965),(700,949),(800,931),(900,916),(1000,900),(1100,881),(1200,868),(1300,855),(1400,841),(1500,828),(1600,815),(1700,800),(1795,786)],float)
E['F_2']=np.vstack([[(322,1054),(325,1077),(335,1095),(350,1114)],E['F_2'][E['F_2'][:,0]>395]]); g2.pop('TR',None)
E['T_r']=E['T_r'][(E['T_r'][:,0]<1600)&(E['T_r'][:,0]>720)]; E['L_2']=E['L_2'][E['L_2'][:,0]<1880]
E['G1_1']=np.array([(667,417),(690,465),(725,520),(772,555)],float); E['G1_2']=np.array([(760,983),(767,1000),(787,1030),(805,1048)],float)
E['G2_1']=np.array([(1034,422),(1045,465),(1070,505),(1117,540)],float); E['G2_2']=np.array([(991,950),(1000,972),(1020,993),(1037,1010)],float)
E['G3_1']=np.array([(1417,462),(1430,490),(1455,520),(1485,555)],float); E['G3_2']=np.array([(1225,935),(1240,955),(1260,974),(1277,981)],float)
E['CT_1']=np.array([(415,396),(500,384),(680,382),(1000,386),(1200,388),(1500,389),(1800,390),(2030,397)],float); E['CT_2']=np.array([(600,988),(700,967),(800,949),(900,931),(1000,914),(1060,909),(1200,886.5),(1350,863.5),(1500,837)],float)
E['CT_r']=np.array([(900,655),(1080,640),(1250,611),(1350,601),(1550,593.6)],float)
E['CL_1']=np.array([(515,640),(535,662),(560,690),(590,715),(2000,786),(2250,786),(2480,787)],float); E['CL_2']=np.array([(687,1135),(742,1181),(792,1195),(842,1197.5),(900,1191),(1000,1170),(1120,1149.6),(1200,1141),(1350,1114.5),(1500,1073.6),(1650,1051),(1833,1030)],float)
E['CL_r']=np.array([(520,891),(650,873),(850,840),(1000,825),(1060,820),(1250,792),(1350,776),(1450,758),(1500,738)],float)
def th(e,n): return e[np.linspace(0,len(e)-1,min(n,len(e))).astype(int)]
E={k:th(e,45) for k,e in E.items()}
E.pop('CT_2'); E.pop('CT_r')
SIG={'1':1.5,'2':1.8,'r':3.}
# outline knots in the car's side view (y rear, z up)
NT=np.array([(812,706),(740,707.5),(660,708),(580,707.5),(500,706.5),(430,705),(380,703),(345,699),(322,690),(311,677),(311,663),(322,646),(345,620),(370,603)],float)   # D round the nose to B
NL=np.array([(370,603),(480,604),(600,606),(720,608),(816,609)],float); NR=np.array([(816,609),(819,632),(819,657),(817,682),(812,706)],float)
def nrm(P): g=np.gradient(P,axis=0); g/=np.linalg.norm(g,axis=1)[:,None]; return np.c_[-g[:,1],g[:,0]]
def crv(P,n): d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; return CubicSpline(d,P)(np.linspace(0,d[-1],n))
PU0=np.array([(403.7,658.5,-1),(393,668,-3),(388,680,-3),(394,688,-3),(412,690.5,-3),(446,690,-3),(516,688,-3),(570,686,-3),(610,682,-3),(645,675,-2.5),(668,667,-2),(680,660,-2)],float)
PL0=np.array([(412,644,0),(420,636,-3),(432,627,-4),(450,620,-5),(475,617,-5),(510,618,-5),(560,620.5,-5),(610,624,-4),(650,630,-3),(672,637,-2),(681,644,-2)],float)
PTS=['bf','br','u1o','u1i','u2o','u2i','u3o','u3i','l1i','l2i','l3i','l3o','l1o','l2o','TL','BL','TR','BR']
P3=dict(); z0=np.load('ba.npy'); q0=np.load('simi.npy'); Pw,f2,a2,b2=unpack(z0); Rs=cv2.Rodrigues(q0[:3])[0]; sc=np.exp(q0[6])
_th=-.0171; _Rx=cv2.Rodrigues(np.array([_th,0,0]))[0]; _c=np.array([0,800.,657.]); q0=q0.copy(); _t=_Rx@(q0[3:6]*100-_c)+_c+np.array([0,0,2.]); Rs=_Rx@Rs; q0[3:6]=_t/100
tocar=lambda P:sc*P@Rs.T+q0[3:6]*100; Pc=tocar(Pw)
# cameras in the car frame: X_table=(Rs.T (Xc - t))/sc ; camera y = R x + t ; scale free
def comp(R,t): Rn=R@Rs.T; return np.r_[cv2.Rodrigues(Rn)[0].ravel(),(sc*t-Rn@(q0[3:6]*100))/100]
C1=comp(R1,t1); C2=comp(cv2.Rodrigues(a2[:3])[0],a2[3:]*100)
Mc=Rs@MIR@Rs.T; n_=Rs@np.array([0,0,1.]); tr=lambda R,t:None
# the right gill: mirrored left gill, x -> -x in the car frame: MIR-points = G X + h for a rigid G
MX=np.diag([-1.,1,1]); G=MIR@Rs.T@MX; h=-MIR@Rs.T@(q0[3:6]*100)/sc   # table-mirrored = G (MX Xc)/sc + h
Rb=cv2.Rodrigues(b2[:3])[0]; C3=np.r_[cv2.Rodrigues(Rb@G)[0].ravel(),(sc*(Rb@h+b2[3:]*100))/100]
FG=dict(G1=np.array([(446,686,790),(450,676,792),(458,666,794),(468,660,797)],float),G2=np.array([(516,685,792),(520,676,794),(526,667,797),(538,661,800)],float),G3=np.array([(589,681,796),(593,675,798),(600,668,800),(608,661,803)],float))
FG=dict(G1=np.array([(437,691,782),(440,682,780.5),(444,674,780.5),(450,666,782)],float),G2=np.array([(510,690,786.5),(512.6,681,788),(517,674,789.5),(526,666,790)],float),G3=np.array([(586.7,683,793.),(590,676.5,793.2),(595,671,792.5),(600,665,793)],float))
import os
if os.path.exists('knots.npz'): _k=np.load('knots.npz'); NT,NL,NR,PU0,PL0=[_k[a] for a in('NT','NL','NR','PU0','PL0')]; C1,C2,C3=_k['C1'],_k['C2'],_k['C3']; PTinit=_k['pt']; FGinit=_k['fg']
else: PTinit=np.array([Pc[ix[k]] for k in PTS]).ravel(); FGinit=np.concatenate([FG[k].ravel() for k in('G1','G2','G3')])
NT=np.array([(815.4,705.5),(740,706.5),(660,707),(580,706.8),(500,706.3),(430,705.5),(375,704.5),(340,702),(318,697),(308,690),(307,683),(313,672),(325,655),(343,634),(366.2,611.9)],float)
NL=np.array([(366.2,611.9),(480,611),(600,610.5),(720,610.5),(808.5,610.6)],float); NR=np.array([(808.5,610.6),(811,632),(813,657),(814.5,682),(815.4,705.5)],float)
_I=np.load('project/w/n10/init.npz'); C1,C2,C3=_I['c1'],_I['c2'],_I['c3']
CT0=np.array([(399,694,0),(420,698,0),(460,698.5,0),(530,698,0),(600,697.5,0),(680,697,0),(720,695,0)],float); CL0=np.array([(412,646,0),(422,637,0),(437,627,0),(455,622,0),(480,621,0),(540,622,0),(610,623,0),(680,621,0),(740,620,0),(800,620,0)],float)
blocks=[('k2',np.zeros(1)),('cn',np.zeros(6)),('ct',np.zeros(14)),('cl',np.zeros(20)),('c1',C1),('c2',C2),('c3',C3),('f2',np.array([_I['f2']])),('nt',np.zeros(len(NT))),('nl',np.zeros(3)),('nr',np.zeros(3)),('sk',np.zeros(15)),('pu',PU0[:,1:].copy().ravel()),('puy',PU0[:6,0].copy()),('pl',PL0[:,1:].copy().ravel()),('ply',PL0[:5,0].copy()),('pt',PTinit),('fg',FGinit)]
SL={}; o=0
for k,b in blocks: SL[k]=slice(o,o+b.size); o+=b.size
Z0=np.concatenate([b for _,b in blocks])
if os.path.exists('knots.npz'): Z0[SL['sk']]=_k['sk']; Z0[SL['f2']]=_k['f2']
def dsk(y,z,c): u=(np.asarray(y)-565)/250; w=(np.asarray(z)-657)/50; return sum(c[5*i+j]*u**i*w**j for i in range(3) for j in range(5))
def model(z):
    g=lambda k:z[SL[k]]; c=g('sk'); S=lambda y,zz:S0(y,zz)+dsk(y,zz,c)
    cn=g('cn').reshape(3,2); T=NT+nrm(NT)*(g('nt')*np.r_[0,np.ones(len(NT)-2),0])[:,None]; T[0]+=cn[0]; T[-1]+=cn[2]; L=NL.copy(); L[0]=T[-1]; L[1:4,1]+=g('nl'); R=NR.copy(); R[-1]=T[0]; R[0]+=cn[1]; R[1:4,0]+=g('nr')[[0,1,2]]; L[-1]=R[0]
    o=dict(); 
    lift=lambda q,d=0:np.c_[S(q[:,0],q[:,1])+d,q]
    o['TF']=lift(crv(T,160)); o['L']=lift(crv(L,60)); o['R']=lift(crv(R,30))
    pu=PU0.copy(); pu[:,1:]=g('pu').reshape(-1,2); pu[:6,0]=g('puy'); pl=PL0.copy(); pl[:,1:]=g('pl').reshape(-1,2); pl[:5,0]=g('ply')
    for k,p in(('PU',pu),('PL',pl)): q=crv(p,90); o[k]=lift(q[:,:2],q[:,2])
    ct,cl=CT0.copy(),CL0.copy(); ct[:,1:]+=g('ct').reshape(-1,2); cl[:,2]+=g('cl')[10:]; cn=nrm(CL0[:,:2]); cl[:,:2]+=cn*g('cl')[:10,None]
    for k,p in(('CT',ct),('CL',cl)): q=crv(p,80); o[k]=lift(q[:,:2],q[:,2])
    F=g('fg').reshape(3,4,3); o['_c']=(ct,cl)
    for i in range(3): q=crv(F[i],25); o[f'G{i+1}']=q[:,[2,0,1]]
    P=g('pt').reshape(-1,3); return o,P,S,(T,L,R,pu,pl)
def views(z):
    f=z[SL['f2']][0]*1000; c=np.array([W2/2,H2/2]); q=lambda k:z[SL[k]]
    return {'1':lambda X:cam(F1,q('c1')[:3],q('c1')[3:]*100,X,np.array([W/2,H/2]),K1),'2':lambda X:cam(f,q('c2')[:3],q('c2')[3:]*100,X,c,q('k2')[0]),'r':lambda X:cam(f,q('c3')[:3],q('c3')[3:]*100,X@MX,c,q('k2')[0])}
def dist(obs,pl): # signed distance of seen points to a projected polyline
    a,b=pl[:-1],pl[1:]; d=b-a; L=(d**2).sum(1); t=np.clip(((obs[:,None]-a)*d).sum(2)/L,0,1); q=a+t[...,None]*d; e=obs[:,None]-q; D=(e**2).sum(2); j=D.argmin(1); i=np.arange(len(obs)); w=e[i,j]; n=np.c_[-d[j,1],d[j,0]]/np.sqrt(L[j])[:,None]; s=(w*n).sum(1); m=np.sqrt(D[i,j]); return np.where(s<0,-1,1)*m
CU={'T':'TF','F':'TF','L':'L','R':'R','PU':'PU','PL':'PL','PL1':'PL','PL2':'PL','CT':'CT','CL':'CL','G1':'G1','G2':'G2','G3':'G3'}
OB={'1':g1,'2':g2,'r':g2r}; WT={'1':1.5,'2':2.,'r':4.}
def resid(z,full=0):
    o,P,S,kn=model(z); V=views(z); r=[]; rep={}
    for k,e in E.items():
        c,v=k.split('_'); d=dist(e,V[v](o[CU[c]])); rep[k]=d; r.append(d/SIG[v]*(.5 if c[0] in 'GC' else .7))
    for v,ob in OB.items():
        ks=[i for i,k in enumerate(PTS) if k in ob]; d=V[v](P[ks])-np.array([ob[PTS[i]] for i in ks],float); rep['pt_'+v]=d; r.append((d/WT[v]).ravel()); rep['pn_'+v]=[PTS[i] for i in ks]
    from_=lambda q,c_:np.sqrt(((q-c_)**2).sum(1)+1e-9).min()
    for a,l,d0 in(('u1o','PU',1.2),('u2o','PU',1.2),('u3o','PU',1.2),('l1o','PL',.8),('l2o','PL',.8),('l3o','PL',.8)): q_=P[PTS.index(a)]; c_=o[l]; i_=((c_[:,1:]-q_[1:])**2).sum(1).argmin(); e_=q_-c_[i_]; r.append(np.r_[(e_[0]-d0)/1.,e_[1:]/2.])
    at=lambda a,y:np.interp(y,a[:,1],a[:,0]); ys_=np.array([470,520,570,620.]); pu_=o['PU'][o['PU'][:,1].argmin():]; r.append((at(o['CT'],ys_)-at(pu_,ys_)-3.)/1.5); cl_=o['CL'][o['CL'][:,1].argmin():]; pl_=o['PL']; r.append((at(cl_,ys_)-at(pl_,ys_)-2.5)/1.5)
    c=z[SL['sk']]; r.append(c/np.repeat([12.,10.,6.],5)); g=lambda k:z[SL[k]]
    r.append(np.diff(g('nt')[1:-1],2)/2.); r.append(g('nt')/15); r.append(g('k2')/.05); r.append(g('cn')/8)
    for k in('nl','nr'): r.append(np.diff(g(k),2)/3.)
    pu,pl=kn[3],kn[4]
    for p,p0 in((pu,PU0),(pl,PL0)): r.append(np.diff(p[:,2],2)/1.5); r.append(np.diff((p-p0)[:,0])/4); r.append((p[:,2]+2)/6)
    # badge lies on the skin in a shallow pocket, its plate about flush to 2 mm proud; bar tips on the skin
    for k,d,s in(('TL',1.,1.),('BL',1.,1.),('TR',1.,1.),('BR',1.,1.),('bf',2.5,1.5),('br',2.5,1.5)): p=P[PTS.index(k)]; r.append([(p[0]-S(p[1],p[2])-d)/s])
    F=g('fg').reshape(3,4,3); r.append((np.diff(F,2,axis=1)/6).ravel()); r.append(((F-np.array([FG[k] for k in('G1','G2','G3')]))[:,:,0]/8).ravel())
    # place along the car: rear edge and top edge as in the car model
    D,C=kn[0][0],kn[2][0]; 
    A=kn[0]; y0=A[:,0].min(); mid=lambda y:(np.interp(y,A[7::-1,0],A[7::-1,1])+np.interp(y,kn[1][:,0],kn[1][:,1]))/2
    r.append(carres(o,P,kn,rep))
    a=g('ct').reshape(-1,2); b=g('cl'); r+= [np.diff(a[:,0],2)/1.,np.diff(a[:,1],2)/1.,a[:,1]/.5,np.diff(b[:10],2)/1.,np.diff(b[10:],2)/1.,b[10:]/2.5]
    hg=headgap(z,S); r.append([(z[SL['f2']][0]-1.466)/.1])
    tf=o['TF'][104::2]; r.append(dist(V['1'](o['TF'][104:142:2]),CH1)/2.); r.append(dist(V['2'](tf),CH2)/3.)
    r.append((z[SL['c1']][:3]-C1[:3])/.6)
    r=np.concatenate([np.ravel(a) for a in r]); return (r,rep,o,P,S,kn) if full else r
from ruler import rpose
_q,_=rpose(F1,K1,0,0); Rr=cv2.Rodrigues(_q[:3])[0]; Tr=_q[3:]*100
def rulergap(z,S,ss,ww):
    c=z[SL['c1']]; R=cv2.Rodrigues(c[:3])[0]; t=c[3:]*100; n=R.T@Rr[:,2]; a,b=np.meshgrid(ss,ww,indexing='ij'); P=(np.c_[a.ravel(),b.ravel(),0*a.ravel()]@Rr.T+Tr-t)@R
    for _ in range(3): g=(P[:,0]-S(P[:,1],P[:,2])); P=P-np.outer(g*abs(n[0])*.0,n) # first order is enough
    return (g*abs(n[0])).reshape(a.shape)
def headgap(z,S): return rulergap(z,S,np.linspace(-18,0,4),np.linspace(40,85,16)).ravel()
def report(z):
    r,rep,o,P,S,kn=resid(z,1); print('cost',round((r**2).sum()/2,1),'f2',round(z[SL['f2']][0]*1000))
    print({k:(round(float(np.sqrt((d**2).mean())),2),round(float(np.abs(d).max()),1)) for k,d in rep.items() if k[:2] not in('pn',)})
    return rep,o,P,S,kn
import pickle
CB=pickle.load(open('m-coupe-master/work-paused-2026-12-30/data-2027-01-01/camb.pkl','rb'))
CAR={'2670':dict(D=(1610,210),C=(1693,632),nose=151,B=(412,668),bf=(420,456),br=(1645,447),u1o=(592,290),u1i=(722,408),u2o=(805,292),u2i=(915,405),u3o=(1018,318),u3i=(1108,410),l1i=(757,482),l1o=(808,580),l2i=(955,480),l2o=(1000,565),l3i=(1150,487),l3o=(1205,540),TL=(1497,303),TR=(1612,300),BR=(1623,381),BL=(1488,380)),
'2680':dict(D=(1690,172),C=(1724,507),nose=136,B=(362,532),bf=(368,366),br=(1680,355),u1o=(573,237),u1i=(683,328),u2o=(795,240),u2i=(895,326),u3o=(1025,257),u3i=(1103,327),l1i=(718,396),l1o=(770,463),l2i=(935,397),l2o=(977,447),l3i=(1146,392),l3o=(1188,424),TL=(1537,242),TR=(1667,242),BR=(1668,306),BL=(1517,309)),
'2740':dict(D=(1640,405),C=(1465,985),bf=(350,565),br=(1470,712),u1o=(598,388),u1i=(603,543),u2o=(773,415),u2i=(788,565),u3o=(970,475),u3i=(985,595),l1o=(643,775),l2o=(825,778),l3o=(1005,772),TL=(1390,508),TR=(1525,512),BR=(1505,620),BL=(1345,608)),
'2840':dict(D=(262,282),C=(418,815),nose=1650,B=(1593,878),bf=(1570,610),br=(418,570),u1o=(1325,418),u1i=(1313,545),u2o=(1145,405),u2i=(1130,542),u3o=(937,430),u3i=(925,543),l1i=(1290,655),l1o=(1262,755),l2i=(1100,650),l2o=(1077,728),l3i=(905,643),l3o=(885,707)),
'2879':dict(D=(163,165),C=(190,463),nose=1771,B=(1597,478),bf=(1582,325),br=(224,325),u1o=(1350,216),u1i=(1268,293),u2o=(1122,220),u2i=(1055,293),u3o=(885,238),u3i=(828,295),l1i=(1222,352),l1o=(1180,412),l2i=(1003,352),l2o=(968,403),l3i=(782,352),l3o=(748,388)),
'2891':dict(D=(106,126),C=(130,450),nose=1837,B=(1636,422),bf=(1628,262),br=(162,303),u1o=(1385,148),u1i=(1283,241),u2o=(1137,157),u2i=(1047,245),u3o=(880,184),u3i=(806,254),l1i=(1240,303),l1o=(1188,374),l2i=(1003,309),l2o=(960,370),l3i=(765,313),l3o=(725,356))}
CR={k:np.load(f'project/w/n10/ck{k}.npy') for k in CAR}
def prj(c,X):
    p=c['p']; R=cv2.Rodrigues(p[:3])[0]; q=(X-p[3:6])@R.T; return q[:,:2]/q[:,2:]*p[6]+p[7:9]
SGM=float(os.environ.get('SGM','1.'))
_J=json.load(open('edges.json')); CH1=np.vstack([np.array(_J['T_1']),np.array(_J['F_1'])]); CH2=np.vstack([E['T_2'][np.argsort(E['T_2'][:,0])[::-1]],E['F_2'][np.argsort(E['F_2'][:,1])]])
def carres(o,P,kn,rep):
    r=[]
    for k,ob in CAR.items():
        a=CR[k]; M=np.array([a[3],1,1.]); c=CB[k]; Sx={'D':o['TF'][0],'C':o['R'][0],'B':o['TF'][-1]}
        ks=[q for q in ob if q!='nose']; X=np.array([Sx[q] if q in Sx else P[PTS.index(q)] for q in ks]); e=prj(c,X*M)-(np.array([ob[q] for q in ks],float)/a[2]+a[:2]); w=np.array([1. if q in Sx else 1.2 for q in ks])[:,None]; rep['car_'+k]=e; rep['pn_car_'+k]=ks; r.append((e/w/SGM).ravel())
        if 'nose' in ob: u=prj(c,o['TF']*M)[:,0]; v=u.min() if ob['nose']<900 else u.max(); d=v-(ob['nose']/a[2]+a[0]); rep['pn_nose'+k]=d; r.append([d/.6/SGM])
    return np.concatenate([np.ravel(a) for a in r])
if __name__=='__main__':
    t0=time.time(); z=np.load(sys.argv[1]) if len(sys.argv)>1 else Z0; report(z)
    s=least_squares(resid,z,loss='soft_l1',x_scale='jac',max_nfev=int(sys.argv[2]) if len(sys.argv)>2 else 25); np.save('gs.npy',s.x); print(s.nfev,s.status,round(time.time()-t0)); rep,o,P,S,kn=report(s.x)
    print('skin corr',s.x[SL['sk']].round(1)); print('T',kn[0].round(1).tolist()); print('L',kn[1].round(1).tolist()); print('R',kn[2].round(1).tolist()); print('PU',kn[3].round(1).tolist()); print('PL',kn[4].round(1).tolist())
    for k,p in zip(PTS,P): print(k,p.round(1),'above skin',round(float(p[0]-S(p[1],p[2])),1))
