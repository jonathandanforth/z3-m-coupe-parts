"""cables beside the fuse box step aside for the lid's lower ledge; the two rear brake pipes go down in front of the booster"""
from brake8 import put,bend,sm,curve,rmin,D,N
import trimesh,numpy as np
from pipe5 import sweep
from sdfkit import *
if __name__=='__main__':
    for n in('engine-loom','second-loom','loom-red-band','loom-white-sleeve'):bend(n,lambda v:v-np.array([17.,0,0])*sm((v[:,0]-395)/85)[:,None])
    for n,k in(('rear-plug-boot',9.),('front-plug-boot',9.)):bend(n,lambda v,k=k:v-np.array([k,0,0])*(sm((v[:,2]-708)/28)*sm((v[:,0]-440)/40))[:,None])
    for n,x in(('brake-pipe-rear-left',353.),('brake-pipe-rear-right',381.)):
        m=trimesh.load(D+n+'.stl');v=np.asarray(m.vertices);L=[v[abs(v[:,1]-y)<4].mean(0) for y in(380,392,404)]
        c=curve([*L,(x,425,618.5),(x+.5,443,608),(x+1,454,590),(x+1.5,457,565),(x+2,458,530),(x+2,461,500)],160,1.);print(n,'bend',round(rmin(c)))
        k=man(m).trim_by_plane((0,-1,0),-392.)+man(sweep(c,3.));m=big(unman(k));save(m,n,9000,14000)
