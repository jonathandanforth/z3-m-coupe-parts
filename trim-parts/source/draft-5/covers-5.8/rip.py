import trimesh,numpy as np
from scipy.signal import savgol_filter as sg
def scan(k,zs,sgn):
    m=trimesh.load(f'cad/fine_{k}.stl'); u=np.arange(30,125,.5)
    for z in zs:
        o=np.c_[np.full(len(u),200.*sgn),u,np.full(len(u),z)]; d=np.tile([-sgn,0,0.],(len(u),1))
        loc,ir,_=m.ray.intersects_location(o,d,multiple_hits=True); x=np.full(len(u),np.nan)
        for p,i in zip(loc,ir): x[i]=np.nanmax([x[i],p[0]*sgn])
        for a,b in((30,70),(70,103),(103,125)):
            s=(u>=a)&(u<b)&np.isfinite(x)
            if s.sum()<25: print(k,z,a,b,'few'); continue
            c=np.polynomial.chebyshev.Chebyshev.fit(u[s],x[s],5); r=x[s]-c(u[s]); print(k,'z',z,(a,b),'x',x[s][[0,-1]].round(2),'rms from smooth curve',r.std().round(3),'max',np.abs(r).max().round(3),'at',u[s][np.abs(r).argmax()])
scan('upper',(17,20,24,30,40),1); scan('upper',(17,24,30,40),-1); scan('lower',(-20,-30,-40),1); scan('lower',(-52,-58),-1)
