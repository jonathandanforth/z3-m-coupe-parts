import sys;sys.path.insert(0,'work')
from esec import *
G=3.;x0,y0=-800,-700;N=(540,480)
def hm(m,n):
    p,_=trimesh.sample.sample_surface(m,n,seed=1);i=((p[:,0]-x0)/G).astype(int);j=((p[:,1]-y0)/G).astype(int);k=(i>=0)&(i<N[0])&(j>=0)&(j<N[1]);H=np.full(N,-1e9);np.maximum.at(H,(i[k],j[k]),p[k][:,2]);return H
HS=hm(S,3000000)
import glob,os
if __name__=='__main__':
  for n in sys.argv[1:] or 'valve-cover coil-plate timing-cover intake-manifold oil-filler-cap fuel-rail cable-duct cable-duct-lid engine-cover-left engine-cover-right radiator expansion-tank-top front-panel camber-plate camber-plate-right strut-tower-left brake-reservoir-cap relay-box throttle-body steering-reservoir-cap coil-connectors injector-loom-channel air-meter fender-left fender-right'.split():
    f=f'project/w/d3/stl/{n}.stl'
    if not os.path.exists(f):print('no',n);continue
    m=trimesh.load(f);H=hm(m,300000);ok=(H>0)&(HS>0);d=(HS-H)[ok];j=np.nonzero(ok)[1]*G+y0;q=abs(d)<30;d=d[q];j=j[q]
    b=[(int(a),round(float(np.median(d[(j>=a)&(j<a+100)])),1)) for a in range(-600,700,100) if ((j>=a)&(j<a+100)).sum()>30];print(f'{n:22s} median {np.median(d) if len(d) else 0:6.1f}  by Y',b)
