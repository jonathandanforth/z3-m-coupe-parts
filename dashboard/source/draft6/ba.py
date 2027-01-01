from ovl import *
import pickle
# prior position (mm, car axes), sigma: small = trusted from the owner's scan of the center stack
c=1.5; far=60
P0=dict(HL=((65.2,1129.5,633.3),c),HM=((0,1129.5,633.3),c),HR=((-65.2,1129.5,633.3),c),GL=((65.2,1150.2,570.5),c),GM=((0,1150.2,570.5),c),GR=((-65.2,1150.2,570.5),c),
 PTL=((109.6,1112,736),4),PTR=((-109.6,1112,736),4),PBL=((101.3,1165,540),4),PBR=((-101.3,1165,540),4),
 VI=((0,1100,802),far),V0=((0,1106,752),far),VLm=((105,1108,752),far),VRm=((-105,1108,752),far),VSL=((100,1100,798),far),VSR=((-100,1100,798),far),CEL=((108,1080,812),far),CER=((-108,1080,812),far),
 R1=((453,1060,816),far),R2=((376,1057,837),far),R3=((275,1058,837),far),R4=((199,1062,816),far),AL_=((420,1050,860),far),AR=((230,1050,860),far),LS=((560,1000,755),far),
 GC=((-150,1140,690),far),GGT=((-170,1130,690),far),GK=((-360,1080,670),far),GH=((-570,1020,660),far),HK1=((-320,1090,680),far),HK2=((-420,1060,680),far),
 AT1=((-420,1000,800),far),AT2=((-470,990,800),far),AL=((-190,1050,820),far),
 SVa=((-520,1000,790),far),SVb=((-640,950,790),far),SVc=((-520,1010,710),far),SVd=((-640,960,710),far),SM1=((-540,1000,780),far),SM0=((-540,1000,715),far),SL1=((-550,995,775),far),SL2=((-640,960,775),far),
 D1=((-530,900,840),far),D2=((-610,920,810),far),D3=((-540,950,810),far),
 LVa=((520,1000,790),far),LVb=((640,950,790),far),LD1=((530,900,840),far),LD2=((610,920,810),far),LD3=((540,950,810),far),WB=((322,1335,807),far))
import skp
for _n,_v in skp.C.items():
    if _n[0] in 'HG': P0[_n]=(tuple(P0[_n][0]),1.5)
    else: P0[_n]=(tuple(_v),2.5)
O=dict(
 ff=dict(HL=(523.7,456),HM=(631.3,457.3),HR=(739,458.3),GL=(519,565.3),GM=(626.7,566),GR=(734,569),PTL=(444,287.7),PTR=(825,287.7),PBL=(460,622.7),PBR=(790.7,624),VI=(635,137),V0=(633.5,255),VLm=(452,253),VRm=(818.5,256),VSL=(445,146),VSR=(830,148),CEL=(434.6,115.4),CER=(841.5,113.5),R4=(301,142),R3=(173.5,117),R2=(7,116),AR=(264,81),RS1=(552,737),RS3=(754,801.5),S1=(571,673),S5=(746.5,677),GC=(896,341),GGT=(926,317),GK=(1148,360)),
 sj=dict(HR=(117.5,598),GR=(107,711),PTR=(170,429),CER=(136.5,257.7),AT1=(767,258),AT2=(837,258),SVa=(889,279),SVb=(1069,278),SVc=(887,411),SVd=(1056,420),SM1=(909.5,297),SM0=(907.5,399),SL1=(925,305),SL2=(1048,306),D1=(887,206),D2=(996,245),D3=(895,246),GC=(396,469),GGT=(434,449),GH=(955,449),GK=(698,497),HK1=(627,475),HK2=(764,474)),
 qx=dict(AT1=(694,318),AT2=(788,318),SVa=(852,351),SVb=(1118,348),SVc=(850,519),SVd=(1098,537),SM1=(880,371),SM0=(876,505),SL1=(897,381),SL2=(1085,384),D1=(867,253),D2=(1009,297),D3=(866,300),GC=(285,562),GGT=(325,533),GH=(954,567),GK=(615,612),HK1=(536,590),HK2=(693,599)),
 dv=dict(R1=(465.6,347.7),R2=(553.3,322),R3=(666.2,318.8),R4=(749.8,339.2),LS=(362.7,385.4),HR=(1070,547.8),GR=(1064.8,620.4),GM=(993,623),PTR=(1149.6,436.3),PBR=(1101.5,658.5),PBL=(884,661),VI=(1058,341.9),V0=(1033.3,418.9),VSR=(1191.9,350.4),CER=(1187.4,321.9),WB=(630,500.4),RS1=(987,747),RS2=(1062,738),RS10=(988,817),RS9=(1053,890),RS3=(1152,791),RS4=(1206,857),S1=(972,695)),
 ri=dict(R1=(191.6,496),R2=(431.6,443),R3=(741,440.5),R4=(981.6,490),AL_=(256.9,378.8),AR=(914.4,375)),
 bd=dict(D1=(1643.8,585.6),D2=(1745,626),D3=(1676.9,629),SVa=(1692.5,659.4),SVb=(1803,654),CEL=(942.5,703),CER=(1237.5,700),LD1=(341,635),LD2=(210,692.4),LD3=(306,693),LVb=(149.4,736.5)))
