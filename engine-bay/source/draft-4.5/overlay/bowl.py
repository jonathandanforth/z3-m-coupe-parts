import sys;sys.path.insert(0,'work')
import numpy as np
from altcam import pj
from scipy.optimize import least_squares
q=np.load('work/camalt1.npy')[:7]
px=np.array([(500,860),(494,905),(480,945),(460,978),(432,1008),(400,1032),(370,1049),(340,1058),(290,1055),(240,1051)],float)
t=np.linspace(0,2*np.pi,721)
def ring(c,R):return np.c_[c[0]+R*np.cos(t),c[1]+R*np.sin(t),np.full(721,c[2])]
def d(c,R):
    p=pj(q,ring(c,R));o=[]
    for u in px:i=np.argmin(((p-u)**2).sum(1));o.append(np.linalg.norm(p[i]-u)*np.sign((p[i]-u)@(p[i]-pj(q,[c])[0])))
    return np.array(o)
for R in(48,50,51.5,53):
    for sl in(0.,.04):
        s=least_squares(lambda z:d((55-.0*(672-z[0]),-171.5+sl*(672-z[0]),z[0]),R),[560]);print(R,sl,'Z',s.x.round(1),d((55,-171.5+sl*(672-s.x[0]),s.x[0]),R).round(1))
s=least_squares(lambda v:np.r_[d((v[0],v[1],v[2]),50),(v[0]-55)/3,(v[1]+168)/3],[55,-168,560]);print(s.x.round(1),d(s.x,50).round(1))
