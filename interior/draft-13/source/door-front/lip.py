"""Draft 13.7: numbers for the front end of the armrest's lip, fitted to the owner's scan of the open door (96 points between y 942 and 1038, z 404 to 500; rms 1.1 mm, was 3.1)."""
import sys; sys.path.insert(0,'work/w/build')
from fit import *
def res(p): return np.r_[make(p,Yp,Zp)-Hp,(p[:6]-np.r_[0,0,0,0,0,0])/3,np.diff(p[:6],2)/3,(p[6:12]-1.15)*3,np.diff(p[6:12])*2,(p[12:]-[2,4])/4]
r=least_squares(res,np.r_[np.zeros(6),np.full(6,1.15),2,4],diff_step=.02,max_nfev=25,bounds=(np.r_[-12*np.ones(6),.8*np.ones(6),0,-10],np.r_[6*np.ones(6),1.8*np.ones(6),12,16]),x_scale=np.r_[np.ones(6)*3,np.ones(6)*.3,4,6])
print(r.x.round(2).tolist()); e=make(r.x,Yp,Zp)-Hp; print('rms',np.sqrt(np.mean(e**2)).round(2),'max',abs(e).max().round(1)); np.save('par.npy',r.x)
h=make(r.x,YY,ZZ)
for j,z in enumerate(sz):
    if 400<=z<=524: print(int(z),' '.join(f'{h[j,i]:4.0f}' for i in range(len(sy))),'|',' '.join('  . ' if not np.isfinite(H0[j,i]) else f'{H0[j,i]:4.0f}' for i in range(len(sy))))
