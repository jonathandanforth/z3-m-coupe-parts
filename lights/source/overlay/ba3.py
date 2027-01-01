from ov import *
M=np.array([-1,1,1.])
cr={'49a':(205.7,181.5,.4),'49b':(629.2,181.5,.4),'49m':(48.4,484,.25),'17a':(60.5,338.8,.35),'17b':(750.2,338.8,.35),'23':(532.4,387.2,.28),'63':(895.4,411.4,.22),'50a':(181.5,242,.4),'50b':(544.5,242,.4),'50m':(907.5,508.2,.25),'f':(0,0,1)}
O=[] # view, side(+1 left lamp, -1 right), point, uv, sigma px
def ob(v,s,c,d,sg=1.):
    x,y,w=cr[c]; O.extend([(v,s,n,(x+w*a[0],y+w*a[1]),(a[2] if len(a)>2 else sg)) for n,a in d.items()])
ob('49',-1,'49a',dict(CO=(92,110),TT=(555,140),TB=(625,618),LB1=(700,638)))
ob('49',-1,'49b',dict(CI=(1108,757),HB1=(350,612),HB2=(790,618),HS=(232,288)))
ob('49',-1,'49m',dict(FT=(738,410),FB=(745,668),RT=(200,243,2),RB=(215,490,2)))
ob('49',-1,'f',dict(T1=(828,663),T2=(905,664),T3=(906,742),T4=(828,740),SE=(80,187,3)))
ob('50',1,'50a',dict(CI=(45,838),HB1=(790,660),HB2=(372,690),HS=(885,342)))
ob('50',1,'50b',dict(CO=(1145,107),TT=(685,155),TB=(650,628),LB1=(575,640)))
ob('50',1,'50m',dict(FT=(485,512),FB=(480,765),RT=(1045,325,2),RB=(1028,580,2)))
ob('50',1,'f',dict(SE=(1168,240,3)))
ob('17',-1,'17a',dict(CO=(231,195),CI=(1042,390),HB1=(738,370),HB2=(912,373),HS=(703,237),TT=(422,183),TB=(437,385),LB1=(460,385),RT=(82,507),RB=(85,570),FT=(214,516),FB=(213,580),T1=(799,553),T2=(875,553),T3=(875,631),T4=(799,631),SE=(70,183)),1)
ob('17',1,'17b',dict(CO=(967,160),CI=(162,377),HB2=(283,357),HB1=(455,352),HS=(500,212),TT=(778,153),TB=(765,352),LB1=(745,355),FT=(990,485),FB=(993,546),RT=(1130,470),RB=(1127,530),SE=(1130,150)),1)
ob('17',1,'f',dict(KO=(766,405,1.5),S=(707,539),BD=(613,357),WT=(882,78,2)))
ob('17',-1,'f',dict(KO=(462,408,1.5),S=(525,541),WT=(343,86,2)))
ob('23',-1,'23',dict(CO=(357,170),CI=(1135,333),TT=(553,170),TB=(568,320),HB1=(825,318),RT=(270,410),RB=(280,460),FT=(485,415),FB=(482,466),T1=(1015,450),T2=(1074,450),T3=(1074,508),T4=(1015,508)))
ob('23',-1,'f',dict(S=(926,519),BD=(935,411),GF=(458,414,2),GR=(372,417,2),W=(532,547,2),WR=(120,528,3)))
ob('23',1,'f',dict(S=(1013,519)))
ob('63',-1,'63',dict(CO=(383,388),CI=(965,577),RT=(430,758),RB=(440,830),FT=(738,752),FB=(733,826)))
ob('63',-1,'f',dict(BD=(1077,452,2),GF=(613,478),GR=(404,484),W=(797,640,1.5),DB=(395,657,1.5),DT=(396,505,1.5)))
def bb(n): v=mesh(CAR+n+'.stl')[0]; return v
gc=bb('gill_chrome_left'); kl=bb('kidney_left')
A={'BD':cen('hood_badge_blank'),'KO':ext('kidney_left',0,1),'GF':gc[gc[:,1].argmin()],'GR':gc[gc[:,1].argmax()]}
wl=[n for n in os.listdir(CAR) if n.startswith(('wheel_front_left','rim_front_left'))]; print(wl)
sp=bb('side_panel_left'); A['DT']=sp[(sp@np.array([0,1.,1])).argmax()]; A['DB']=sp[(sp@np.array([0,1.,-1])).argmax()]
hd=bb('hood'); 
A['W']=np.array([711+30,0,317.]); A['WR']=np.array([746+30,2459,320.])
SG={'BD':2,'KO':2,'GF':4,'GR':4,'DT':4,'DB':5,'W':(40,3,6),'WR':(40,3,6)}
I0=dict(CO=(700,-420,605),CI=(290,-660,515),HB1=(450,-560,520),HB2=(400,-600,520),HS=(465,-540,585),TT=(625,-480,605),TB=(640,-500,515),LB1=(610,-510,515),FT=(717,-510,440),FB=(717,-510,414),RT=(790,-385,440),RB=(790,-385,414),T1=(270,-770,440),T2=(200,-775,440),T3=(200,-775,380),T4=(270,-770,380),SE=(777,-331,607),S=(115,-790,450),WT=(524,1313,1165))
SY=30
P=sorted({o[2] for o in O}); Vw=['17','49','50','23','63']; ini={'17':np.load('c17.npy'),'49':(( -620,-3500,900),(-560,-500,560),3300),'50':((620,-3500,1000),(560,-500,560),3300),'23':((-2600,-6000,900),(-200,900,560),4500),'63':((-6500,300,900),(-700,300,600),4500)}
cam0=[]
for v in Vw:
    q=ini[v]
    if len(q)!=9: q=np.r_[look(np.array(q[0],float),q[1]),q[0],q[2],605,403]
    cam0.append(q)
