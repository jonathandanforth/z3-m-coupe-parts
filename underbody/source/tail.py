from lview import *
import sys
def persp(meshes,e,t,S=(1100,700),f=50,li=3.5,head=False):
    s=pyrender.Scene(ambient_light=[.25]*3 if not head else [1,1,1],bg_color=[238,240,242])
    for m in meshes:s.add(m)
    e,t=np.array(e,float),np.array(t,float);s.add(pyrender.PerspectiveCamera(np.radians(f),aspectRatio=S[0]/S[1],znear=50,zfar=9000),pose=look(e,t))
    if not head:
        for d in((.4,1,.8),(-.7,.8,-.6),(.3,.4,-1)): s.add(pyrender.DirectionalLight(intensity=li),pose=look(np.array(d,float),np.zeros(3)))
    r=pyrender.OffscreenRenderer(S[0]*2,S[1]*2);im,_=r.render(s,flags=pyrender.RenderFlags.SKIP_CULL_FACES|(pyrender.RenderFlags.FLAT if head else 0));r.delete();return Image.fromarray(im).resize(S,Image.LANCZOS)
M=[]
def add(f,c,mir):
    for k in((1,-1) if mir else (1,)):
        m=trimesh.load(f);
        if k<0:m.vertices[:,0]*=-1;m.invert()
        m=trimesh.graph.smooth_shade(m,angle=np.radians(25));q=[(int(c[i:i+2],16)/255)**2.2 for i in(1,3,5)];M.append(pyrender.Mesh.from_trimesh(m,material=pyrender.MetallicRoughnessMaterial(baseColorFactor=q+[1],metallicFactor=.2,roughnessFactor=.45,doubleSided=True)))
for n,p in P.items():
    if os.path.exists(f'out/{n}.stl') and not n.endswith('_right') and trimesh.load(f'out/{n}.stl').bounds[1,1]>2000: add(f'out/{n}.stl',p['color'],'mirr' in p['side'])
B='m-coupe-master/body-update-2026-12-27/';add(B+'rear_bumper.stl','#ecd01e',0);add(B+'quarter.stl','#ecd01e',1)
# textured rear scan
sys.path.insert(0,'project/s');MR=np.load('project/w/scan/MR.npy');s=trimesh.load('d0334af9-d449-4250-bdba-1969ec64c24b',file_type='glb');g=s.graph.nodes_geometry[0];T0,k=s.graph[g];m=s.geometry[k].copy();m.apply_transform(T0);v=m.vertices@MR[:3,:3].T+MR[:3,3];v[:,2]-=v[:,0]*6.8e-3+(v[:,1]-3100)*5e-4+16.2
c=v[m.faces].mean(1);keep=(c[:,2]>45)&(np.abs(c[:,0])<900)&(c[:,1]<3300)&(c[:,1]>1900)&(c[:,2]<900)
im=m.visual.material.baseColorTexture.convert('RGB').resize((4096,4096)); q=trimesh.Trimesh(v,m.faces[keep],process=False,visual=trimesh.visual.TextureVisuals(uv=m.visual.uv,image=im));scan=[pyrender.Mesh.from_trimesh(q,smooth=False)]
V=[((500,4300,-620),(0,2850,250)),((0,4700,240),(0,3000,300))]
O=Image.new('RGB',(2200,1400))
for i,(e,t) in enumerate(V): O.paste(persp(M,e,t,f=46),(0,700*i));O.paste(persp(scan,e,t,f=46,head=True),(1100,700*i))
O.save('tail.jpg',quality=88)
