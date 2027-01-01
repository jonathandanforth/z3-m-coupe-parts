"""gv.py out.jpg S name1,name2,... view... ; view = ex,ey,ez,tx,ty,tz,fov ; colours from parts"""
import os,sys; os.environ['PYOPENGL_PLATFORM']='egl'
import trimesh,pyrender,numpy as np,json
from PIL import Image,ImageColor
from lview import look
def scene(names,mirror=False,hide=()):
    M=json.load(open('out/meta.json')); s=pyrender.Scene(ambient_light=[.3]*3,bg_color=[205,205,200])
    for n,p in M.items():
        if not any(n.startswith(a) for a in names) or any(n.startswith(h) for h in hide) or not os.path.exists(f'out/{n}.stl'): continue
        m=trimesh.load(f'out/{n}.stl'); c=np.array(ImageColor.getrgb(p['color']))/255; c=np.clip(c*1.0+.06,0,1)**2.2
        met=.5 if any(k in p['material'] for k in('steel','alum','iron')) else .05
        for k in((1,-1) if mirror and 'mirr' in p['side'] else (1,)):
            q=m.copy(); 
            if k<0: q.vertices[:,0]*=-1; q.invert()
            q=trimesh.graph.smooth_shade(q,angle=np.radians(28)); s.add(pyrender.Mesh.from_trimesh(q,material=pyrender.MetallicRoughnessMaterial(baseColorFactor=[*c,1],metallicFactor=met,roughnessFactor=.45)))
    return s
def shot(s,v,S):
    e,t,f=np.array(v[:3],float),np.array(v[3:6],float),v[6]; P=look(e,t); c=pyrender.PerspectiveCamera(np.radians(f),znear=20,zfar=20000); N=[s.add(c,pose=P)]
    x,y,z=P[:3,0],P[:3,1],P[:3,2]
    for d,i in(((z+.9*y),5),((z*.8+x-.2*y),2.5),((z*.6-x+.2*y),3)): N.append(s.add(pyrender.DirectionalLight(intensity=i),pose=look(d,np.zeros(3))))
    r=pyrender.OffscreenRenderer(S*2,S*2); im,_=r.render(s); r.delete(); [s.remove_node(n) for n in N]; return Image.fromarray(im).resize((S,S),Image.LANCZOS)
if __name__=='__main__':
    o,S,N=sys.argv[1],int(sys.argv[2]),sys.argv[3].split(','); mir='+' in o; hide=[n[1:] for n in N if n[0]=='!']; N=[n for n in N if n[0]!='!']; s=scene(N,mir,hide); V=[list(map(float,v.split(','))) for v in sys.argv[4:]]
    I=[shot(s,v,S) for v in V]; w=Image.new('RGB',(S*min(len(I),3),S*((len(I)+2)//3)))
    for i,a in enumerate(I): w.paste(a,(S*(i%3),S*(i//3)))
    w.save(o.replace('+',''),quality=88)
