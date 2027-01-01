t=open('project/w/n8/gs.py').read()
def rp(a,b):
    global t; assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
rp("c/np.repeat([2.5,1.5,1.],5)","c/np.repeat([12.,10.,6.],5)")
rp("r.append([((y0+max(D[0],C[0]))/2-563.7)/.5,(mid(740)-659.1)/.4,(mid(430)-658.9)/.4])","r.append(carres(o,P,kn,rep))")
rp("r.append((z[SL['c1']][:3]-C1[:3])/.2)","r.append((z[SL['c1']][:3]-C1[:3])/.6)")
rp("PTS.index(k)]; r.append([(p[0]-S(p[1],p[2])-d)/s])","PTS.index(k)]; r.append([(p[0]-S(p[1],p[2])-d)/s])")
rp("if __name__=='__main__':","""import pickle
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
def carres(o,P,kn,rep):
    r=[]
    for k,ob in CAR.items():
        a=CR[k]; M=np.array([a[3],1,1.]); c=CB[k]; Sx={'D':o['TF'][0],'C':o['R'][0],'B':o['TF'][-1]}
        ks=[q for q in ob if q!='nose']; X=np.array([Sx[q] if q in Sx else P[PTS.index(q)] for q in ks]); e=prj(c,X*M)-(np.array([ob[q] for q in ks],float)/a[2]+a[:2]); w=np.array([1. if q in Sx else 1.2 for q in ks])[:,None]; rep['car_'+k]=e; rep['pn_car_'+k]=ks; r.append((e/w/SGM).ravel())
        if 'nose' in ob: u=prj(c,o['TF']*M)[:,0]; v=u.min() if ob['nose']<900 else u.max(); d=v-(ob['nose']/a[2]+a[0]); rep['pn_nose'+k]=d; r.append([d/.6/SGM])
    return np.concatenate([np.ravel(a) for a in r])
if __name__=='__main__':""")
open('gs6.py','w').write(t)
t=open('gs6.py').read()
# start outline nearer to the car photos, free corners
rp("z0=np.load('ba.npy'); q0=np.load('simi.npy')","z0=np.load('ba.npy'); q0=np.load('simi.npy')")
rp("CT0=np.array([(399,694,0)","""def warp(P): P=P.copy(); y,zz=P[:,0].copy(),P[:,1]; h=np.clip((zz-606)/80,0,1.1); P[:,0]=y-(4+8*h)*np.clip(1-(y-320)/150,0,1)+(h-.9)*4*np.clip((y-660)/150,0,1); return P
NT,NL,NR=warp(NT),warp(NL),warp(NR); NR[0]=NL[-1]; NR[-1]=NT[0]; NL[0]=NT[-1]
CT0=np.array([(399,694,0)""")
rp("blocks=[('ct',np.zeros(14))","blocks=[('cn',np.zeros(6)),('ct',np.zeros(14))")
rp("T=NT+nrm(NT)*g('nt')[:,None]; L=NL.copy(); L[0]=T[-1]; L[1:4,1]+=g('nl'); R=NR.copy(); R[-1]=T[0]; R[1:4,0]+=g('nr')[[0,1,2]]; L[-1]=R[0]",
 "cn=g('cn').reshape(3,2); T=NT+nrm(NT)*(g('nt')*np.r_[0,np.ones(len(NT)-2),0])[:,None]; T[0]+=cn[0]; T[-1]+=cn[2]; L=NL.copy(); L[0]=T[-1]; L[1:4,1]+=g('nl'); R=NR.copy(); R[-1]=T[0]; R[0]+=cn[1]; R[1:4,0]+=g('nr')[[0,1,2]]; L[-1]=R[0]")
rp("for k in('nt','nl','nr'): r.append(np.diff(g(k),2)/3.)","r.append(np.diff(g('nt')[1:-1],2)/2.); r.append(g('nt')/15); r.append(g('cn')/8)\n    for k in('nl','nr'): r.append(np.diff(g(k),2)/3.)")
open('gs6.py','w').write(t)

t=open('gs6.py').read()
rp("blocks=[('cn',np.zeros(6))","blocks=[('k2',np.zeros(1)),('cn',np.zeros(6))")
rp("cam(f,q('c2')[:3],q('c2')[3:]*100,X,c)","cam(f,q('c2')[:3],q('c2')[3:]*100,X,c,q('k2')[0])")
rp("cam(f,q('c3')[:3],q('c3')[3:]*100,X@MX,c)","cam(f,q('c3')[:3],q('c3')[3:]*100,X@MX,c,q('k2')[0])")
rp("r.append(g('nt')/15)","r.append(g('nt')/15); r.append(g('k2')/.05)")
open('gs6.py','w').write(t)

t=open('gs6.py').read()
i=t.index("def warp(P):"); j=t.index("CT0=np.array([(399,694,0)")
t=t[:i]+"""NT=np.array([(815.4,705.5),(740,706.5),(660,707),(580,706.8),(500,706.3),(430,705.5),(375,704.5),(340,702),(318,697),(308,690),(307,683),(313,672),(325,655),(343,634),(366.2,611.9)],float)
NL=np.array([(366.2,611.9),(480,611),(600,610.5),(720,610.5),(808.5,610.6)],float); NR=np.array([(808.5,610.6),(811,632),(813,657),(814.5,682),(815.4,705.5)],float)
_I=np.load('project/w/n10/init.npz'); C1,C2,C3=_I['c1'],_I['c2'],_I['c3']
"""+t[j:]
rp("('f2',np.array([f2/1000]))","('f2',np.array([_I['f2']]))")
rp("m=hg.min()-np.log(np.exp(-(hg-hg.min())/.3).mean())*.3; r.append([(m-10.1)/.4])","r.append([(z[SL['f2']][0]-1.466)/.1])")
rp("rep['pn_car_'+k]=ks;","rep['pn_car_'+k]=ks;")
rp("    r.append((z[SL['c1']][:3]-C1[:3])/.6)","""    tf=o['TF'][104::2]; r.append(dist(V['1'](o['TF'][104:142:2]),CH1)/2.); r.append(dist(V['2'](tf),CH2)/3.)
    r.append((z[SL['c1']][:3]-C1[:3])/.6)""")
rp("def carres(","_J=json.load(open('edges.json')); CH1=np.vstack([np.array(_J['T_1']),np.array(_J['F_1'])]); CH2=np.vstack([E['T_2'][np.argsort(E['T_2'][:,0])[::-1]],E['F_2'][np.argsort(E['F_2'][:,1])]])\ndef carres(")
open('gs6.py','w').write(t)
t=open('gs6.py').read()
rp("import os\nif os.path.exists('knots.npz')","FG=dict(G1=np.array([(437,691,782),(440,682,780.5),(444,674,780.5),(450,666,782)],float),G2=np.array([(510,690,786.5),(512.6,681,788),(517,674,789.5),(526,666,790)],float),G3=np.array([(586.7,683,793.),(590,676.5,793.2),(595,671,792.5),(600,665,793)],float))\nimport os\nif os.path.exists('knots.npz')")
rp("SIG={'1':1.5","E.pop('CT_2'); E.pop('CT_r')\nSIG={'1':1.5")
rp("b[10:]/4.]","b[10:]/8.]")
open('gs6.py','w').write(t)
