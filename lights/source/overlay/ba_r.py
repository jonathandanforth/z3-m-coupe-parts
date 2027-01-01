from ov import *
cr={'40L':(.36,.26,.2),'40R':(.7,.24,.2),'38L':(.16,.31,.2),'38R':(.63,.31,.2),'38P':(.36,.28,.3),'51L':(.04,.32,.25),'51R':(.72,.32,.25),'51P':(.33,.29,.37),'40P':(.56,.24,.22),'40H':(.52,.08,.2),'38H':(.38,.1,.23),'z51':(.2,0,.6),'52':(0,0,1),'53':(0,0,1)}
O=[]
def ob(v,s,c,sg=1.,**d):
    x,y,w=cr[c]
    for n,a in d.items(): O.append((v,s,n,(1210*x+w*a[0],1210*y+w*a[1]),sg*(a[2] if len(a)>2 else 1)))
N=['W1','W2','W3','RI','P1','P2','BI','BO','GT']
def lamp(v,s,c,L,sg=1.): ob(v,s,c,sg,**{n:(*q,2.5) if n=='W3' else q for n,q in zip(N,L)})
sg=.6
lamp('38',1,'38L',[(674,196),(686,322),(268,326),(1010,637),(714,455),(963,453),(707,621),(462,613),(690,160)],sg)
lamp('38',-1,'38R',[(553,212),(541,341),(950,350),(213,650),(510,470),(260,467),(517,634),(768,634),(533,180)],sg)
lamp('51',1,'51L',[(653,185),(668,331),(190,316),(1050,693),(705,484),(988,483),(695,668),(410,656),(682,142)],sg)
lamp('51',-1,'51R',[(503,180),(487,324),(962,304),(108,686),(449,476),(163,475),(454,657),(745,650),(480,138)],sg)
lamp('40',1,'40L',[(690,190),(695,299),(283,298),(967,562),(722,409),(933,407),(711,548),(490,543),(714,155)],sg)
lamp('40',-1,'40R',[(758,317),(746,424),(983,424),(500,677),(722,530),(545,529),(717,663),(890,663),(746,290)],sg)
lamp('52',1,'52',[(660,211),(669,314),(328,305),(946,568),(697,422),(899,420),(693,554),(490,548),(672,181)],1.5)
lamp('53',-1,'53',[(588,270),(579,371),(910,354),(322,622),(554,478),(359,478),(562,600),(762,592),(573,240)],1.5)
ob('53',1,'53',1.5,LK=(70,322),M1=(316,225),M2=(494,163)); ob('38',1,'38R',sg,M1=(207,136),M2=(436,65)); ob('51',1,'51R',sg,M1=(103,108),M2=(368,20)); ob('40',1,'40R',sg,M1=(519,259),M2=(690,197))
ob('38',1,'38P',sg,S1=(393,306),S2=(708,307),S3=(392,517),S4=(707,517),BD=(549,182),LK=(1021,290))
ob('51',1,'51P',sg,S1=(371,291),S2=(739,290),S3=(370,537),S4=(738,532),BD=(553,146),LK=(1103,264))
ob('40',1,'40P',sg,S1=(377,342),S2=(712,344),S3=(375,584),S4=(706,580),BD=(543,200),LK=(1031,322))
ob('38',1,'38H',1.,HE=(117,355)); ob('38',-1,'38H',1.,HE=(1106,363)); ob('40',1,'40H',1.,HE=(101,370)); ob('40',-1,'40H',1.,HE=(997,386)); ob('51',1,'z51',1.,HE=(331,166)); ob('51',-1,'z51',1.,HE=(880,166))
sys.path.insert(0,'work/w'); from surf import TL
ty=lambda x,z:(x,float(TL.y(x,z)),z)
A={'BD':cen('hatch_badge_blank'),'LK':cen('lock_cylinder'),'HE':(205,float(mesh(CAR+'high_brake_light.stl')[0][:,1].max()),1150)}; print({k:np.round(v,1) for k,v in A.items()},'plate',mesh(CAR+'plate_blank.stl')[0].min(0),mesh(CAR+'plate_blank.stl')[0].max(0))
py=float(mesh(CAR+'plate_blank.stl')[0][:,1].max())
I0=dict(W1=ty(528,735),W2=ty(522,692),W3=ty(690,690),RI=ty(395,575),P1=ty(505,645),P2=ty(410,645),BI=ty(505,585),BO=ty(600,585),GT=ty(522,755),M1=(-405,2960,790),M2=(-490,2950,820),S1=(89,py,725),S2=(-89,py,725),S3=(89,py+5,604),S4=(-89,py+5,604))
P=sorted({o[2] for o in O}); Vw=['38','51','40','52','53']; SG={'BD':3,'LK':8,'HE':(25,25,25),'S1':(4,12,12),'S2':(4,12,12),'S3':(4,12,12),'S4':(4,12,12)}
ini={'38':((0,11500,900),(0,3000,650),6000),'51':((0,9000,1800),(0,3000,650),7000),'40':((4500,9500,900),(300,3000,650),5500),'52':((400,8000,1700),(500,3000,650),12000),'53':((-400,8000,1700),(-500,3000,650),12000)}
X0=np.array([A[n] if n in A else I0[n] for n in P],float); nv=5
ovv=np.array([Vw.index(o[0]) for o in O]); os_=np.array([o[1] for o in O]); op=np.array([P.index(o[2]) for o in O]); ouv=np.array([o[3] for o in O]); osg=np.array([o[4] for o in O]); Sg=np.array([np.broadcast_to(SG.get(n,35),3) for n in P],float); ix={n:i for i,n in enumerate(P)}
def un(t): return t[:9*nv].reshape(nv,9),t[9*nv:].reshape(-1,3)
def res(t,full=0):
    C,X=un(t); r=np.zeros((len(O),2))
    for i in range(nv): k=ovv==i; r[k]=proj(C[i],X[op[k]]*np.c_[os_[k],np.ones(k.sum()),np.ones(k.sum())])-ouv[k]
    if full: return r
    q=lambda a,b:np.linalg.norm(X[ix[a]]-X[ix[b]]); pl=[(q('S1','S2')-177.8)/.7,(q('S3','S4')-177.8)/.7,(q('S1','S3')-120.65)/.7,(q('S2','S4')-120.65)/.7,(q('S1','S4')-214.87)/.8]
    return np.r_[(r/osg[:,None]).ravel(),((X-X0)/Sg).ravel(),pl,(C[:,7:9]-[605,403]).ravel()/4,(np.log(C[:,6])-np.log([6000,7000,5500,12000,12000]))/.5]
