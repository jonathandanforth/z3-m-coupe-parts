import os; os.environ['PYOPENGL_PLATFORM']='egl'
import trimesh,pyrender,numpy as np
from PIL import Image
import json; P=json.load(open('out/meta.json'))
def scene(sel,right=False):
    s=pyrender.Scene(ambient_light=[.15]*3,bg_color=[238,240,242])
    for n in sel:
        m=trimesh.load(f'out/{n}.stl'); c=P[n]['color']
        if right and not n.endswith('_right'): m.vertices[:,0]*=-1; m.invert()
        m=trimesh.graph.smooth_shade(m,angle=np.radians(25)); q=[(int(c[i:i+2],16)/255)**2.2 for i in(1,3,5)]
        s.add(pyrender.Mesh.from_trimesh(m,material=pyrender.MetallicRoughnessMaterial(baseColorFactor=q+[1],metallicFactor=.5 if n.startswith('wheel_rear') else .1,roughnessFactor=.42)))
    return s
def look(e,t):
    z=e-t;z/=np.linalg.norm(z);x=np.cross([0,0,1.],z);x/=np.linalg.norm(x);A=np.eye(4);A[:3]=np.c_[x,np.cross(z,x),z,e];return A
def shot(s,d,t,h,S=(900,900),keys=((.6,-.8,1),(1,.9,.5),(.9,.2,-.3))):
    d=np.array(d,float);d/=np.linalg.norm(d);t=np.array(t,float); add=[s.add(pyrender.OrthographicCamera(h*S[0]/S[1],h,10,3000),pose=look(t+d*1500,t))]
    sg=np.sign(d[0]); add+=[s.add(pyrender.DirectionalLight(intensity=i),pose=look(np.array([sg*k[0],k[1],k[2]],float),np.zeros(3))) for k,i in zip(keys,(4.5,3,1.5))]
    r=pyrender.OffscreenRenderer(S[0]*2,S[1]*2); im,_=r.render(s); r.delete(); [s.remove_node(a) for a in add]; return Image.fromarray(im).resize(S,Image.LANCZOS)
if __name__=='__main__':
    A=[n for n,p in P.items() if '_rear' in n and p['area']=='Wheels and brakes']; L=[n for n in A if not n.endswith('_right')]; R=[n for n in A if n.endswith('_right') or p_['side'].startswith('left,') if True for p_ in[P[n]]] if 0 else [n for n in A if n.endswith('_right') or 'mirr' in P[n]['side']]
    s=scene(L); c=(746,2459,314); a=shot(s,(1,0,0),c,330); b=shot(s,(1,.75,.3),c,330); r=shot(scene(R,True),(-1,0,0),(-746,2459,314),330)
    o=Image.new('RGB',(2700,900)); [o.paste(i,(900*k,0)) for k,i in enumerate((a,b,r))]; o.save('lv.jpg',quality=90)
