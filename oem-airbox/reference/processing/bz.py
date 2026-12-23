import sys;sys.path.insert(0,'.')
from r import *
from PIL import ImageDraw
d=np.load('bscan.npz');v,f,c=d['v'],d['f'],d['c']
m=((v[f].mean(1)>[-170,-330,-190])&(v[f].mean(1)<[300,470,330])).all(1);f=f[m]
S=samp(v,f,c,.8);np.savez('bs.npz',P=S[0].astype(np.float32),C=S[1].astype(np.uint8),N=S[2].astype(np.float32))
X,Y,Z=np.eye(3)
def crop(R,cen,half,name,near=None,px=4):
    P,C,N=S;q=P-cen;Q=q@R.T;k=(abs(Q[:,0])<half)&(abs(Q[:,1])<half)
    if near is not None:k&=(Q[:,2]<near[1])&(Q[:,2]>near[0])
    im=view((q[k],C[k],N[k]),R,px=px,pad=0,tex=.6);dr=ImageDraw.Draw(im)
    for t in range(-int(half),int(half)+1,20):
        x=(t+half)*px;dr.line([(x,0),(x,im.height)],fill=(0,200,255) if t else (255,0,255));dr.line([(0,(half-t)*px),(im.width,(half-t)*px)],fill=(0,200,255) if t else (255,0,255))
    return im.resize((640,640))
T=np.array([X,-Z,Y]);F=np.array([X,Y,Z]);L=np.array([-Z,Y,X]) # left-handed? view from -x
Rg=np.array([Z,Y,-X])
c0={'dome':(-2,0,29),'maf':(-5,110,-70),'fun':(35,0,187),'tab':(147,60,39)}
# find heights
P=S[0]
for k,(x,y,z) in list(c0.items()):
    q=P[(abs(P[:,0]-x)<8)&(abs(P[:,2]-z)<8)];print(k,np.percentile(q[:,1],[2,25,50,75,98]).round());
import sys as s
D=[crop(T,np.array([-2,0,29]),60,'d'),crop(T,np.array([-5,100,-70]),80,'m'),crop(T,np.array([35,0,187]),80,'f'),crop(T,np.array([147,0,39]),60,'t')]
sheet(D+[crop(T,np.array([60,0,60]),200,'all',px=3.2)],'bz.png',3)
