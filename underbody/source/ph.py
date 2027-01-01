import sys;sys.path.insert(0,'project/lift')
import os;os.environ['PYOPENGL_PLATFORM']='egl'
import numpy as np,trimesh,pyrender,json
from PIL import Image,ImageDraw
from scipy.spatial.transform import Rotation as Ro
C=np.load('project/lift/cams.npz');P=json.load(open('out/meta.json'));W,H=1210,908
def ren(n,skip=()):
    p=C[n];s=pyrender.Scene(ambient_light=[.35]*3,bg_color=[225,228,232])
    for k,q in P.items():
        if any(t in k for t in skip) or not os.path.exists(f'out/{k}.stl'):continue
        c=q['color'];col=[(int(c[i:i+2],16)/255)**2.2 for i in(1,3,5)]+[1]
        for mir in((0,1) if 'mirr' in q['side'] else(0,)):
            m=trimesh.load(f'out/{k}.stl')
            if mir:m.vertices[:,0]*=-1;m.invert()
            s.add(pyrender.Mesh.from_trimesh(m,smooth=False,material=pyrender.MetallicRoughnessMaterial(baseColorFactor=col,metallicFactor=.1,roughnessFactor=.5)))
    R=Ro.from_rotvec(p[:3]).as_matrix();A=np.eye(4);A[:3,:3]=(np.diag([1,-1,-1])@R).T;A[:3,3]=p[3:6]
    s.add(pyrender.IntrinsicsCamera(p[6],p[6],W/2,H/2,20,9000),pose=A);s.add(pyrender.DirectionalLight(intensity=4),pose=A)
    r=pyrender.OffscreenRenderer(W,H);im,_=r.render(s);r.delete();return Image.fromarray(im)
if __name__=='__main__':
    for n in sys.argv[1:]:
        o=Image.new('RGB',(W,2*H));o.paste(Image.open(f'project/lift/{n}.jpg').convert('RGB'),(0,0));o.paste(ren(n),(0,H));o.save(f'project/lift/c{n}.jpg',quality=88)
