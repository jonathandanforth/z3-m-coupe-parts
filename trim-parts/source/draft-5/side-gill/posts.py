from gs import *
z=np.load('gC.npy'); o,P,S,kn=model(z); ref=lambda y:779.5+(y-330)*(816-779.5)/480
b=np.load('back.npz'); Q1,Q2=b['Q1'],b['Q2']; c0=np.array([200,150.])
pr=lambda Q,X:cam(Q[6]*1000,Q[:3],Q[3:6]*100,X@MX,c0)
T,L=o['TF'],o['L']
top={'U1':((128,32),(80,76)),'U2':((240,147),(239,142.4)),'U3':((311,208.4),(333,170.4)),'L1':((117,68.4),(83,118.4)),'L2':((184,143),(182,164.4)),'L3':((266,234.4),(300,215))}
for k,(a,b_) in top.items():
    E=T if k[0]=='U' else L
    sgn=-1 if k[0]=='U' else 1
    f=lambda q:np.r_[(pr(Q1,X(q)[None])[0]-a),(pr(Q2,X(q)[None])[0]-b_),q[2]/3]
    def X(q):
        i=np.argsort(E[:,1]); ze=np.interp(q[0],E[i,1],E[i,2]); xe=np.interp(q[0],E[i,1],E[i,0]); return np.array([xe-q[1],q[0],ze+sgn*7+q[2]])
    best=min((least_squares(f,[y0,15,0]) for y0 in(380,560,740)),key=lambda s:s.cost); q=best.x
    print(k,'y',q[0].round(1),'height behind edge',q[1].round(1),'dz',q[2].round(1),'res',best.fun.round(1))
