import sys;sys.path.insert(0,'project/w/s2')
from bund44 import proj
import numpy as np,trimesh
from PIL import Image
v=np.load('project/w/s2/bund44.npy');C={'a':v[:8],'b':v[8:16]}
m=trimesh.load('project/w/d3/stl/timing-cover.stl')
for k,f in(('a','p.png'),('b','35d14e24.png')):
    im=Image.open('work/web/'+f).convert('RGB').resize((1500,2000),3);uv=proj(C[k],m.vertices);print(k,uv.min(0).round(),uv.max(0).round())
B={'a':(860,200,1400,600),'b':(230,520,720,890)}
for k,f in(('a','p.png'),('b','35d14e24.png')):
    b=B[k];s=1536/1500;im=Image.open('work/web/'+f).convert('RGB').crop([int(q*s) for q in b]);im=im.resize((int(im.width*3.4),int(im.height*3.4)),3);im.save(f'work/web/tc_{k}.png');print(im.size)
