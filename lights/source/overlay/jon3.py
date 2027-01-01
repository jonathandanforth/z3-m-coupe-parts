"the owner's own photo of the open tailgate: the phone lens's bend taken out of the picture first, then the taillights over it"
import sys; sys.path[:0]=['work/ov','work/w']
from crops import *; from ovt import lamps
from scipy.ndimage import map_coordinates
exec(open('work/ov/jon2.py').read().split("for sy in")[0].split('\n',2)[2]) if 0 else None
q=np.load('cJ2.npy'); p,k1=q[:9].copy(),q[9]; print('k1',k1,p.round(1)); im=np.asarray(Image.open('up/5444a281.jpg').convert('RGB'),float); out=[]
for x0 in (130,1440):
    z=3; W,H=560*z,370*z; u,v=np.meshgrid(x0+np.arange(W)/z,700+np.arange(H)/z); r2=((u-p[7])**2+(v-p[8])**2)/1600**2; uu=p[7]+(u-p[7])*(1+k1*r2); vv=p[8]+(v-p[8])*(1+k1*r2)
    A=np.stack([map_coordinates(im[...,c],[vv,uu],order=1,mode='nearest') for c in range(3)],-1).clip(0,255).astype(np.uint8); B=A.copy(); c=p.copy(); c[6]*=z; c[7]=(c[7]-x0)*z; c[8]=(c[8]-700)*z
    G=lamps('taillight',only=['lens','gasket']); ID,Z,N=render(c,G,W,H); e=edges(ID); e|=np.roll(e,1,0); C=np.array([(0,255,255)]+[(255,255,255) if 'clear' in g[0] else (0,120,255) if 'gasket' in g[0] else (0,255,0) for g in G],np.uint8); B[e]=C[np.maximum(ID,np.maximum(np.roll(ID,1,0),np.roll(ID,1,1)))[e]]; out.append((A,B))
b=Image.new('RGB',(2*W+10,H*2+10)); [b.paste(Image.fromarray(out[i][j]),(i*(W+10),j*(H+10))) for i in (0,1) for j in (0,1)]; b=b.resize((b.width//2,b.height//2),3); b.save('out/j3.jpg',quality=92)
