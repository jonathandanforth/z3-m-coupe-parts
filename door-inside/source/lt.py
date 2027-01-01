import sys; sys.path[:0]=['work/w']
import numpy as np
from scipy.spatial.transform import Rotation as R
z=np.load('work/w/ov/cams7_good.npz',allow_pickle=True)
def ray(k,px,py):
    p=z[k]; W,H=2048,1365
    if k=='c': px=W-1-px
    r=R.from_rotvec(p[:3]).inv(); C=r.apply(-p[3:6])+[740,1385,560]; d=r.apply([(px-W/2)/p[6],(py-H/2)/p[6],1.]); return C,d
P=dict(front_top=((350,215),(440,185)),front_bot=((250,525),(520,505)),rear_top=((635,265),(145,240)),steel_top_edge=((545,262),(225,222)),rear_bot=((530,570),(230,535)),
 tooth_front_bot=((447,418),(325,402)),tooth_rear_bot=((495,420),(262,408)),tooth_front_mid=((455,345),(315,350)),tooth_rear_mid=((508,360),(250,350)),
 tooth_lower_front=((410,425),(335,430)),tooth_lower_rear=((495,450),(262,432)),
 plate_in_bot=((505,550),(255,515)),plate_out_bot=((555,545),(215,520)),plate_in_top=((530,280),(228,245)),plate_out_top=((548,285),(188,245)),
 ramp_up_front=((335,430),(440,425)),ramp_up_rear=((490,460),(262,450)),ramp_lo_front=((268,518),(505,470)))
C0={}
for n,(c,b) in P.items():
    a=ray('c',1760+c[0]/5,700+c[1]/5); q=ray('b',150+b[0]/5,690+b[1]/5)
    A=np.c_[a[1],-q[1]]; s=np.linalg.lstsq(A,q[0]-a[0],rcond=None)[0]; X=(a[0]+a[1]*s[0]+q[0]+q[1]*s[1])/2; gap=np.linalg.norm(a[0]+a[1]*s[0]-q[0]-q[1]*s[1])
    at=lambda r,x:(r[0]+r[1]*(x-r[0][0])/r[1][0])[1:]
    o=np.array([14,9.5]); print(f'{n:18s} tri {(X+[0,14,9.5]).round(1)} miss {gap:.1f} | X680 c{(at(a,680)+o).round(1)} b{(at(q,680)+o).round(1)} | X700 c{(at(a,700)+o).round(1)} b{(at(q,700)+o).round(1)}')
for k in 'bc': a=ray(k,1000,650); print(k,a[0].round(0)); print(ray(k,1830,780)[1] if k=='c' else ray(k,210,760)[1])
