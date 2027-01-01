"""model seen through the solved cameras of the reference photos, beside the photos"""
import sys
from rend import *
from ray import *
from PIL import ImageOps
import json
P=json.load(open('out/meta.json'))
def cam(p):
    M=np.eye(4); R=RR[p]; M[:3,0]=R[0];M[:3,1]=-R[1];M[:3,2]=-R[2];M[:3,3]=CC[p]; F=f*lg[p]; return M,pyrender.IntrinsicsCamera(F,F,cen[p][0],cen[p][1],znear=30,zfar=9000)
def go(p,out,skip=()):
    ms=meshes([n for n in P if n not in skip and os.path.exists(f'out/{n}.stl')],P); M,c=cam(p); W,H=int(cen[p][0]*2),int(cen[p][1]*2); 
    c=pyrender.IntrinsicsCamera(c.fx*2,c.fy*2,c.cx*2,c.cy*2,znear=30,zfar=9000); im=render(ms,M,(W,H),cam=c,ss=2,bg=(235,235,240))
    ph=ImageOps.exif_transpose(Image.open(f'project/ref/uc/IMG_37{p}.jpg')).convert('RGB').resize((W,H)); return im,ph
if __name__=='__main__':
    for p in map(int,sys.argv[1:] or (78,79,80)):
        a,b=go(p,''); s=Image.new('RGB',(a.width*2,a.height)); s.paste(b,(0,0)); s.paste(a,(a.width,0)); s.thumbnail((2000,2000)); s.save(f'pv{p}.png')
