import sys
from gs import *
z=np.load('gC.npy'); o,P,S,kn=model(z); V=views(z); ref=lambda y:779.5+(y-330)*(816-779.5)/480
H={'H1':([(872.5,645),(905,680),(945,720)],[(900,1108),(917,1127),(967,1154),(992,1158)],[(486,652,4),(490,643,6),(497,635,8),(502,629,10)]),
'H2':([(1206,650),(1245,685),(1295,727)],[(1149,1062),(1169,1087),(1201,1108)],[(548,650,4),(553,643,6),(560,637,8),(567,632,9)]),
'H3':([(1570,650),(1600,675),(1650,715)],[(1358,1028),(1378,1042),(1410,1060)],[(614,652,3),(620,645,5),(627,640,7),(635,635,8)])}
OUT={}
for k,(a,b,p) in H.items():
    a,b=np.array(a,float),np.array(b,float); p0=np.array(p,float)
    def f(q,full=0):
        Q=q.reshape(-1,3); c=crv(Q,30); X=np.c_[c[:,2]+ref(c[:,0]),c[:,0],c[:,1]]; d1,d2=dist(a,V['1'](X)),dist(b,V['2'](X)); return (d1,d2,Q) if full else np.r_[d1/1.5,d2/2,(np.diff(Q,2,axis=0)/3).ravel(),((Q-p0)[:,0])/15,(Q-p0)[:,2]/10,(Q-p0)[[0,-1],1]/1.5]
    s=least_squares(f,p0.ravel()); d1,d2,Q=f(s.x,1); OUT[k]=Q; print(k,d1.round(1),d2.round(1),Q.round(1).tolist())
np.savez('feet.npz',**OUT)
