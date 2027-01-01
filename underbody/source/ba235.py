import numpy as np,json
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as Ro
# pixel picks; R = car right (X<0), L = car left
S={ # pairs: name:{photo:(R,L)}
'lca_cap':{78:((495,343),(1105,343)),80:((778,553),(792,1492))},
'lca_bush':{78:((556,508),(1030,508)),80:((332,510),(361,1561))},
'xb_plate_out':{78:((608,370),(1000,370)),80:((762,712),(770,1331))},
'xb_plate_in':{78:((682,385),(924,388)),80:((770,828),(777,1217))},
'rack_bolt':{78:((695,313),(917,315)),80:((849,857),(856,1175))},
'xb_rear_end':{78:((514,583),(1071,585)),80:((214,357),(238,1718))},
'rail_hole':{78:((521,621),(1059,623)),80:((76,318),(100,1761))},
'boot_out':{78:((432,240),(1186,240)),80:((875,505),(897,1535))},
'xm_hole':{78:((703,357),(905,357)),80:((806,862),(812,1174))},
'dot_a':{78:((569,820),(992,822)),79:((908,880),(541,877))},
'dot_b':{78:((585,873),(972,875)),79:((921,823),(524,820))},
'cat_rear':{78:((752,903),(806,900)),79:((752,822),(694,826))},
'reso_front':{78:((752,945),(802,944)),79:((754,770),(686,776))},
'fin_low':{78:((723,1062),(818,1058)),79:((824,444),(600,446))},
'muf_bot':{78:((678,1046),(856,1046)),79:((960,318),(476,313))},
'shaft':{79:((1150,392),(300,383))},
}
C={'xm_c':{78:(803,365),80:(797,1018)},'tray_c':{78:(805,104),80:(1070,1003)},'reso_gap':{78:(777,985),79:(720,745)},'sub_hole':{79:(721,610)}}
W={'f':(604,0,317,{78:[(205,15),(183,60),(175,110),(173,165),(368,350),(355,395),(330,430)],80:[(425,250),(455,180),(520,125),(440,310),(500,365),(560,395)]}),
'r':(619,2459,314,{79:[(1210,205),(1230,215),(1250,245),(1265,290),(1272,330),(1272,370),(1266,420),(1255,460)]})}
ph=[78,79,80];cen={78:(750,562.5),79:(750,562.5),80:(750,1000)};lg={78:1500,79:1500,80:2000}
sn=list(S);cn=list(C);nc=len(ph)*6+1
def basis(p): # initial: optical axis up; image axes in world
    return {78:np.array([[1,0,0],[0,1,0],[0,0,1]]),79:np.array([[-1,0,0],[0,-1,0],[0,0,1]]),80:np.array([[0,-1,0],[1,0,0],[0,0,1]])}[p].astype(float)
def proj(P,cam,p,f):
    R=Ro.from_rotvec(cam[:3]).as_matrix()@basis(p); q=(np.atleast_2d(P)-cam[3:])@R.T
    z=np.where(q[:,2]<50,50,q[:,2]);return np.c_[cen[p][0]+f*lg[p]*q[:,0]/z,cen[p][1]+f*lg[p]*q[:,1]/z]
nw=sum(len(v) for w in W.values() for v in w[3].values())
WW=0.
def unpack(v):
    cams={p:v[6*i:6*i+6]*np.r_[1,1,1,1e3,1e3,1e3] for i,p in enumerate(ph)};f=v[18]
    s=v[19:19+3*len(sn)].reshape(-1,3)*1e3;o=19+3*len(sn);c=v[o:o+2*len(cn)].reshape(-1,2)*1e3;return cams,f,s,c,v[o+2*len(cn):]
