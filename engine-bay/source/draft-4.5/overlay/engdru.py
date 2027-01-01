"""camera of the dark red car seen from the engine: points on the engine itself (pan bolts, boss, toothed ring) decide the pose, the carrier based camera is only a weak start"""
import sys;sys.path[:0]=['work']
import numpy as np
from ef2 import W,loc,Fw,Q,H
from tri2 import cam
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as Ro
f,R,e,pp=cam('work/camdru.npy');C0=np.array((0,-150.,260.))
def T(v,X):return (np.atleast_2d(X)-C0)@Ro.from_rotvec(v[:3]).as_matrix().T+C0+v[3:6]*100
def px(v,X):c=(T(v,X)-e)@R.T;return pp+f*c[:,:2]/c[:,2:]
TT=np.array([(1400,588),(1424,597),(1452,603),(1475,607.5),(1500,612),(1523,612),(1548,610),(1572,608),(1595,602),(1617,597),(1641,586),(1655,579)],float)
PT=dict(boltA=((167,-110,-85.),(1655,428)),boltB=((234,-83,-85.),(1625,540)),boss=((188,-85,-109.),(1537,487)))
def res(v,full=False):
    r=[]
    for k,(m,p) in PT.items():
        if k in USE:r.append((px(v,W(*m))[0]-p)/3.)
    a=v[6]-np.radians(6)*np.arange(len(TT));X=W(np.full(len(a),271.),96.8*np.sin(a),-96.8*np.cos(a));r.append(((px(v,X)-TT)/(4. if 1 else 1)).ravel()/1.5)
    return np.r_[np.concatenate([np.ravel(x) for x in r]),v[:3]/np.radians(2.5),v[3:6]*100/40]
def solve(use):
    global USE;USE=use;best=None
    for a0 in np.radians(np.arange(-6,70,6)):
        s=least_squares(res,np.r_[np.zeros(6),a0]);best=s if best is None or s.cost<best.cost else best
    return best
if __name__=='__main__':
    for use in(['boltA','boltB','boss'],['boltA','boss'],['boltA','boltB']):
        s=solve(use);v=s.x;print(use,'cost %.2f'%s.cost,'rot',np.degrees(v[:3]).round(2),'shift',(v[3:6]*100).round(1),{k:(px(v,W(*m))[0]-p).round(1).tolist() for k,(m,p) in PT.items()})
        a=v[6]-np.radians(6)*np.arange(len(TT));X=W(np.full(len(a),271.),96.8*np.sin(a),-96.8*np.cos(a));print('  ring',(px(v,X)-TT).round(1).tolist())
        np.save('work/engdru.npy',v) if use==['boltA','boltB','boss'] else 0
