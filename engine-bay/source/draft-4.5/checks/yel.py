import sys,os,csv
sys.path.insert(0,'project/w/s2');sys.path.insert(1,'work/t2')
import numpy as np
from big import load
import reg_all
R=reg_all.allparts() if hasattr(reg_all,'allparts') else None
r=R if isinstance(R,dict) else {p['name']:p for p in R}
k=next(iter(r));print(k,r[k])
L='project/w/d3/light/';tot=0;todo=[]
for n,p in r.items():
    f=L+n+'.stl'
    if not os.path.exists(f):continue
    if p['color'].lower() not in('#e8c11c',):continue
    V,F=load(f);T=V[F];A=np.linalg.norm(np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]),axis=1)/2
    ex=int(np.maximum(np.ceil(A/70)-1,0).sum());print(n,len(F),'big',(A>70).sum(),'max',round(A.max()),'extra~',ex);tot+=ex
print('sum',tot)
