import sys;sys.path[:0]=['project/w/s2'];sys.path.append('work')
import numpy as np
from tri2 import cam
from ef2 import *
from PIL import Image,ImageDraw
from scipy.ndimage import map_coordinates,distance_transform_edt,gaussian_filter
Z=np.load('work/scanman.npz');B=Z['B'];U,V=np.meshgrid(Z['U'],Z['V']);A=Z['A']
# runner ridge envelope: grey closing of the model along u
from scipy.ndimage import grey_closing
b=np.where(np.isnan(B),-1e3,B);b=grey_closing(b,(1,101));b[b<0]=np.nan
i=distance_transform_edt(np.isnan(b),return_indices=True)[1];h=b[tuple(i)];h=gaussian_filter(h,3)
P=W(U.ravel(),V.ravel(),h.ravel())
out=[]
for k,c,f in(('R','project/w/s2/camr2p.npy','web/ru.png'),('T','work/camtdvp.npy','web/tdv.png')):
    F,R,e,pp=cam(c);q=(P-e)@R.T;x=pp+F*q[:,:2]/q[:,2:];im=np.asarray(Image.open('work/'+f).convert('RGB'),float)
    o=np.stack([map_coordinates(im[...,j],[x[:,1],x[:,0]],order=1).reshape(U.shape) for j in range(3)],-1)
    if k=='T':o=np.clip(o*2.2,0,255)
    out.append(o[::-1])
def model():
    g=np.gradient(np.where(np.isnan(B),240,B));s=np.clip(128+20*g[1]-20*g[0],0,255);return np.repeat(s[::-1,:,None],3,-1)
out.append(model());S=2
I=Image.fromarray(np.vstack(out).astype('u1')).resize((U.shape[1]*S,U.shape[0]*3*S),3);d=ImageDraw.Draw(I);n=U.shape[0]*S
for r in range(3):
    for u in range(-400,251,50):
        x=(u+420)*S;d.line((x,r*n,x,(r+1)*n),fill=(0,255,255) if u%100==0 else (0,110,110));d.text((x+2,r*n+2),str(u),fill=(255,255,0))
    for q in(100,150,200,250,300,350,400):
        y=(r+1)*n-(q-60)*S;d.line((0,y,I.size[0],y),fill=(0,110,110));d.text((2,y),str(q),fill=(255,255,0))
I.save('work/s7.png');print(I.size)
