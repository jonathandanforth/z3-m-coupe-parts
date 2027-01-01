import numpy as np
from scipy.spatial.transform import Rotation as Ro
import jt;from jt import *
from vis import M
Q=np.load('Qa.npy',allow_pickle=True).item()
def TA(n,P): return (Ro.from_rotvec(Q[n][:3]).as_matrix()@np.atleast_2d(P).T).T+Q[n][3:]
def raw(P): P=np.atleast_2d(P);return np.c_[P[:,1],P[:,0],-P[:,2]]   # left side: X outboard, Y rear, Z up
pts={}
from ed import rs
def add(k,n,picks,z=None):
    p=np.array(picks,float);q=lift(n,p) if z is None else np.c_[px(p,z),z];pts[k]=raw(TA(n,q))
add('in_E','E',[(145,68.7),(160,69.3),(175,70),(190,70.8),(201,71.5)])
add('in_B','B',[(116.8,94.3),(115,107),(113,120),(111,135)]);
add('end_B','B',[(109.3,150),(105,154.5),(98,155.3),(85,155),(78,157.5),(71,161),(63,157.7),(55,154),(47,149.5),(39.8,145.3)],[12,13,12.5,12.5,15,17,14,11,8,5.5])
add('end_D','D',[(185.3,36.8),(187,32.5),(191,27),(198,23.7),(206,23)])
add('out_C','C',[(165.3,34.5),(150,47.5),(131.8,62)])
add('out_E','E',[(190,169),(170,172.3),(150,175),(125,178.5)])
if __name__=='__main__':
    # level: roof inboard half horizontal, inboard lip along Y
    g=np.array([(x,y) for x in range(155,192,6) for y in range(74,98,4)],float);r=raw(TA('E',np.c_[g,F['E'](g)]))
    gb=np.array([(x,y) for x in range(66,110,6) for y in range(104,132,5)],float);rb=raw(TA('B',np.c_[gb,F['B'](gb)]))
    al=np.vstack([r,rb]);c=al.mean(0);n=np.linalg.svd(al-c)[2][2];n*=np.sign(n[2]);print('roof plane rms %.2f'%((al-c)@n).std())
    lp=np.vstack([pts['in_E'],pts['in_B']]);d=np.linalg.svd(lp-lp.mean(0))[2][0];d*=np.sign(d[1]);d-=n*(d@n);d/=np.linalg.norm(d)
    W=np.array([np.cross(d,n),d,n]);print('det',np.linalg.det(W))
    o=np.array([0,0,0.]);f=lambda P:(P-c)@W.T
    x0=f(lp)[:,0].mean();o=np.array([x0,f(pts['end_B'])[:,1].max(),0])
    np.savez('W.npz',W=W,c=c,o=o)
    np.set_printoptions(precision=1,suppress=True)
    for k,v in pts.items(): print(k);print(f(v)-o)
    from fa import P as AP,z as az
    from asm import px
    a=f(raw(TA('A',np.c_[px(AP,az),az])))-o;print('A rim');print(np.c_[AP,a])
    for nm,p,zz in (('clipL',[(145,86),(147.5,108),(155,86),(153,113)],[14,17,14,13]),('clipR',[(190,99),(192.5,130),(202,104),(207.5,127)],[13,13,15,17]),('tab',[(165.5,161),(186,158.5),(168.5,170),(183,168)],[15,15,15,14])):
        p=np.array(p,float);print(nm);print(f(raw(TA('E',np.c_[px(p,np.array(zz,float)),zz])))-o)