def res(v,full=0):
    cams,f,s,c,a=unpack(v);r=[];lab=[]
    for n,P in zip(sn,s):
        for p,(uR,uL) in S[n].items():
            r+=list((proj(P*[-1,1,1],cams[p],p,f)-uR).ravel()/4);r+=list((proj(P,cams[p],p,f)-uL).ravel()/4);lab+=[(n,p,'R')]*2+[(n,p,'L')]*2
    for n,P in zip(cn,c):
        for p,u in C[n].items(): r+=list((proj([0,*P],cams[p],p,f)-u).ravel()/5);lab+=[(n,p)]*2
    tt=np.linspace(0,2*np.pi,240)
    for n,(X,Y,Z,d) in W.items():
        for p,us in d.items():
            q=proj(np.c_[np.full(240,-X),Y+235*np.cos(tt),Z+235*np.sin(tt)],cams[p],p,f);us=np.array(us,float)
            e=us[:,None]-q[None];D=np.hypot(e[...,0],e[...,1]);j=D.argmin(1)
            # point-to-segment signed vector
            tn=q[(j+1)%240]-q[j-1];tn/=np.hypot(*tn.T)[:,None]+1e-9;v_=e[np.arange(len(us)),j];dd=v_[:,0]*tn[:,1]-v_[:,1]*tn[:,0]
            r+=list(WW*np.c_[dd,np.where(np.hypot(*v_.T)>30,np.hypot(*v_.T),0)].ravel()/5);lab+=[(n+'wheel',p)]*(2*len(us))
    i=sn.index
    pr=[(s[i('dot_a'),2]-s[i('dot_b'),2])/15,(s[i('dot_a'),2]-s[i('rail_hole'),2])/40,(s[i('shaft'),1]-2459)/8,(s[i('shaft'),2]-316)/12,(f-.55)/.15,(s[i('lca_cap'),1]-0)/60,(s[i('muf_bot'),0]-315)/25,(s[i('cat_rear'),2]-170)/60,(s[i('dot_a'),2]-190)/40,(c[3,1]-215)/80,(s[i('lca_cap'),2]-200)/40]
    r=np.r_[r,pr]; return (r,lab) if full else r
g={'lca_cap':(330,34,152),'lca_bush':(326,322,198),'xb_plate_out':(211,58,135),'xb_plate_in':(129,64,113),'rack_bolt':(113,-11,135),'xb_rear_end':(374,397,132),'rail_hole':(374,463,123),'boot_out':(389,-69,179),'xm_hole':(106,32,121),'dot_a':(420,1153,194),'dot_b':(420,1405,205),'cat_rear':(59,1465,171),'reso_front':(62,1682,164),'fin_low':(136,2490,147),'muf_bot':(281,2619,225),'shaft':(575,2454,311)}
gc={'xm_c':(40,190),'tray_c':(-280,200),'reso_gap':(1650,170),'sub_hole':(2150,210)}
from concurrent.futures import ProcessPoolExecutor
def run(q):
    global WW
    f0,t8,t9=q
    cam=[.798,.01,0,-.046,-.521,-.724, .829,0,.014,-.037,3.221,-.714, -.005,-.483,-.02,-.014,.458,-.603]
    x=np.r_[cam,f0,np.array([g[n] for n in sn]).ravel()/1e3,np.array([gc[n] for n in cn]).ravel()/1e3]
    WW=1.; return least_squares(res,x,loss='soft_l1',f_scale=2,x_scale='jac',max_nfev=80)
if __name__=='__main__':
    with ProcessPoolExecutor(4) as ex: R=list(ex.map(run,[(f0,a,b) for f0 in(.619,) for a in(.8,) for b in(.83,)]))
    print([round(x.cost,1) for x in R]); best=min(R,key=lambda x:x.cost);WW=1.
    cams,f,s,c,a=unpack(best.x);r,lab=res(best.x,1)
    print('f',f);[print(p,np.round(cams[p],3)) for p in ph]
    for n,P in zip(sn,s): print(n,P.round(),[ (k[1],k[2],round(float(np.hypot(*r[j:j+2]))*4,1)) for j,k in enumerate(lab) if j%2==0 and k[0]==n])
    for n,P in zip(cn,c): print(n,P.round())
    print('wheel px',[(l,round(float(np.hypot(*r[j:j+2]))*4)) for j,l in enumerate(lab) if j%2==0 and 'wheel' in l[0]])
    np.savez('cams235.npz',f=f,**{f'c{p}':cams[p] for p in ph})
