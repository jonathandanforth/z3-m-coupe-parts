import ba5,ba6,numpy as np
from ba5 import *
NV=np.array([-.29,.06,.955]);NV/=np.linalg.norm(NV)
E0=np.array([323.2,92.3,237.7]);ba5.TGT=loc((E0+NV*74.2))[0]
r0=make(1.,False)
def res(x,full=False):
    r=r0(x,full)
    if full:return r
    c,P,n,ts,N=U(x,len(x)-22);v=(car(N*100)-car(np.zeros(3)))[0]/100
    return list(r)+list((v-NV)/.03)+list((P['M']+OFF-ba5.TGT)/1.)
x=run(res,np.load('x6_1_0.npy'),'final');np.save('x7.npy',x)
c,P,n,ts,N=U(x,len(x)-22)
for k,v in P.items():print(k,(v+OFF).round(1),car(v+OFF)[0].round(1))
