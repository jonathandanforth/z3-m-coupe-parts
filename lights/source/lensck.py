import sys; sys.path.insert(0,'work/w')
from lib import *
import glob
for n in sorted(os.path.basename(f)[10:-4] for f in glob.glob('work/w/out/headlight_*.stl')):
    m=trimesh.load(f'work/w/out/headlight_{n}.stl'); ps=m.split(only_watertight=False); 
    # signed crossings along +y from in front: running count must stay 0 or 1
    b=m.bounds; g=np.stack(np.meshgrid(np.arange(b[0][0],b[1][0],.9),np.arange(b[0][2],b[1][2],.9)),-1).reshape(-1,2)+.0137
    o=np.c_[g[:,0],np.full(len(g),-900.),g[:,1]]; l,r,t=m.ray.intersects_location(o,np.tile([0,1.,0],(len(o),1))); s=-np.sign(m.face_normals[t][:,1]); od=np.lexsort((l[:,1],r)); bad=0; ex=[]
    c=0; pr=-1
    for i in od:
        if r[i]!=pr: c=0; pr=r[i]
        c+=s[i]
        if c<0 or c>1: bad+=1; ex.append(l[i].round(1).tolist())
    
    if bad>3: print(n,'bad',bad,'of',len(o),ex[0],ex[-1])
