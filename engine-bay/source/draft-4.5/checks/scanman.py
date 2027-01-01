import sys;sys.path[:0]=['project/w/s2'];sys.path.append('work')
from hm import HM
from ef2 import *
import numpy as np,trimesh
L=(-420,260,60,420);A=HM(O,H,Fw,L);print('axes',(A.u@Fw).round(2),(A.v@Q).round(2))
m=trimesh.load('work/n45/intake-manifold.stl')
import pyvista as pv
B=HM(O,H,Fw,L,mesh=pv.wrap(m))
np.savez('work/scanman.npz',A=A.z,B=B.z,U=A.U,V=A.V)
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
f,ax=plt.subplots(3,1,figsize=(9,15))
for a,z,t in((ax[0],A.z,'scan h'),(ax[1],B.z,'model h')):
    i=a.imshow(z,extent=L,origin='lower',vmin=250,vmax=380,cmap='nipy_spectral');a.set_title(t);plt.colorbar(i,ax=a);[a.axvline(143.4-91*k,c='w',lw=.4) for k in range(6)]
i=ax[2].imshow(A.z-B.z,extent=L,origin='lower',vmin=-30,vmax=30,cmap='RdBu');ax[2].set_title('scan - model');plt.colorbar(i,ax=ax[2]);plt.tight_layout();plt.savefig('work/s6.png',dpi=75)
