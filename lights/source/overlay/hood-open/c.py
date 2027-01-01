import json,numpy as np
from PIL import Image,ImageOps,ImageDraw
J=json.load(open('overlay-check/cameras/open-hood.json'))['cameras']
def pj(n,P):
    c=J['IMG_'+n]; R=np.array(c['R']); q=(np.atleast_2d(np.asarray(P,float))-c['C'])@R.T; u=q[:,0]/q[:,2]; v=q[:,1]/q[:,2]; r=u*u+v*v; s=c['f']*(1+c['k']*r); return np.c_[s*u+c['cx'],s*v+c['cy']]
def im(n):
    i=Image.open(f'work/oh/{n}.jpg').convert('RGB'); return i.resize((2048,1365)) if i.size!=(2048,1365) else i
def cam(n): return np.array(J['IMG_'+n]['C'])
import scipy.ndimage as nd
from scipy.spatial.transform import Rotation as Ro
def flat(n):
    "photo without lens bend, and its pinhole camera (rotvec, C, f, cx, cy)"
    c=J['IMG_'+n]; a=np.asarray(im(n),float); y,x=np.mgrid[0:1365,0:2048]; u=(x-c['cx'])/c['f']; v=(y-c['cy'])/c['f']; s=1+c['k']*(u*u+v*v)
    o=np.stack([nd.map_coordinates(a[...,k],[v*s*c['f']+c['cy'],u*s*c['f']+c['cx']],order=1) for k in range(3)],-1).astype(np.uint8)
    return np.r_[Ro.from_matrix(np.array(c['R'])).as_rotvec(),c['C'],c['f'],c['cx'],c['cy']],Image.fromarray(o)
def crop(n,x,y,w,h,k):
    p,i=flat(n); p=p.copy(); p[7]=(p[7]-x)*k; p[8]=(p[8]-y)*k; p[6]*=k; return p,i.crop((x,y,x+w,y+h)).resize((int(w*k),int(h*k)),Image.LANCZOS)
