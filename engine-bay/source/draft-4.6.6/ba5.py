import sys; sys.path[:0]=['work']
import numpy as np, arm_ba as ba
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as Ro
from lo import CARV,L
A0=L(np.array([[0,0,0.]]))[0]; EX=lambda v:L(np.array([v],float)*1000)[0]-A0
UP=EX((0,0,1));UP/=np.linalg.norm(UP)
def car(X):return CARV(np.atleast_2d(X))-[0,0,10]           # local -> master
def loc(Y):return L(np.atleast_2d(Y)+[0,0,10.])
B=dict(P1=(0,0),P2=(102.5,0),P3=(102.6,44.7),P4=(.9,44.3)); OFF=np.array([-110.,116.4,-44.5])
# seat face: c1 outer rear, c2 inner rear, c3b inner front, c4b outer front; c4t upper corner of the thin plate; M centre of the slot
SO={1:dict(c4b=(1646,432),c1t=(1500,266),c4t=(1664,410)),2:dict(c4b=(1575,566)),3:dict(c1=(56,876),c2=(250,706),c3b=(402,852),c4b=(206,1076),M=(234,862))}
TGT=loc((327.1,99.7,239.))[0]
def U(x,n0):
    cams,P,n,ts,k=ba.unpack(x[:n0]); q=x[n0:-7].reshape(-1,3)
    for a,v in zip(('c1','c2','c3b','c4b','M'),q): P[a]=v
    N=np.cross(P['c2']-P['c1'],P['c4b']-P['c1']);N/=np.linalg.norm(N);N=N if N@UP>0 else -N;P['c4t']=P['c4b']+N*x[-7]*10;P['c1t']=P['c1']+N*x[-7]*10
    return cams,P,n,ts,N
def make(SB,target,pads=B,hm=None):
    def res(x,full=False):
        n0=len(x)-22
        for i,c in enumerate((1,2,3)): ba.PP[c]=x[-6+2*i:][:2]*100
        r=ba.res(x[:n0]); cams,P,n,ts,N=U(x,n0); r=list(r); nm=[]
        for c in SO:
            for m,uv in SO[c].items():
                p,z=ba.proj(cams[c],c,P[m]); r+=list((p[0]-uv)/5); nm.append((c,m,*(p[0]-uv).round(1)))
        # photo 2: lower edge of the seat c4b-c3b runs along the line (1575,566)-(1530,632)
        p,z=ba.proj(cams[2],2,P['c3b']);d=np.array([1530-1575,632-566.]);d/=np.linalg.norm(d);e=p[0]-(1575,566);r.append((e[0]*d[1]-e[1]*d[0])/5);nm.append((2,'c3 line',round((e[0]*d[1]-e[1]*d[0]),1),0))
        for a in pads: r+=list((P[a][[0,2]]-pads[a])/SB)
        r.append((P['c3b']-P['c1'])@N/.7);r.append((P['M']-P['c1'])@N/.3)
        e1=P['c2']-P['c1'];e2=P['c4b']-P['c1'];e3=P['c3b']-P['c4b']; r+=list((e3-e1)/3); r.append(e1@e2/np.linalg.norm(e1)/np.linalg.norm(e2)*25);r.append((x[-7]-.5)/.15)
        if target:
            M=P['M']+OFF; v=TGT-M; h=-v@N; r+=list((v+N*h)/3.); 
            if hm: r.append((h-hm[0])/hm[1])
        r+=list(x[-6:]/1.)
        return r if not full else nm
    return res
def run(res,x0,lab):
    s=least_squares(res,x0,loss='soft_l1',max_nfev=400,x_scale='jac');x=s.x;n0=len(x)-22;cams,P,n,ts,N=U(x,n0);nm=ba.res(x[:n0],True)[0]+res(x,True);e=np.array([[a[2],a[3]] for a in nm])
    print('##',lab,'cost',round(s.cost,2),'rms(900px)',(np.sqrt((e**2).sum(1).mean())/2).round(2),'bad',[a for a in nm if max(abs(a[2]),abs(a[3]))>9]);M=P['M']+OFF;v=TGT-M;h=-v@N
    nc=lambda q:(car(M+q*100)-car(M))[0].round(1)
    print('   P2',P['P2'].round(1),'P3',P['P3'].round(1),'P4',P['P4'].round(1),'P5',P['P5'].round(1),'f',[round(cams[c][2]) for c in cams],'pp',(x[-6:]*100).round(0));print('   seat in car',car(M)[0].round(1),'normal',nc(N),'tab normal',nc(n),'seat size',np.linalg.norm(P['c2']-P['c1']).round(1),np.linalg.norm(P['c4b']-P['c1']).round(1),'| mount height',h.round(1),'miss',(np.linalg.norm(v+N*h)).round(1),'T1',P['T1'].round(1),'T2',P['T2'].round(1),'ts',np.round(ts,1));return x
if __name__=='__main__':
    x1=np.load('xa.npy');q0=np.array([[20,118,-60],[50,118,-75],[50,150,-85],[20,150,-70],[35,132,-72]],float)
    x0=np.r_[x1,q0.ravel(),.5,np.zeros(6)]
    a=run(make(1.0,False),x0,'pads A, free');np.save('x5a.npy',a)
    b=run(make(1.0,True),a,'pads A, seat above the crossmember hole');np.save('x5b.npy',b)
    c=run(make(50,False),a,'pattern free')
    d=run(make(50,True,hm=(73,12)),b,'pattern free, crossmember');np.save('x5d.npy',d)