O['bl']=dict(CEL=(735.5,800.5),CER=(817,801),SVa=(958,806),SVb=(992.5,806.5),SVc=(957,836),SVd=(992,836.5),LVa=(572,808.5),LVb=(547.5,809),VLm=(737,827.5),VRm=(815,828),D2=(978,795.5),D3=(952.5,795),AT2=(944,804))
O['bd'].update(SVc=(1690,744),SVd=(1784,742),LVc=(334,818),LVd=(170,830),LE=(140,730),RE=(1808,652))
P0.update(LVc=((520,1000,710),far),LVd=((640,950,700),far),LE=((670,900,790),far),RE=((-670,900,790),far))
O['bd'].pop('LVc'); O['bd'].update(AT0=(1281,612),AC1=(1625,575),AC2=(1664,663),TX=(1595,632),ALb=(1450,672),NL=(340,705),NR=(868,683),WL=(152,738),WR=(323,734),WD=(336,820))
O['bl'].update(LS=(581,813))
O['sj'].update(AT0=(307,244),AC1=(857,177),AC2=(858,274),TX=(768,247),GL1=(951,448),GL0=(431,447),EC=(1070,197))
O['qx'].update(AT0=(177,310),AC1=(828,218),AC2=(817,345),TX=(700,306),GL1=(944,571),GL0=(314,531),EC=(1133,247))
O['dv'].update(NL=(391,341),NR=(817,329))
O['ta']=dict(LVa=(555,198),LVb=(18,188),LVd=(32,702),LS=(709,350),LM1=(488,265),LM0=(480,648),LD3=(650,78))
P0.update(AT0=((-200,1040,820),far),AC1=((-490,900,830),far),AC2=((-490,990,800),far),TX=((-440,970,810),far),ALb=((-300,1050,800),far),NL=((520,1050,800),far),NR=((170,1060,800),far),WL=((620,960,785),far),WR=((500,1000,790),far),WD=((500,1010,725),far),GL1=((-540,980,690),far),GL0=((-220,1010,690),far),EC=((-620,900,820),far),LM1=((526,995,783),far),LM0=((527,1000,722),far))
[O[k].pop(n,None) for k,n in(('bd','AT0'),('bd','AC1'),('bd','ALb'),('sj','EC'),('qx','EC'),('bd','WL'),('bd','WR'),('bd','WD'))]
EDGE0=dict(LS=(618,800))
SZ=dict(ta=(1211,820),bl=(1536,2048),ff=(1211,810),sj=(1211,808),qx=(1211,908),dv=(1211,908),ri=(1211,808),bd=(2048,1536))
ST=dict(ta=((480,1330,950),(560,1000,750),1400),bl=((-20,4000,1250),(0,1050,800),1150),ff=((60,1840,1030),(0,1100,680),1370),sj=((-250,1900,1000),(-400,1000,750),1400),qx=((-420,1500,950),(-400,960,750),950),dv=((330,1750,1000),(330,1050,800),900),ri=((326,1650,880),(326,1060,830),1400),bd=((-200,2300,1500),(0,950,780),1612))
# circles: left and right edge in the picture -> radius
EDGE=dict(ta=EDGE0,ff=dict(R4=(258,344)),dv=dict(R1=(434.6,496.5),R2=(500.4,606),R3=(614.6,717.7),R4=(722,777.7),LS=(343,382.5)),ri=dict(R1=(109.4,273.8),R2=(285,578),R3=(595.6,886),R4=(900.6,1062.5)))
import json as _j
_d=_j.load(open('interior/source/overlay/cameras-2026-12-29.json'))['cameras']
XC={k:np.r_[_d[k]['rvec_car_to_camera'],np.array(_d[k]['eye_mm'])-[-6,26,-4],_d[k]['f_px'],_d[k]['center'],0] for k in('b11','b17','cc93','cc77')}
_p=lambda k,n:next(p[1] for p in _d[k]['picks'] if p[0]==n)
XT=[('b11',['LS'],_p('b11','light'),6),('cc93',['LS'],_p('cc93','light'),8),('cc77',['LS'],_p('cc77','light'),8),('b11',['LVa','LVb','LVd'],_p('b11','sventL'),14),('b17',['SVa','SVb','SVc','SVd'],_p('b17','sventR'),8),('b17',['GK'],_p('b17','glock'),8)]
RI=dict(big=47,small=27.5,LS=17); RK=dict(R1='small',R4='small',R2='big',R3='big',LS='LS')
FF={'ff':(807,8),'sj':(807,25),'ri':(1177,12),'qx':(700,250),'bd':(1560,120),'bl':(1040,80),'ta':(1177,60),'dv':(515,40)}
for _n in('PTL','PTR','S1','S5'): P0[_n]=(P0[_n][0],5)
O['bd'].pop('AC2'); N=list(P0); cams=list(O)
def run(drop=(),verbose=True,fk=('ff','sj','ri')):
    x0=[]; 
    for k in cams:
        pos,look,f=ST[k]; pos=np.array(pos,float); z=np.array(look,float)-pos; z/=np.linalg.norm(z); x=np.cross(z,(0,0,1)); x/=np.linalg.norm(x); y=np.cross(z,x); x0+=[*Ro.from_matrix(np.array([x,y,z])).as_rotvec(),*pos,f,0.]
    nc=len(x0); X0=np.array([P0[n][0] for n in N],float); S=np.array([P0[n][1] for n in N]); x0=np.r_[x0,X0.ravel(),list(RI.values())]
    I0={n:i for i,n in enumerate(N)}; rk=list(RI)
    def unpack(v):
        C={k:np.r_[v[8*i:8*i+7],SZ[k][0]/2,SZ[k][1]/2,v[8*i+7]] for i,k in enumerate(cams)}; return C,v[nc:nc+3*len(N)].reshape(-1,3),dict(zip(rk,v[-len(rk):]))
    def res(v,parts=False):
        C,X,R=unpack(v); r=[]; D={}
        for k in cams:
            n=[a for a in O[k] if (k,a) not in drop]; s=3. if k=='bd' else 2. if k in('bl','ta') else 1.2; e=(proj(C[k],X[[I0[a] for a in n]])-np.array([O[k][a] for a in n],float))/s; r+=list(e.ravel())
            if parts: D[k]=dict(zip(n,(e*s).round(1).tolist()))
            for a,(l,q) in EDGE.get(k,{}).items():
                B=mat(C[k])[0]; rr=R[RK[a]]; h=np.array([1,0,0]) # ring edge along the car's X
                u=proj(C[k],np.array([X[I0[a]]+h*rr,X[I0[a]]-h*rr]))[:,0]; r+=[((u[1]-u[0])-(q-l))/1.5]
            r+=[C[k][9]*(8 if k in('dv','qx') else 25),(C[k][6]-FF.get(k,(ST[k][2],900))[0])/FF.get(k,(0,900))[1]]
        for k,n,uv,w in XT:
            q=np.mean([X[I0[a]] for a in n],0); r+=list((proj(XC[k],q)[0]-uv)/w)
        r+=list(((X-X0)/S[:,None]).ravel()); g=lambda a:X[I0[a]]
        # symmetry of the dash and of the cluster, flat faces
        for a,b in(('CEL','CER'),('VLm','VRm'),('VSL','VSR')): r+=list((g(a)-g(b)*[-1,1,1])/3)
        for a,b in(('R1','R4'),('R2','R3')): r+=[(g(a)[1]-g(b)[1])/2,(g(a)[2]-g(b)[2])/1.5]
        r+=[((g('R1')+g('R4'))[0]-(g('R2')+g('R3'))[0])/2]
        d2,d1=g('R2'),g('R1'); r+=[((d1[1]-d2[1])-(-(d1[2]-d2[2])*.16))/1.5]          # one flat dial plate, leaning back 9 degrees
        r+=[(g('AL_')[1]-d2[1]+(g('AL_')[2]-d2[2])*.16)/3,(g('AR')[1]-d2[1]+(g('AR')[2]-d2[2])*.16)/3,(R['LS']-17)/2]
        return (np.array(r),D) if parts else np.array(r)
    s=least_squares(res,x0,x_scale=np.r_[np.tile([.05]*3+[50]*3+[100,.05],len(cams)),np.full(3*len(N),10.),np.full(len(rk),3.)],loss='soft_l1',f_scale=2,max_nfev=600)
    C,X,R=unpack(s.x); r,D=res(s.x,True)
    r.sort if 0 else 0
    if verbose:
        print('cost',s.cost.round(1),s.nfev)
        for k in cams: print(k,'f',C[k][6].round(),'k1',C[k][9].round(3),'pos',C[k][3:6].round().tolist(),'worst',sorted(((round(float(np.hypot(*e)),1),a) for a,e in D[k].items()),reverse=True)[:6],'rms',np.sqrt(np.mean([np.dot(e,e) for e in D[k].values()])).round(1))
        J=s.jac; cov=np.linalg.pinv(J.T@J); sd=np.sqrt(np.diag(cov))[nc:nc+3*len(N)].reshape(-1,3)
        for n,xx,q in zip(N,X,sd): print(f'{n:4s}',xx.round(1).tolist(),'+-',q.round(1).tolist(),'prior',P0[n][0])
        print(R)
    run.cost=s.cost; return C,dict(zip(N,X)),R
if __name__=='__main__':
    r=run(); pickle.dump(r,open('work/ov/ba.pkl','wb'))
