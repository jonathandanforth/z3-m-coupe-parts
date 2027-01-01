import sys; sys.path[:0]=['work/ov','work/w']
from crops import *
pr=dict(LCo=((537.5,-393,564),(1.5,6,1.5)),HCo=((388,-455,569),(1.5,6,1.5)),TB=((652,-322,569),(8,12,8)),PB=((449,-404,536),(9,25,9)),WO=((605.5,-337,587),(15,40,15)),WI=((463,-362,592),(15,40,15)),VS=((420,-400,600),(40,60,40)),S1=((686,-425,530),(12,15,12)),S2=((624,-420,596),(12,15,12)),AH=((581,-372,616),(20,50,20)),C1=((655,-440,508),(20,20,8)),C2=((500,-480,508),(25,20,8)),C3=((360,-520,508),(25,20,8)),TO=((606,-405,508),(15,15,8)),TI=((300,-513,506),(15,15,8)),Sl1=((500,-450,508),(20,20,10)),Sl2=((394,-490,508),(20,20,10)),R1=((502,-440,515),(20,20,10)),R2=((490,-440,515),(20,20,10)),R3=((376,-480,515),(20,20,10)),R4=((364,-480,515),(20,20,10)),R5=((352,-480,515),(20,20,10)))
A=dict(LCo=(672,372),HCo=(1195,292),TB=(270,390),PB=(972,375),WO=(432,240),WI=(850,90),VS=(1040,212),S1=(198,655),S2=(430,400),AH=(545,253),C1=(292,727),C2=(918,668),C3=(1468,592),TO=(360,573),TI=(1693,520),Sl1=(800,683),Sl2=(1357,564),R1=(735,612),R2=(793,605),R3=(1273,508),R4=(1322,502),R5=(1372,492),TIP=(1852,735))
B=dict(LCo=(828,498),HCo=(1290,497),TB=(525,540),PB=(1037,473),WO=(660,640),WI=(1000,718),VS=(1170,602),S1=(437,338),S2=(650,513),AH=(788,628),C1=(500,280),C2=(972,215),C3=(1465,195),TI=(1708,213),Sl1=(862,222),Sl2=(1357,232),R1=(822,312),R2=(868,310),R3=(1291,306),R4=(1336,306),R5=(1386,306))
pr['TIP']=((276,-645,513),(6,12,5))
N=list(pr); X0=np.array([pr[n][0] for n in N],float); S=np.array([pr[n][1] for n in N],float)
def rot(d,up): d=np.array(d,float); d/=np.linalg.norm(d); r=np.cross(d,up); r/=np.linalg.norm(r); dn=np.cross(d,r); return Ro.from_matrix(np.stack([r,dn,d])).as_rotvec()
def cam0(pos,tgt,up): return np.r_[rot(np.array(tgt,float)-pos,up),pos,1500,1024,461]
if __name__=='__main__':
    best=None
    for d1 in ((0,250,-450),(0,400,-400),(0,100,-520)):
      for d2 in ((0,250,-450),(0,400,-350),(0,100,-520)):
        c1=np.array([490,-470,550])+np.array(d1)*1.1; c2=np.array([-490,-470,550])+np.array(d2)*1.1
        t0=np.r_[cam0(c1,(490,-470,550),(0,1,.2)),cam0(c2,(-490,-470,550),(0,-1,-.2)),X0.ravel()]
        def res(t,full=0):
            X=t[18:].reshape(-1,3); r=[]
            for c,O,s in ((t[:9],A,1),(t[9:18],B,-1)):
                k=[N.index(n) for n in O]; r.append(proj(c,X[k]*[s,1,1])-np.array(list(O.values()),float))
            if full: return r
            return np.r_[(np.concatenate(r)/5).ravel(),((X-X0)/S).ravel(),(t[[6,15]]-1500)/200,(t[[7,16]]-1024)/40,(t[[8,17]]-461)/40]
        s=least_squares(res,t0,x_scale=np.r_[np.tile(np.r_[[.05]*3,[60]*3,150,20,20],2),np.full(X0.size,8.)],loss='soft_l1',max_nfev=1500)
        if best is None or s.cost<best.cost: best=s
        print(d1,d2,round(s.cost,1))
    s=best; r=res(s.x,1); X=s.x[18:].reshape(-1,3); cv=np.linalg.pinv(s.jac.T@s.jac); sd=np.sqrt(np.diag(cv))[18:].reshape(-1,3)
    for c,O,q in ((s.x[:9],A,r[0]),(s.x[9:18],B,r[1])): print('cam',c[3:].round(0),'rms',np.sqrt((q**2).sum(1).mean()).round(1))
    for i,n in enumerate(N): print(f'{n:4s}',X[i].round(1),'+-',sd[i].round(1),'model',X0[i],'d',(X[i]-X0[i]).round(1),'res',r[0][list(A).index(n)].round(0) if n in A else '',r[1][list(B).index(n)].round(0) if n in B else '')
    pickle.dump((s.x[:18],dict(zip(N,X)),dict(zip(N,sd))),open('hb.pkl','wb'))
