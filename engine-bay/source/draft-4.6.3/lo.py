import sys;sys.path[:0]=['project/w/cad3/sheets','work']
import numpy as np,trimesh
from ef2 import W,loc
g=np.load('work/rig.npz')
def L(v):return loc((np.asarray(v,float)-g['t'])@g['R'])           # car (4.6) -> u,q,h
def CARV(v):v=np.asarray(v,float);return W(v[:,0],v[:,1],v[:,2])@g['R'].T+g['t']
def lo(n,d='project/w/d3/stl/'):
    m=trimesh.load(d+n+'.stl');v=L(m.vertices);return trimesh.Trimesh(v,m.faces,process=False)
