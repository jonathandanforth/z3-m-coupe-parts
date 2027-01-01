"""One solve for the right rear corner: photos 0941, 0948 (tied to the car) with 0949, 0950, 0951, 0954 (kit, plate, bracket)."""
import numpy as np, json, cv2, sys
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as Ro
import c41, mc
from place import KIT_CAR
k=2576/1400
src=open('project/w/ph/ba2.py').read(); g={}; exec(src[src.index('P={'):src.index("P={k:v")],g); P0=g['P']
OB={n:{v:np.array(xy)*k for v,xy in d.items()} for n,d in P0.items() if n not in('fl','railc','cBL','cBR','cTL','cTR')}
OB['LTL'][49]=np.array([1419,765.]); OB['LTR'][49]=np.array([1793,805.]); OB['LTL'][50]=np.array([877,550.]); OB['LTR'][50]=np.array([1376,562.])
OB['LBL']={49:(1377,1192),50:(858,1338)}; OB['LBR']={49:(1735,1229),50:(1342,1203)}; OB['fk']={49:(1184,943),50:(442,982),54:(732,2325)}
OB['stem']={49:(1958,487),50:(1383,155),51:(1195,203)}          # stud end on the rear panel
OB['wT']={50:(1510,355),51:(1402,368),49:(2012,650)}; OB['wB']={50:(1607,588),51:(1560,583),49:(2022,845)} # window in the rear panel
OB['ptip']={49:(1992,1288),50:(1735,1262),51:(1824,1112)}         # rear tip of the plate
OB['pin']={49:(1083,1290),48:(498,996)}                          # front inner corner
OB['pout']={49:(1118,1085)}
OB['knobst']={49:(1995,478),50:(1425,160)}
OB={n:{v:np.array(o,float) for v,o in d.items()} for n,d in OB.items() if len(d)>1}
Q={'upper small hole':{49:(2038.5,613),50:(1535.5,304),51:(1409,309),52:(939,360),53:(1743,653)},'lower small hole':{49:(1964,871),50:(1512.5,646),51:(1481,635),52:(940,1247)},
'plug window, top front corner':{49:(2009.5,645),50:(1511,348.5),51:(1399.5,367),52:(888.5,480.7),53:(1714,781.5)},'plug window, top rear corner':{49:(2084,673),50:(1644,353),51:(1550,365.5),52:(1248.6,514),53:(2120,763)},
'plug window, low front corner':{49:(1959.5,814.5),50:(1482,580),51:(1430,581),52:(849.6,1071.5),53:(1748.5,1159)},'plug window, low rear corner':{49:(2025,849.5),50:(1613,592),51:(1569,587.6),52:(1200,1125),53:(2087,1168)},
'round hole behind the window, center':{50:(1766,568),51:(1719,554.5),52:(1591,1078)},'taillight stud, tip':{49:(1941,486),50:(1373.5,155),51:(1189.5,214),53:(1224,529)},'taillight stud, washer middle':{49:(1993.5,495),50:(1427.5,167.5),51:(1238.4,176.3),53:(1314,393)},
'taillight stud, washer tab':{49:(2000,526),50:(1436,214),51:(1262,211.6),52:(644,103)},'blue clip, lower front corner':{50:(1664,195),51:(1568,316),52:(1417,136)},'red stud, tip':{51:(1023.7,524.7),53:(853,1210)}}
OB.update({k_:{v:np.array(o,float) for v,o in d.items()} for k_,d in Q.items()}); [OB.pop(k_) for k_ in('wT','wB','rTL','rTR','rBR','rBL','stud','stem','knobst') if k_ in OB]
SQ_=dict(mA=(-375,3020.1,731.1),mB=(-375.7,3043.7,730.6),mC=(-361.9,3043.2,709.3),mD=(-361.2,3018.6,708.8))
OB['turn hole']={51:np.array([1050.,136]),53:np.array([810.,330])}; OB['tail hole']={51:np.array([957.,472]),53:np.array([685.,1003])}
OB['sill corner']={49:np.array([2092.,90])}; OB['rail joint']={49:np.array([1112.,158])}
OB['ptip'].pop(49,None); OB['bck'].pop(51,None); OB['sBL'].pop(50,None); OB={k_:d for k_,d in OB.items() if d}
AP=[('turn hole',(-576,None,712),(6,1,8)),('tail hole',(-622,None,620),(9,1,10)),('sill corner',(-427,2957,807),(5,5,5)),('rail joint',(-527,2704.4,800),(8,4,10))]
# edge of the plate along the yellow rail: a line in space, points along it in each photo
EL={49:[(1150,1297),(1300,1310),(1500,1328),(1700,1346),(1850,1359)],50:[(1680,1300),(1500,1365),(1350,1418)],51:[(1800,1180),(1740,1290),(1690,1375)],48:[(461,520),(471,655),(484,806),(494,958)]}
N=list(OB); V=[49,50,51,54,52,53]; n0=42
c48=mc.J['0948'] if 'k4' in mc.J['0948'] else dict(json.load(open('cam_draft2.json'))['cameras']['0948'],k4=-.004328507,k6=-.0019075927)
c48=dict(c48,k4=-.004328507,k6=-.0019075927)
def p48(X,w): # small freedom
    q=(np.atleast_2d(X)-np.array(c48['C'])-w[3:6])@np.array(c48['R']).T; q=Ro.from_rotvec(np.radians(w[:3])).apply(q); a,b=q[:,0]/q[:,2],q[:,1]/q[:,2]; r2=a*a+b*b; s=1+c48['k4']*r2**2+c48['k6']*r2**3; return np.c_[a*s*c48['f']+1288,b*s*c48['f']+724.5]
