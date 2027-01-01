import sys;sys.path[:0]=['project/w/s2','work']
import os;os.chdir('project/w/s2')
import persp,numpy as np,pyvista as pv
from PIL import Image
I=[persp.shot(a,(-270,-315,690),18,(900,760),npz='car3.npz') for a in((-150,-900,1250),(-275,-420,1400),(-800,-500,900),(100,-250,980))]
Image.fromarray(np.vstack([np.hstack(I[:2]),np.hstack(I[2:])])).save('work/web/tk.png')
m=persp.scanmesh('car3.npz');v=np.asarray(m.points);k=(v[:,0]>-345)&(v[:,0]<-180)&(v[:,1]>-365)&(v[:,1]<-240)&(v[:,2]>600);q=v[k];print(len(q))
for y in range(-360,-235,10):
    print(y,' '.join('%4d'%q[(abs(q[:,0]-x)<5)&(abs(q[:,1]-y)<5)][:,2].max() if ((abs(q[:,0]-x)<5)&(abs(q[:,1]-y)<5)).any() else '   .' for x in range(-340,-180,10)))
print('x   ',' '.join('%4d'%x for x in range(-340,-180,10)))
