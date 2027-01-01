import sys;sys.path[:0]=['work']
import numpy as np
from ef2 import W,loc
from tri2 import cam,ray
from engdru import TT,f,R,e,pp
from scipy.optimize import least_squares
D=cam('work/camdru.npy')
def pj(X):c=(np.atleast_2d(X)-e)@R.T;return pp+f*c[:,:2]/c[:,2:]
n=np.arange(len(TT))
def go(du=0.,free=True):
    def r(v,raw=False):
        a=v[2]-np.radians(6)*n;P=W(np.full(len(a),271.+du),96.8*np.sin(a)*v[3],-96.8*np.cos(a)*v[3])+np.array((v[0],0,v[1]))*10;d=pj(P)-TT;return d if raw else np.r_[d.ravel(),(v[3]-1)*(0 if free else 1e4)]
    b=None
    for a0 in np.radians(np.arange(0,70,8)):
        s=least_squares(r,[0,0,a0,1.]);b=s if b is None or s.cost<b.cost else b
    return b.x,r(b.x,True)
for du in(-10,0,10,25):
    for fr in(False,True):
        v,q=go(du,fr);print('u',271+du,'free R' if fr else 'R 96.8','shift X %.1f Z %.1f'%(v[0]*10,v[1]*10),'R',round(96.8*v[3],1),'rms px',np.sqrt((q**2).mean()).round(2),'max',abs(q).max().round(1))