PADS=c41.F.PD; PX=c41.F.PX
def pjf(c,X): q=Ro.from_rotvec(c[:3]).apply(np.atleast_2d(X))+c[3:6]; z=np.maximum(q[:,2],30); cc=(1288,724.5); return q[:,:2]/z[:,None]*np.exp(c[6])+cc
def pj(v,x,X):
    i=V.index(v) if v in V else None
    if v==54: q=pjf(x[7*i:7*i+7],X); return q-[1288,724.5]+[724.5,1288]
    if v in V: return pjf(x[7*i:7*i+7],X)
    if v==41: return c41.P(c41.J0['0941'],x[n0:n0+7],X,False)
    return p48(X,x[n0+7:n0+13])
i41=slice(n0,n0+7); i48=slice(n0+7,n0+13); iE=slice(n0+13,n0+18); iF=slice(n0+18,n0+24); iC=slice(n0+24,n0+35); i46=slice(n0+35,n0+42); iX=n0+42
HO=c41.HO; LB=c41.LB
FH=np.array([(0,39.,266.6),(0,37.8,112.6)]); FL_=np.array([(.3,71.8,277.6),(.3,155.3,277.6),(.3,155.3,251.6),(.3,71.8,251.6)])
def flap(p): # car = R (x,u,w) + t, turned about the lower hole; face looks to +X
    r=Ro.from_rotvec(np.radians(p[:3])); o=np.array([0,38.5,112.6]); return lambda X:r.apply(np.atleast_2d(X)-o)+p[3:6]
CR={41:dict(ibf=(1181,983),ibr=(1275,970),itf=(1197,929),itr=(1258,921),obf=(1154,996),obr=(1298,978)),49:dict(ibf=(732,1086),ibr=(890,1075),itf=(757,992),itr=(862,986),obf=(685,1108),obr=(927,1096)),48:dict(ibf=(389,1247),ibr=(352,1161),itf=(334,1266),itr=(307,1202),obf=(403,1264),obr=(357,1130))}
CL={48:dict(ibf=(2167,1247),ibr=(2200,1158),itf=(2220,1265),itr=(2244,1202),obf=(2158,1268),obr=(2206,1128)),46:dict(ibf=(1772,806),ibr=(1660,778),itf=(1782,759),itr=(1697,739),obf=(1795,821),obr=(1626,780))}
def cup(p,mirror): # car places of the six marks; local y along the wall (+ rearward), z up, lean about y
    X,Y,Z,yaw,lean,roll,a,b,c,zi,zt=p; L={'ibf':(-a,zi),'ibr':(a,zi),'itf':(-b,zt),'itr':(b,zt),'obf':(-c,0),'obr':(c,0)}; r=Ro.from_euler('zyx',np.radians([yaw,lean,roll])); return {n:(r.apply([0,y,z])+[X,Y,Z])*([-1,1,1] if mirror else 1) for n,(y,z) in L.items()}
