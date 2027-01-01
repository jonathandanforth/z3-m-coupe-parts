from gs import *
from gcad import ev,slab,d
z=np.load('gC.npy'); o,P,S,kn=model(z); V=views(z); print('k2',z[SL['k2']],'K1',K1)
sh,cF,cB=slab(d['F'],d['B'])
fx=lambda Q:np.c_[ev(cF,Q[:,0],Q[:,1]),Q]
import trimesh
m=trimesh.load('out/trim_side_gill_body_left.stl'); 
for k,f,cr in(('2','g2.jpg',(300,1000,900,1262)),('2','g2.jpg',(1500,2016,740,1100)),('1','g1.jpg',(1,700,300,900)),('1','g1.jpg',(2100,2600,300,900))):
    im=cv2.imread(f); 
    for c,col in(('T',(255,0,255)),('L',(255,0,0)),('R',(0,0,255))):
        q=V[k](fx(d[c])); cv2.polylines(im,[np.round(q*8).astype(int)],False,col,1,cv2.LINE_AA,3)
    x0,x1,y0,y1=cr; c=im[y0:y1,x0:x1]; cv2.imwrite(f'nz{k}{x0}.png',cv2.resize(c,(1000,int(1000*c.shape[0]/c.shape[1])),interpolation=3))
a=[cv2.imread(n) for n in('nz2300.png','nz21500.png','nz11.png','nz12100.png')]; h=max(x.shape[0] for x in a); a=[np.pad(x,((0,h-x.shape[0]),(0,0),(0,0))) for x in a]; cv2.imwrite('nz.png',np.vstack([np.hstack(a[:2]),np.hstack(a[2:])]))
