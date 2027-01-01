exec(open('back.py').read().split("b1,b2_=fit")[0].replace('from gs import *','from gs import *\nimport sys'))
import pickle
from scipy.interpolate import BSpline
import gcad0 as G
sf=pickle.load(open('surf.pkl','rb')); ev=lambda c,y,z:float(BSpline(G.KZ,BSpline(G.KY,c,3)(y),3)(z)); Fz=lambda y,z:ev(sf['cF'],y,z)
b=np.load('back.npz'); pr=lambda q,X:cam(q[6]*1000,q[:3],q[3:6]*100,np.atleast_2d(X)@MX,c0)
T2=T[(T[:,1]<790)]; A=[V1,V2]; Q0=np.r_[b['Q1'],b['Q2'],6.,3.]
tp=[np.array([[109,20.6],[140,42],[220,128],[300,208]]),np.array([[60,74.4],[89.6,79],[180,117],[283,159.4],[340,182]])]
lp=[np.array([[140,118],[200,185],[250,241]],float),np.array([[115,152],[200,190],[300,235]],float)]
def f(q,full=0):
    r=[]
    for i,(v,qq) in enumerate(((V1,q[:7]),(V2,q[7:14]))):
        r.append(np.concatenate([pr(qq,p)[0]-np.array(u) for u,p in v['c'][:2]])); r.append(dist(tp[i],pr(qq,T2-[q[14],0,0]))); r.append(dist(lp[i],pr(qq,L-[q[15],0,0]))); r.append(dist(np.array(v['r'],float),pr(qq,R))); r.append((pr(qq,B_)[0]-np.array(v['c'][2][0]))*.6)
    r.append([(q[6]-.9)/.1,(q[13]-.9)/.1,(q[14]-7)/5,(q[15]-4)/4]); return r if full else np.concatenate(r)
s=least_squares(f,Q0); print('cost',round(s.cost,1),'f',s.x[[6,13]].round(3),'flanges top/bottom',s.x[14:].round(1)); [print(a.round(1).tolist()) if hasattr(a,'round') else None for a in f(s.x,1)]
Qa,Qb=s.x[:7],s.x[7:14]; np.savez('back2.npz',Qa=Qa,Qb=Qb,fl=s.x[14:])
ref=lambda y:779.5+(y-330)*(816-779.5)/480
# post tops, centre of the top plate, in both photos
top={'U1':((128,32),(80,76)),'U2':((240,147),(239,142.4)),'U3':((311,208.4),(333,170.4)),'L1':((117,68.4),(83,118.4)),'L2':((184,143),(182,164.4)),'L3':((266,234.4),(300,215))}
for k,(a,b_) in top.items():
    E=T if k[0]=='U' else L; i=np.argsort(E[:,1]); sg=-1 if k[0]=='U' else 1
    def Xq(q): return np.array([np.interp(q[0],E[i,1],E[i,0])-q[1],q[0],np.interp(q[0],E[i,1],E[i,2])+sg*7+q[2]])
    g=lambda q:np.r_[pr(Qa,Xq(q))[0]-a,pr(Qb,Xq(q))[0]-b_,q[2]/2.]
    m=min((least_squares(g,[y0,15,0]) for y0 in(380,560,740)),key=lambda s:s.cost); print(k,'y,height behind edge,dz',m.x.round(1),'x-ref',(Xq(m.x)[0]-ref(m.x[0])).round(1),'res',m.fun.round(1))
# slots: read on the back of the land, z about the bar's centreline
zb=np.poly1d(np.polyfit(np.load('gillshape.npz')['yy'],np.load('gillshape.npz')['bar'][:,12,2],4)); ys=np.linspace(372,800,800)
def onl(p,dz): X=np.array([[Fz(y,float(zb(y)+dz))-4,y,float(zb(y)+dz)] for y in ys]); D=np.hypot(*(pr(Qb,X)-p).T); k=D.argmin(); return ys[k].round(0),D[k].round(1)
S=dict(m1=((325,290),(395,317)),m2=((415,310),(500,348)),m3=((575,385),(682,440)),m4=((755,497),(838,537)),m5=((860,522),(1045,625)),m6=((1205,685),(1287,717)),u1=((360,262),(422,288)),u2=((520,342),(580,366)),u3=((785,465),(862,500)),l1=((490,380),(540,402)),front=((150,240),(275,280)),rear=((1340,770),(1490,825)),pocketL=((1320,655),(1320,730)))
for k,(a,c) in S.items():
    print(k,[min(((*onl(np.array([(200+x)/5,(300+y)/5]),dz),dz) for dz in range(-20,21,2)),key=lambda t:t[1]) for x,y in(a,c)])
