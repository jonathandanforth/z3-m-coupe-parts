import sys;sys.path[:0]=['work','project/w/s2']
import numpy as np
sys.path.remove("work");sys.path.append("work")
from tri2 import cam
from ef2 import O,Fw,Q,H
CC=dict(R=('project/w/s2/camr2p.npy',384,205,2.52,0),T=('work/camtdvp.npy',1170,336,2.14,1278))
def hit(k,x,y,h,raw=False):
    f,x0,y0,s,off=CC[k];F,R,e,pp=cam(f)
    p=np.array((x,y),float)*(1 if raw else 1.3844)
    if not raw:p=np.array((x0,y0))+(p-(0,off))/s
    d=np.r_[(p-pp)/F,1.]@R;eL=np.array(((e-O)@Fw,(e-O)@Q,(e-O)@H));dL=np.array((d@Fw,d@Q,d@H));t=(h-eL[2])/dL[2];return (eL+t*dL).round(1)
if __name__=='__main__':
    for k,L in(('R',[(300,635),(300,500),(300,385),(300,278),(300,185),(300,105)]),('T',[(300,1685),(300,1525),(300,1375),(300,1240),(300,1120),(300,1015)])):
        for p in L:print(k,p,hit(k,*p,362))
        F,R,e,pp=cam(CC[k][0]);print('eye',((e-O)@Fw).round(),((e-O)@Q).round(),((e-O)@H).round())
    Z=np.load('work/scanman.npz');from scipy.interpolate import RegularGridInterpolator as RG
    fB=RG((Z['V'],Z['U']),Z['B'],bounds_error=False,fill_value=np.nan)
    def onmodel(k,x,y):
        lo,hi=200.,420.
        hs=np.arange(420,150,-1.);P=np.array([hit(k,x,y,h) for h in hs]);b=fB(np.c_[P[:,1],P[:,0]]);i=np.where(b>=hs)[0];return P[i[0]] if len(i) else None
    print('ray on model surface');
    for k,L in (('R',[(300,635),(300,500),(300,385),(300,278),(300,185),(300,105)]),('T',[(300,1685),(300,1525),(300,1375),(300,1240),(300,1120),(300,1015)])):
        for p in L:print(k,p,onmodel(k,*p))
