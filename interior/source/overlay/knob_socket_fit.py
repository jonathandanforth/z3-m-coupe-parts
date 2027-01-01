import sys
exec(open('dep2.py').read().split("for dt in((0,0)")[0])
from scipy.optimize import least_squares
bar=np.array([(60,59.5),(80,55),(100,50.5),(118,48),(124,69),(105,74),(80,80.5),(45,88)],float)+[x0,y0]
def fit(zb,zf,r=None):
    def res(x,full=False):
        RR=Q.from_euler('xy',x[:2],degrees=True).as_matrix()@R; X=ex(bar,zb,RR)[:,:2]; an=np.radians(x[2]); n_=np.array([-np.sin(an),np.cos(an)]); o=X@n_; A=ex(arc,zf,RR)[:,:2]; rr=np.hypot(*A.T)
        if full: return o,rr
        return np.r_[o[:4]+x[3],o[4:]-x[3],(rr-(x[4] if r is None else r))]
    s=least_squares(res,[0,0,166.7,1.4,7.]); o,rr=res(s.x,True); return s,o,rr
for zb in(46,48,50):
    for zf in(48,52,56,59,62): 
        s,o,rr=fit(zb,zf); print('bar',zb,'floor',zf,'tilt change',s.x[:2].round(2),'angle',s.x[2].round(1),'bar width',(2*s.x[3]).round(2),'bore radius',s.x[4].round(2),'rms',np.sqrt(np.mean(s.fun**2)).round(3))
