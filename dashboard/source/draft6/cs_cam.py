from ovl import *
import skp,pickle
S=skp.C
M=dict(GL=(65.2,1150.2,570.5),GM=(0,1150.2,570.5),GR=(-65.2,1150.2,570.5),HL=(65.2,1129.5,633.3),HM=(0,1129.5,633.3),PBL=tuple(S['PBL']),PBR=tuple(S['PBR']),RS1=tuple(S['RS1']),RS10=tuple(S['RS10']))
U=dict(GL=(746,490),GM=(460,733),GR=(135,1065),HL=(560,70),HM=(195,262),PBL=(962,578),PBR=(82,1485),RS1=(1062,1075),RS10=(1428,1068))
M={k:(-v[0],v[1],v[2]) for k,v in M.items()}   # right-hand-drive car: the console is mirrored
best=None
for third in('RS2','RS3'):
    K=list(U)+['T']; X=[M[k] for k in U]+[(-S[third][0],*S[third][1:])]; Y=[U[k] for k in U]+[(929,1887)]; w=[1,1,.5,.3,.3,.7,.7,1,1,1]
    for up in((.7,-.7,.3),(.3,-1,0)):
        p,e,mm=solve(X,Y,(1536,2048),(-60,1400,950),(0,1190,560),1500,up=up,w=w); print(third,up,'f',p[6].round(),'pos',p[3:6].round(),'err mm',dict(zip(K,mm.round(1))))
        if best is None or (e*w).sum()<best[0]: best=((e*w).sum(),p)
pickle.dump(best[1],open('work/ov/cs_cam.pkl','wb')); print(best)
