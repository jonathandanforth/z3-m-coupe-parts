import sys; sys.path[:0]=['work/ov','work/w']
from rect import *; from newsurf import Yn
def ray(n,s,x,z,Y=Yn):
    p,_=cc(n); q=np.array([x*s,float(Y(x,z)),z]); c=p[3:6].copy(); d=q-c; c[0]*=s; d[0]*=s; return c,d/np.linalg.norm(d)
def tri(L):
    A=np.zeros((3,3)); B=np.zeros(3)
    for c,d in L: M_=np.eye(3)-np.outer(d,d); A+=M_;B+=M_@c
    q=np.linalg.solve(A,B); return q,[np.linalg.norm((np.eye(3)-np.outer(d,d))@(q-c)) for c,d in L]
if __name__=='__main__':
    for z,a,b,c,e in ((600,614,613,613,622),(585,618,616.5,619.5,632),(570,617,617.5,625,641),(555,613,615,627,652),(540,607,608,626,663),(525,597,597,624,674)):
        q,m=tri([ray('z49a',-1,a,z),ray('z50b',1,b,z),ray('z23',-1,c,z),ray('z63',-1,e,z)]); print(z,q.round(1),'behind cover',round(q[1]-float(Yn(q[0],q[2])),1),np.round(m,1))
