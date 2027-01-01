import numpy as np
from ba import *
_p=np.load('/home/user/w/ba.npy');Q,_m,_d,_X=unpack(_p)
_N=np.array([1,_m[1],_m[2]]);_N/=np.linalg.norm(_N);_y=np.array([0,1.,0]);_y-=_y@_N*_N;_y/=np.linalg.norm(_y);RR=np.array([_N,_y,np.cross(_N,_y)])
_c=np.array([_m[0],-200,700.]);SH=np.array([0,-195,740.])
W=lambda P:(np.asarray(P)-_c)@RR.T+SH      # old -> car
IW=lambda P:(np.asarray(P)-SH)@RR+_c
CI={'103':0,'104':1,'105':2,'107':3}
def pj(c,P):return cam(Q[CI[c]],np.atleast_2d(IW(P)))
def tri(**o):
    o={k[1:]:np.array(v,float) for k,v in o.items()}
    best=None
    for x0 in((0,0,650),(300,200,700),(-300,200,700),(0,-400,600)):
        r=least_squares(lambda x:np.concatenate([(pj(c,x)[0]-p) for c,p in o.items()]),x0)
        if best is None or r.cost<best.cost:best=r
    return best.x,np.sqrt(2*best.cost/len(o))
def at(c,p,ax,val):
    """point on photo ray where coordinate ax == val"""
    r=least_squares(lambda x:np.r_[pj(c,x)[0]-p,x[ax]-val],[0,0,650]);return r.x
