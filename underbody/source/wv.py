"""wheel render next to a photo: wv.py out.jpg wheel_front front|back|q photo"""
import os,sys; os.environ['PYOPENGL_PLATFORM']='egl'
import trimesh,pyrender,numpy as np
from PIL import Image,ImageOps
from lview import look
def rw(n,eye,tgt,fov=25,S=1000,roll=0,col=(.62,.63,.65),me=.55,ro=.33):
    c=(711,0,317) if 'front' in n else (746,2459,314)
    c=(0,0,0) if '/' in n else c
    m=trimesh.load(f'out/{n}.stl' if '/' not in n else n); m.apply_translation(-np.array(c)); 
    m=trimesh.graph.smooth_shade(m,angle=np.radians(28)); s=pyrender.Scene(ambient_light=[.25]*3,bg_color=[190,188,180])
    s.add(pyrender.Mesh.from_trimesh(m,material=pyrender.MetallicRoughnessMaterial(baseColorFactor=[*col,1],metallicFactor=me,roughnessFactor=ro)))
    e,t=np.array(eye,float),np.array(tgt,float); P=look(e,t); s.add(pyrender.PerspectiveCamera(np.radians(fov)),pose=P)
    x,y,z=P[:3,0],P[:3,1],P[:3,2]
    for d,i in(((z+.9*y),5),((z*.8+x-.2*y),2.5),((z*.6-x+.2*y),3),((z*.3-y),1.5)): s.add(pyrender.DirectionalLight(intensity=i),pose=look(d,np.zeros(3)))
    r=pyrender.OffscreenRenderer(S*2,S*2); im,_=r.render(s); r.delete(); return Image.fromarray(im).resize((S,S),Image.LANCZOS)
V={'front':((1250,0,0),(0,0,0),25),'back':((-1250,0,1),(0,0,0),25),'q':((560,180,420),(30,20,90),35),'qb':((-420,-170,250),(20,40,-60),45),'side':((60,900,250),(0,0,60),35),'hub':((520,0,20),(40,0,10),30),'bh':((-520,0,20),(0,0,10),32)}
if __name__=='__main__':
    o,n,v,ph=sys.argv[1:5]; e,t,f=V[v]; a=rw(n,e,t,f); p=ImageOps.exif_transpose(Image.open(ph)).convert('RGB'); p=p.resize((int(p.width*1000/p.height),1000),Image.LANCZOS)
    s=Image.new('RGB',(1000+p.width,1000)); s.paste(p,(0,0)); s.paste(a,(p.width,0)); s.save(o,quality=88)
