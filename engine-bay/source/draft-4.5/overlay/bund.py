"""three photos from below solved together: cameras plus places of the shared points; the points start from the axle carrier and may move against a prior"""
import sys;sys.path.insert(0,'work')
import numpy as np
from tri2 import pr
from scipy.optimize import least_squares
from drcam import lookb
U0=np.load('work/camun.npy');L0=np.load('work/camlf.npy')
WH=[(1466,1100),(1466,1100),(2936,1427)]
l=lambda X,Y:(400+X/2,250+Y/2)
u=lambda X,Y:(440+X/3,80+Y/3)
# name: start, sigma, un, lf, dr
T={'plate L in':((133,69,141),(5,5,8),(905,379),l(1480,347),(937,135)),'plate R in':((-133,69,141),(5,5,8),(667,379),l(475,365),(1772,66)),
'plate L out':((221,62,162),(8,8,12),(977,362.5),l(1795,255),(720,130)),'plate R out':((-221,62,162),(8,8,12),(593.5,361.5),l(160,283),(2053,29)),
'hole L':((110,43,149),(2,3,4),(885,349),l(1415,240),(1045,205)),'hole R':((-110,43,149),(2,3,4),(688,349),l(560,258),(1702,157)),'hole mid':((0,44,149),(2,3,4),(786,356.5),l(983,268),(1361,156)),
'plate hole L':((178,55,152),(30,30,30),(944.5,361),None,(833,163)),'plate hole R':((-178,55,152),(30,30,30),(626,360),None,(1930,81)),
'rack bolt L':((120,-10,160),(30,30,40),(894,307.5),None,(1070,304)),'rack bolt R':((-120,-10,160),(30,30,40),(680,308),None,(1733,260)),
'joint L':((336,40,215),(8,8,14),None,None,(473,213)),'joint R':((-336,40,215),(8,8,14),None,None,(2430,59)),
'brk R out':((-420,339,201),(6,6,10),u(105,1300),None,None),'brk R in':((-387,339,201),(6,6,10),u(168,1298),None,None),'brk L in':((387,339,201),(6,6,10),u(1848,1310),None,None),'brk L out':((420,339,201),(6,6,10),u(1912,1312),None,None),
'mount eye':((-80,-190,300),(80,80,80),(702,144),None,(1707,438)),'pan bolt':((-70,-180,300),(80,80,80),(721,152),None,(1665,422)),'rack tab':((80,-90,180),(60,60,60),(866.5,240),None,(1226,404)),
}
N=list(T);X0=np.array([T[n][0] for n in N],float);SG=np.array([T[n][1] for n in N],float)
def unpack(q):return [q[:8],q[8:16],q[16:24]],q[24:].reshape(-1,3)
def run(f0=2100,e0=(-60,150,-480),kd=False,loss='soft_l1'):
    d0=np.r_[f0,lookb(e0,(0,-60,200)),e0,0.];q0=np.r_[U0[:8] if len(U0)>7 else np.r_[U0,0],L0[:8] if len(L0)>7 else np.r_[L0,0],d0,X0.ravel()]
    sc=[2.,2.5,4.]
    def r(q):
        C,X=unpack(q);o=[]
        for k in range(3):
            v=C[k].copy();v[7]=v[7] if (k==2 and kd) else 0
            I=[i for i,n in enumerate(N) if T[n][2+k] is not None];p=pr(v,X[I],*WH[k]);o.append(((p-np.array([T[N[i]][2+k] for i in I]))/sc[k]).ravel())
        o.append(((X-X0)/SG).ravel());o.append([C[2][7]*20,(C[2][0]-2200)/600.]);return np.concatenate(o)
    s=least_squares(r,q0,x_scale='jac',loss=loss,max_nfev=600);return s,r
if __name__=='__main__':
    b=None
    for e0 in((-60,150,-480),(-60,-200,-500),(0,250,-300),(0,-500,-500)):
        s,_=run(e0=e0);C,X=unpack(s.x);print(e0,round(s.cost,1),'dr f',C[2][0].round(),'eye',C[2][4:7].round())
        if b is None or s.cost<b.cost:b=s
    C,X=unpack(b.x)
    for i,n in enumerate(N):
        o=[]
        for k in range(3):
            if T[n][2+k] is None:o.append('      -      ');continue
            v=C[k].copy()
            if k<2:v[7]=0
            d=pr(v,X[i:i+1],*WH[k])[0]-T[n][2+k];o.append('%5.1f %5.1f'%tuple(d))
        print('%-13s'%n,X[i].round(1),'moved',(X[i]-X0[i]).round(1),*o,sep='  ')
    print('un f eye',C[0][[0,4,5,6]].round(),'lf',C[1][[0,4,5,6]].round());np.save('work/camdr.npy',C[2]);np.save('work/camun2.npy',C[0])
