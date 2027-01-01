import os,sys,json,glob
os.environ.setdefault('PYOPENGL_PLATFORM','egl')
import numpy as np,trimesh,pyrender
from PIL import Image
def look(eye,at,up=(0,0,1)):
    e,a=np.array(eye,float),np.array(at,float); z=(e-a)/np.linalg.norm(e-a); x=np.cross(up,z); x/=np.linalg.norm(x); M=np.eye(4); M[:3,0]=x;M[:3,1]=np.cross(z,x);M[:3,2]=z;M[:3,3]=e; return M
def meshes(names,P,extra=()):
    o=[]
    for n in names:
        m=trimesh.load(f'out/{n}.stl'); q=P[n]; L=[m]
        if 'mirrored' in q['side']: r=m.copy(); r.vertices[:,0]*=-1; r.invert(); L.append(r)
        o+=[(x,q['color']) for x in L]
    for f,c in extra: o.append((trimesh.load(f),c))
    return o
def shade(m,c,R,amb=.42):
    a=trimesh.graph.smooth_shade(m,angle=.45) if len(m.faces)<120000 else m
    N=a.vertex_normals@R; h=c.lstrip('#'); col=np.array([int(h[i:i+2],16) for i in(0,2,4)],float)
    L=[((-.45,.65,.75),.62),((.8,.1,.5),.22)]; k=np.full(len(N),amb); sp=np.zeros(len(N))
    for d,i in L:
        d=np.array(d)/np.linalg.norm(d); k+=i*np.clip(N@d,0,1); hv=d+[0,0,1]; hv/=np.linalg.norm(hv); sp+=i*np.clip(N@hv,0,1)**40
    v=np.clip(np.maximum(col,34)*k[:,None]+55*sp[:,None],0,255).astype(np.uint8)
    return trimesh.Trimesh(a.vertices,a.faces,vertex_colors=np.c_[v,np.full(len(v),255,np.uint8)],process=False)
def render(ms,pose,size,cam=None,yfov=.6,bg=(255,255,255),ss=2,edges=True):
    sc=pyrender.Scene(bg_color=[*bg,255],ambient_light=[1,1,1]); W,H=size
    for m,c in ms: sc.add(pyrender.Mesh.from_trimesh(shade(m,c,pose[:3,:3]),smooth=True))
    sc.add(cam or pyrender.PerspectiveCamera(yfov=yfov,znear=20,zfar=20000),pose=pose)
    r=pyrender.OffscreenRenderer(W*ss,H*ss); im,z=r.render(sc,flags=pyrender.RenderFlags.FLAT); r.delete(); im=im.astype(np.float32)
    if edges:
        z=np.where(z==0,2e4,z); q=1/z; e=np.zeros_like(z); e[1:-1,1:-1]=np.maximum(abs(q[2:,1:-1]+q[:-2,1:-1]-2*q[1:-1,1:-1]),abs(q[1:-1,2:]+q[1:-1,:-2]-2*q[1:-1,1:-1]))*z[1:-1,1:-1]
        im*=(1-.6*np.clip(e*90-.25,0,1))[...,None]
    return Image.fromarray(im.astype(np.uint8)).resize(size,Image.LANCZOS)