cam0=[]
for i,v in enumerate(Vw):
    k=np.nonzero(ovv==i)[0]; d={f'{P[op[j]]}{os_[j]}':(X0[op[j]]*[os_[j],1,1],ouv[j],1/osg[j]) for j in k}; q=ini[v]; cam0.append(fit(d,q[0],q[1],q[2],(605,403),loose=(3000,4),quiet=1))
t=np.r_[np.array(cam0).ravel(),X0.ravel()]; xs=np.r_[np.tile(np.r_[[.02]*3,[60]*3,300,10,10],nv),np.full(X0.size,10.)]
s=least_squares(res,t,x_scale=xs,loss='soft_l1',f_scale=1.5,max_nfev=800); C,X=un(s.x); r=res(s.x,1); d=np.linalg.norm(r,axis=1); cv=np.linalg.pinv(s.jac.T@s.jac); sd=np.sqrt(np.diag(cv))[9*nv:].reshape(-1,3)
for i,v in enumerate(Vw): k=ovv==i; print(v,'cam',C[i][3:6].round(0),'f',round(C[i][6]),'rms px',round(float(np.sqrt((d[k]**2).mean())),2),'worst',P[op[k][d[k].argmax()]],os_[k][d[k].argmax()],round(d[k].max(),1)); np.save(f'c{v}.npy',C[i])
for n,x,e,x0 in zip(P,X,sd,X0): print(f'{n:4s}',x.round(1),'+-',e.round(1),'  start',x0.round(0),'' if n in A or n[0] in 'MS' else 'to model lens %.1f'%(x[1]-float(TL.y(x[0],x[2]))))
pickle.dump((dict(zip(P,X)),dict(zip(P,sd))),open('rear_pts.pkl','wb'))
