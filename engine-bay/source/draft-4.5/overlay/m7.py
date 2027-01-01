import sys;sys.argv=['x'];sys.path.insert(0,'work')
from ov5 import *
from m6 import pr,c,R
from ef2 import W,loc,Fw,Q,H
from scipy.optimize import brentq
W1=lambda l:np.ravel(W(*l))
def rayd(p):
    x,y=(p[0]-c[8])/c[0],(p[1]-c[9])/c[0];a,b=x,y
    for _ in range(30):k=1+c[7]*(a*a+b*b);a,b=x/k,y/k
    return c[4:7],R.T@np.array((a,b,1.))
def ray5(p):
    e=-R5.T@T5+np.array((234-.6*G,112.7,-60.3));d=R5.T@np.array([(p[0]-768)/F5,(p[1]-1024)/F5,1.]);return W1(e),d[0]*Fw+d[1]*Q+d[2]*H
def tri(pd,p5):
    a,u=rayd((1050+pd[0]/1.2,pd[1]/1.2));b,v=ray5(p5);u=u/np.linalg.norm(u);v=v/np.linalg.norm(v);A=np.c_[u,-v];t=np.linalg.lstsq(A,b-a,rcond=None)[0];P,Q_=a+t[0]*u,b+t[1]*v;return (P+Q_)/2,np.linalg.norm(P-Q_)
def show(n,l):print(n,'dru crop',((pr(W1(l))[0]-(1050,0))*1.2).round(0),'ph5',px5(l)[0].round(0))
for n,l in(('hole',(234,-83,-68)),('hole',(167,-110,-68)),('hole',(105,-112,-68)),('hole',(234,-21,-68)),('hole near',(179,113,-68)),('hole near',(135,113,-68)),('hole',(73,113,-68)),('hole front',(234,41,-68)),('hole front',(234,104,-68))):show(n,l)
P,g=tri((605,585),(152,1604));print('stub',P.round(0),'gap',g.round(1),'loc',loc(P[None]).round(0))
for i,q in enumerate((0,20,40,60,80)):
    pass