def p46(X,w): return c41.P(c41.J0['0946'],w,X,False)
F=c41.F
def r46(w):
    r=[]
    for (v,k_),Q in F.E.items():
        if v=='0946': r.append(F.A.dist(p46(c41.M[k_],w),Q)*(.25 if k_==1 else .12))
    r.append((p46(c41.S,w)-F.SQ['0946']).ravel()*.5) if '0946' in F.SQ else None
    for X,Y,q in((252.4,3015.9,(364,1235)),(231.4,3015.9,(316,1352)),(252.4,3075.5,(43,1276))): r.append((p46([X,Y,F.Z0+.033*(Y-F.Y0)],w)[0]-q)*.6)
    return np.concatenate([np.ravel(q) for q in r])
C39=json.load(open('overlay-check/cameras/open-tailgate-draft.json'))['cameras']['0939']
def p39(X,w):
    q=(np.atleast_2d(X)-np.array(C39['C'])-w[3:6])@np.array(C39['R']).T; q=Ro.from_rotvec(np.radians(w[:3])).apply(q); a,b=q[:,0]/q[:,2],q[:,1]/q[:,2]; t=1+C39['k']*(a*a+b*b); F_=C39['f']*(1+w[6]); return np.c_[a*t*F_+C39['cx'],b*t*F_+C39['cy']]
