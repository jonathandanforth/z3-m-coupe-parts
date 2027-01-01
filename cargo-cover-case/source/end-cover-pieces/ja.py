import numpy as np
from fa import R as RIM,s as RS
import asm;from asm import *
import jt;from jt import *
seg=RIM[104:216];
# inward 3D direction on A: bent face near the corner, steep wall along the rest
t=np.gradient(seg,axis=0);t/=np.linalg.norm(t,axis=1)[:,None]
I=np.where((np.arange(len(seg))<50)[:,None],[-.66,-.45,-.6],[.12,-.35,-.93]);I=I-(I*t).sum(1)[:,None]*t;I/=np.linalg.norm(I,axis=1)[:,None]
from scipy.ndimage import gaussian_filter1d;I=gaussian_filter1d(I,5,axis=0);I/=np.linalg.norm(I,axis=1)[:,None]
S['A_x']=dn((seg,I));e['A_x']=(seg,I)
b,ib=rsm(*e['E_rear']);n=min(len(b),len(seg))
for d in (1,-1):
    for w in (0,3,6):
        Rr,tt,er,an=fit(b[:n],ib[:n],seg[::d][:n],I[::d][:n],w);print(d,w,'rms %.2f ang %.1f'%(er,an),'up %.2f'%Rr[2,2])
        if d==1 and w==3: r0=(Rr,tt)
P=np.load('Q.npy',allow_pickle=True).item();P['A']=np.r_[Ro.from_matrix(r0[0]).as_rotvec(),r0[1]]
for w in (1.,3.):
    Q=run([('E_rear','A_x')],['A'],P,wi=w)
np.save('Qa.npy',Q,allow_pickle=True)
from vis import M,show
T=lambda n:((Ro.from_rotvec(Q[n][:3]).as_matrix()@M[n][0].T).T+Q[n][3:],M[n][1])
show({n:T(n) for n in 'AECBD'},'ja.png',[((0,0,1),(0,1,0)),((-1,-.3,.4),(0,0,1)),((.2,-1,.3),(0,0,1)),((.8,.8,.5),(0,0,1))])
