import sys; sys.path[:0]=['work/ov','work/w','work/ov/scan']
from glb import load as gl; import numpy as np, scipy.ndimage as ndi, shapely; from PIL import Image,ImageDraw
from h2 import fair; from lib import *
from scipy.spatial import cKDTree
from surf import TL
L0=fair(rnd(outline('tail_lamp'),.6),3.)
q=.5; X=np.arange(365,745,q); Z=np.arange(555,785,q); im=[]
OUT=__import__('json').load(open('tl_out.json')) if len(sys.argv)>1 else None
for n in ('d0334af9','95e8fc98','984a12fe'):
    V,F,uv,tx=gl(n); d=np.load(f'work/ov/scan/r_{n}.npz'); t=np.load(f'work/ov/scan/Tr_{n}.npz'); P=float(t['s'])*d['P']@t['R'].T+t['t']; tx=np.asarray(tx.convert('RGB') if hasattr(tx,'convert') else tx)[...,:3]
    for sg in (1,-1):
        T=P[F]*[sg,1,1]; c=T.mean(1); k=(c[:,0]>350)&(c[:,0]<760)&(c[:,2]>540)&(c[:,2]<800)&(c[:,1]>2850); k&=abs(c[:,1]-TL.y(c[:,0],c[:,2]))<45; T=T[k]; U=uv[F[k]]
        A=np.zeros((len(Z),len(X),3)); D=np.full((len(Z),len(X)),-1e9)
        for tr,u in zip(T,U):
            x0,x1=np.searchsorted(X,[tr[:,0].min(),tr[:,0].max()]); z0,z1=np.searchsorted(Z,[tr[:,2].min(),tr[:,2].max()])
            if x1<=x0 or z1<=z0: continue
            gx,gz=np.meshgrid(X[x0:x1],Z[z0:z1]); a,b,c_=tr[:,[0,2]]; M=np.array([b-a,c_-a]).T
            de=np.linalg.det(M)
            if abs(de)<1e-9: continue
            w=np.linalg.solve(M,np.stack([gx.ravel()-a[0],gz.ravel()-a[1]])); w0=1-w.sum(0); ok=(w>=0).all(0)&(w0>=0)
            if not ok.any(): continue
            y=w0*tr[0,1]+w[0]*tr[1,1]+w[1]*tr[2,1]; uvp=w0[:,None]*u[0]+w[0][:,None]*u[1]+w[1][:,None]*u[2]; h,wd=tx.shape[:2]
            col=tx[np.clip(((1-uvp[:,1])*h).astype(int),0,h-1),np.clip((uvp[:,0]*wd).astype(int),0,wd-1)]; s=D[z0:z1,x0:x1]; ok=(ok.reshape(gx.shape))&(y.reshape(gx.shape)>s); s[ok]=y.reshape(gx.shape)[ok]; A[z0:z1,x0:x1][ok]=col.reshape(gx.shape+(3,))[ok]
        I=Image.fromarray(A[::-1].astype(np.uint8)); g=ImageDraw.Draw(I)
        f=lambda C:[((x-X[0])/q,(Z[-1]-z)/q) for x,z in C]
        g.line(f(L0.exterior.coords),fill=(0,255,255)); 
        if OUT: [g.line(f(c),fill=k) for c,k in zip(OUT.values(),('white','lime'))]
        g.text((5,5),n+' '+('L' if sg>0 else 'R'),fill='white'); im.append(I)
w,h=im[0].size; b=Image.new('RGB',(w*2,h*3))
for i,I in enumerate(im): b.paste(I,(i%2*w,i//2*h))
b.save('out/scol.jpg',quality=90)
