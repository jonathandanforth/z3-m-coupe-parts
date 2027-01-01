import numpy as np,json,pickle
from pods import yb,zb,SM,pad
from glass import air
M=np.array(json.load(open('seat.json'))); T=lambda P:P@M[:,:3].T+M[:,3]
wd=lambda x:np.interp(np.abs(x),[0,300,400,480,535,560,598],[36,32,28,25,22,20.5,12])
dr=lambda x:np.interp(np.abs(x),[0,100,200,300,480,548,598],[17,17,17,17,15,12.5,7])
if __name__=='__main__':
    print('SM air',[(q[:2].round().tolist(),round(air(T(q[None]))[0],1)) for q in SM[::10]])
    for x in(0,60,120,200,260,300,350,400,440,480,500,520,535,548,560,575,585,598):
        w,D=wd(x),dr(x); o=[]
        for f in(0,.1,.25,.5,.75,1): P=T(np.array([[x,yb(x)-1.2-f*w,zb(x)-D*f**.9]])); o.append(air(P)[0])
        print(x,'front',P[0].round(0),'joint y',round(float(yb(x))),'pad z err',round(float(pad.ev(np.array([x]),np.array([-yb(x)]))[0,2]-zb(x)),1),'air',np.round(o,1))