import os as _o; _c=_o.getcwd(); _a=sys.argv; sys.path.insert(0,_c); import ovl; sys.argv=_a; B2={v:(Ro.from_rotvec(ovl.d['r'][i]).as_matrix()@ovl.B.T,ovl.B@(-Ro.from_rotvec(ovl.d['r'][i]).as_matrix().T@ovl.d['t'][i]-ovl.m2.o),float(ovl.d['f'][i]*k)) for i,v in enumerate((49,50,51,54))}
AW=float(sys.argv[1]) if len(sys.argv)>1 else .6
GA=len(sys.argv)>2
def fun(x,rep=False):
    X=x[iX:-15].reshape(-1,3); R={}; w39=x[-15:-8]
    for v in(49,50,51,54,52,53,41,48):
        idx=[i for i,n in enumerate(N) if v in OB[n]]
        if idx: R[v]=((pj(v,x,X[idx])-np.array([OB[N[i]][v] for i in idx]))/2.5).ravel()
    e=x[iE]; A,B=np.array([e[0],2735,e[2]]),np.array([e[1],2960,e[3]])
    for v,Q in EL.items():
        a,b=pj(v,x,[A,B]); t=(b-a)/np.linalg.norm(b-a); q=np.array(Q)-a; R['el%d'%v]=(q[:,0]*t[1]-q[:,1]*t[0])/2.5
    w=x[i41]; rr=c41.r(w,True); R['arm']=np.concatenate([np.ravel(rr[q]) for q in('e1','e2','e3','sq','step')])*AW; R['w41']=np.r_[w[:6]*[.3,.3,.3,.02,.02,.02],np.log(982.5*(1+w[6])/1180.)/.12+max(0.,(972-982.5*(1+w[6]))/6)]
    R['pads']=((p48(PADS,x[i48])-PX)).ravel(); R['w48']=x[i48]*[1,1,1,.2,.2,.2]
    R['foc']=[(x[7*i+6]-np.log(F0))/FS_ for i in range(6)]
    R['ap']=[(X[N.index(n)][j]-c_[j])/s_[j]*1.5 for n,c_,s_ in AP for j in range(3) if c_[j] is not None]
    sm=x[-7:]; RS=Ro.from_euler('zyx',np.radians(sm[:3])); rl=[]
    for i,v in enumerate((49,50,51,54)):
        q=x[7*i:7*i+7]; Ri=Ro.from_rotvec(q[:3]); Ci=-Ri.inv().apply(q[3:6]); Ck=RS.apply(B2[v][1]*np.exp(sm[6]))+sm[3:6]; Rk=Ro.from_matrix(B2[v][0])*RS.inv(); rl+=[*((Ci-Ck)/RC),*(np.degrees((Ri*Rk.inv()).as_rotvec())/RA),(q[6]-np.log(B2[v][2]))/RF]
    R['rel']=np.array(rl)
    lk=np.linalg.norm(X[N.index('LTL')]-X[N.index('LBL')])/151.6; R['floor']=[(X[N.index('LTL')][2]-175.*lk-438.5)/FL]   # the case stands on the trunk floor
    sc=np.exp(x[-8]); R['anch']=np.concatenate([(X[N.index(n)]-np.array(c_))/AN for n,c_ in SQ_.items()]); R['sc']=[x[-8]/.1]
    f0=flap(x[iF]); o_=np.array([0,38.5,112.6]); f=lambda P_:f0((np.atleast_2d(P_)-o_)*sc+o_); R['h41']=(pj(41,x,f(FH))-HO).ravel()/2; R['lab']=(pj(41,x,f(FL_))-LB).ravel()/2; R['knob48']=(pj(48,x,f([[4.5,38.5,112.6]]))[0]-(232,1019))/3
    ft=pj(48,x,f(np.c_[np.full(20,0),np.linspace(60,200,20),np.full(20,33.)])); q=np.array([(372,930),(363,870),(357,806)]); R['h39']=(p39(f(FH[:1]),w39)[0]-(2274,1389))/3; R['t39']=(p39(f([[.3,-3.,318.*1.0+36.7]]),w39)[0]-(2352,1247))*0; R['lab39']=(p39(f(FL_[3:]),w39)[0]-(2313,1434))/4; R['w39']=w39*[3,3,3,.2,.2,.2,80]
    R['foot48']=np.array([(ft[abs(ft-p).sum(1).argmin()]-p)[0] for p in q])/4
    i,j=N.index('ptip'),N.index('pin'); R['plate']=[(X[i][2]-e[3])/3,(X[j][2]-e[2])/3,(X[j][0]-e[0]-.3)/4]; R['sz']=(e[2:4]-460)/15
    c=x[iC]; A_,B_=cup(c,False),cup(c,True)
    for v,D in CR.items(): R['cup r%d'%v]=np.array([(pj(v,x,A_[n])[0]-o)/3 for n,o in D.items()]).ravel()
    R['cup39']=np.concatenate([(p39(A_[n],w39)[0]-o)/6 for n,o in (('ibf',(2027,1390)),('ibr',(2057,1426)))])
    for v,D in CL.items(): R['cup l%d'%v]=np.array([((p46(B_[n],x[i46]) if v==46 else pj(v,x,B_[n]))[0]-o)/3 for n,o in D.items()]).ravel()
    R['46']=r46(x[i46]); R['w46']=np.r_[x[i46][:6]*[.3,.3,.3,.02,.02,.02],np.log(1274.9*(1+x[i46][6])/1180.)/.12+max(0.,(972-1274.9*(1+x[i46][6]))/6)]; R['gauge']=np.r_[(.5*(A_['ibf']+A_['ibr'])*[1,1,1]-[-455,2628,500])/[3,3,3],(f(FH[:1])[0]-[-475,2743,698])/4,(f(FH[1:])[0]-[-470,2742,542])/4] if GA else [0]; a_,b_=X[N.index('sq')],X[N.index('fk')]; h_=f(FH); nn=(f([[1,0,0]])-f([[0,0,0]]))[0]; nc=[float((q_-h)@nn) for q_,h in zip((a_,b_),h_)]; R['gap']=[(nc[0]-nc[1])/2.5,(nc[0]+15.5)/3,(nc[1]+15.5)/3]; kx=lambda a,b:X[N.index(a)][0]-X[N.index(b)][0]; R['clear']=[max(0.,float((X[N.index(k_)]-h_[0])@nn)+12.)/1. for k_ in('LTL','LTR','LBL','LBR')]; R['plumb']=[kx('LTL','LBL')/3.5,kx('LTR','LBR')/3.5]; R['clip']=np.r_[(np.linalg.norm(a_-b_)-154.*sc)/1.,[((d-(d@nn)*nn)/3) for d in(a_-h_[0],b_-h_[1])][0],[((d-(d@nn)*nn)/3) for d in(a_-h_[0],b_-h_[1])][1]]; R['cs']=[(c[3]-20)/8,(c[4])/8,(c[5])/4]
    return R if rep else np.concatenate([np.ravel(v) for v in R.values()])
RC,RA,RF=3.,.35,.012; FW=.1; FL=4.; F0=1830.; FS_=.03; AN=3.