X0=np.array([A[n] if n in A else I0[n] for n in P],float); nv=len(Vw)
ov=np.array([Vw.index(o[0]) for o in O]); os_=np.array([o[1] for o in O]); op=np.array([P.index(o[2]) for o in O]); ouv=np.array([o[3] for o in O]); osg=np.array([o[4] for o in O])
Sg=np.array([np.broadcast_to(SG.get(n,SY if n in I0 else 5),3) for n in P],float)
def un(t): return t[:9*nv].reshape(nv,9),t[9*nv:].reshape(-1,3)
def res(t,full=0):
    C,X=un(t); r=np.zeros((len(O),2))
    for i in range(nv):
        k=ov==i; Y=X[op[k]]*np.c_[os_[k],np.ones(k.sum()),np.ones(k.sum())]; r[k]=proj(C[i],Y)-ouv[k]
    if full: return r
    return np.r_[(r/osg[:,None]).ravel(),((X-X0)/Sg).ravel(),(C[:,7:9]-[605,403]).ravel()/4,(np.log(C[:,6])-np.log([4700,4000,4000,4700,4700]))/.4]
# coarse single-camera solve with points at start
for i in range(nv):
    if i==0: continue
    k=np.nonzero(ov==i)[0]
    d={f'{P[op[j]]}{os_[j]}':(X0[op[j]]*[os_[j],1,1],ouv[j],1/osg[j]) for j in k}; q=ini[Vw[i]]; cam0[i]=fit(d,q[0],q[1],q[2],(605,403),loose=(1500,4),quiet=1)
t=np.r_[np.array(cam0).ravel(),X0.ravel()]; xs=np.r_[np.tile(np.r_[[.02]*3,[60]*3,300,10,10],nv),np.full(X0.size,10.)]
s=least_squares(res,t,x_scale=xs,loss='soft_l1',f_scale=1.5,max_nfev=600); C,X=un(s.x); r=res(s.x,1); d=np.linalg.norm(r,axis=1)
J=s.jac; cv=np.linalg.pinv(J.T@J); sd=np.sqrt(np.diag(cv))[9*nv:].reshape(-1,3)
for i,v in enumerate(Vw): k=ov==i; print(v,'cam',C[i][3:6].round(0),'f',round(C[i][6]),'rms px',round(float(np.sqrt((d[k]**2).mean())),2),'worst',P[op[k][d[k].argmax()]],round(d[k].max(),1)); np.save(f'c{v}.npy',C[i])
for n,x,e,x0 in zip(P,X,sd,X0): print(f'{n:4s}',x.round(1),'+-',e.round(1),'  model/start',x0.round(0))
pickle.dump((dict(zip(P,X)),dict(zip(P,sd))),open('front_pts.pkl','wb'))
