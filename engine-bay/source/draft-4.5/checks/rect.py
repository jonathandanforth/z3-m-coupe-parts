"""rect.py mesh u0 u1 q0 q1 scale out : photo and model through the same two cameras, both flattened to the engine's own plan (u along, q across)"""
import sys;sys.path[:0]=['project/w/s2'];sys.path.append('work');a=sys.argv[1:];sys.argv=['x']
import numpy as np,trimesh
from tri2 import cam
from ef2 import *
from ov5 import shot
from PIL import Image,ImageDraw
from scipy.ndimage import map_coordinates
Z=np.load('work/envh.npz');h=Z['h'];U,V=np.meshgrid(Z['U'],Z['V'])
u0,u1,q0,q1=map(float,a[1:5]);S=float(a[5]);j=(Z['U']>=u0)&(Z['U']<=u1);i=(Z['V']>=q0)&(Z['V']<=q1);U=U[i][:,j];V=V[i][:,j];h=h[i][:,j]
P=W(U.ravel(),V.ravel(),h.ravel());m=trimesh.load(a[0]);rows=[]
for k,c,f in(('R','project/w/s2/camr2p.npy','web/ru.png'),('T','work/camtdvp.npy','web/tdv.png')):
    F,R,e,pp=cam(c);q=(P-e)@R.T;x=pp+F*q[:,:2]/q[:,2:];im=np.asarray(Image.open('work/'+f).convert('RGB'),float)
    I,D=shot([((m.vertices-e)@R.T,m.faces,'#b0b0b0')],(0,0,im.shape[1],im.shape[0]),1.,F,pp=tuple(pp))
    r=[]
    for g in(im,np.asarray(I,float)):r.append(np.stack([map_coordinates(g[...,t],[x[:,1],x[:,0]],order=1).reshape(U.shape) for t in range(3)],-1)[::-1])
    if k=='T':r[0]=np.clip(r[0]*2.4,0,255)
    rows.append(r)
n,w=U.shape;im=Image.fromarray(np.vstack([np.hstack([r[0],r[1]]) for r in rows]).astype('u1')).resize((int(2*w*S),int(2*n*S)),3);d=ImageDraw.Draw(im)
for c in(0,1):
    for x in np.arange(np.ceil(u0/20)*20,u1,20):X=(x-U[0,0]+c*w)*S;d.line((X,0,X,im.size[1]),fill=(0,170,170));d.text((X+2,2),'%d'%x,fill=(255,255,0))
for r in(0,1):
    for y in np.arange(np.ceil(q0/20)*20,q1,20):Y=((r+1)*n-(y-V[0,0]))*S;d.line((0,Y,im.size[0],Y),fill=(0,120,120));d.text((2,Y),'%d'%y,fill=(255,255,0))
im.save(a[6]);print(im.size)
