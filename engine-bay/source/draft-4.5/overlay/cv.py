import sys;sys.path[:0]=['work','project/w/cad3/sheets']
from cover45 import *
from tduct import *
OT=np.array((5,7,0.));OR=np.zeros(3)
def on(v,c,p,u,off):
    s=least_squares(lambda q:pj(v,car((q[0],q[1],u))+off,c)-p,(60,0));return s.x.round(1)
def both(a,b,u):return on(r,CR,a,u,OR) if a else None,on(t,CT,b,u,OT) if b else None
def tri3(a,b):
    s=least_squares(lambda q:np.r_[pj(r,car(q),CR)-a,pj(t,car(q)+OT,CT)-b],(60,0,60));return s.x.round(1),s.fun.round(1)
