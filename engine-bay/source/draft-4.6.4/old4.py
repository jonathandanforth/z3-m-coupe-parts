"""the formula surface of the inner fender (4.x), brought to the places of 4.6: T_old(side)(x,y), x counted outward"""
import sys,os,numpy as np
sys.path[:0]=['project/w/s2','project/w/cad3','project/w/s2/t46']
import panel4 as P4
from field46 import tps
_s=open('project/w/s2/panel4.py').read();_a=_s.index('def apron(sd):');_b=_s.index("    B=[(489.3,56.4,43)]",_a);_t=_s[_a:_b].replace('def apron(sd):','def apron_f(sd):').replace("show='tower top'","show=None").replace("show='flange'","show=None").replace("show='sloped front'","show=None")+"    return z,outer,PC\n"
for a in ("Z+=1.6*(1-smooth((c(568,-157)-8)/3));","Z+=1.*(1-smooth((c(668,-192)-12)/4)) if L else 1.*(1-smooth((c(677,-206)-15)/4))","Z+=1.2*(1-smooth((c(632,-222)-17)/4))"):
    assert a in _t,a;_t=_t.replace(a,"pass" if a.startswith("Z+=1.*(1-smooth((c(668") or a.startswith("Z+=1.2*(1-smooth((c(632") else "")
exec(_t,P4.__dict__)
def field(sd,xs,ys):
    """height at final places; also the final outline"""
    z,outer,PC=P4.apron_f(sd);s=1 if sd=='L' else -1
    x0=np.arange(340,724,1.5);y0=np.arange(-412,166,1.5);X,Y=np.meshgrid(x0,y0);Z=z(X,Y);Fz=np.maximum(PC['Fz'],PC['Rz'])*1.;P=np.c_[s*X.ravel(),Y.ravel(),Z.ravel()];d=tps(P)
    from scipy.interpolate import RectBivariateSpline as RB,RegularGridInterpolator as RG
    D=[RB(y0,x0,(d[:,i]*(s if i==0 else 1)).reshape(X.shape),s=0) for i in range(3)];zi=RB(y0,x0,Z,s=0);fi=RB(y0,x0,Fz,s=0)
    XF,YF=np.meshgrid(xs,ys);a,b=XF.copy(),YF.copy()
    for _ in range(8):a,b=XF-D[0].ev(b,a),YF-D[1].ev(b,a)
    T=zi.ev(b,a)+D[2].ev(b,a)
    F=fi.ev(b,a)+D[2].ev(b,a)
    o=np.array(P4.poly(outer,e=.01,mx=3));q=np.c_[o[:,0]+D[0].ev(o[:,1],o[:,0]),o[:,1]+D[1].ev(o[:,1],o[:,0])];return T,q,D,F
if __name__=='__main__':
    xs=np.arange(345,727,1.);ys=np.arange(-404,166,1.)
    for sd in 'LR':
        T,q,D,F=field(sd,xs,ys);np.savez(f'project/w/s4/old_{sd}.npz',xs=xs,ys=ys,T=T,q=q,F=F)
        g=lambda x,y:T[int(round(y-ys[0])),int(round(x-xs[0]))]
        print(sd,q.min(0),q.max(0))
        for y in(-300,-280,-256,-228,-199,-160,-106,-60,-37,0,35,80,130,158):print(y,' '.join(f'{x}:{g(x,y):.0f}' for x in(580,600,620,640,650,660,670,680,690,700,706,712)))
