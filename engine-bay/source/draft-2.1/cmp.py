import sys;from show import *;import preg as reg,run,trimesh
s=np.load('/home/user/w/car.npz');im=np.load('/home/user/w/tex.npy')[::2,::2].copy()
def ms(skip=(),only=None,mirror=True):
    o=[]
    for n,p in reg.R.items():
        if n in skip or(only and n not in only) or not __import__('os').path.exists(f'out/{n}.stl'):continue
        m=pv.read(f'out/{n}.stl');o.append((m,p['color'],1))
        if p['side']=='left' and mirror:o.append((m.reflect((1,0,0),point=(0,0,0)).flip_faces() if 0 else m.reflect((1,0,0),point=(0,0,0)),p['color'],1))
    return o
def scan(view,foc,half,W=1100,H=900,extra=()):
    sc=pv.PolyData(s['v'],np.c_[np.full(len(s['f']),3),s['f']].ravel());sc.active_texture_coordinates=s['uv'].astype('f4')
    P=P_(list(extra),W,H);P.add_mesh(sc,texture=pv.Texture(im),lighting=False);d,u=map(np.array,D[view]) if isinstance(view,str) else map(np.array,view);d=d/np.linalg.norm(d);P.enable_parallel_projection();P.camera.focal_point=foc;P.camera.position=np.array(foc)+d*4000.;P.camera.up=u;P.camera.parallel_scale=half;P.camera.clipping_range=(10,9000);I=P.screenshot(return_img=True);P.close();return I
if __name__=='__main__':
    import trimesh
    def pd(m):return pv.PolyData(np.asarray(m.vertices,float),np.c_[np.full(len(m.faces),3),m.faces].ravel())
    z=np.load('/home/user/w/box.npz');o=trimesh.load('/home/user/w/oem/oem-airbox/cad/oem-airbox.stl');v=o.vertices;o.vertices=np.c_[-v[:,1],v[:,0],v[:,2]+183]@z['R'].T+z['t']
    M=ms()+[(pd(o),'#2b2c2f',1)]
    k=sys.argv[1]
    a=photo(M,k,bg='#b8c4cc')[...,:3];b=np.array(Image.open(f'/home/user/w/ref/e{k}.jpg').convert('RGB'))[:1125,:1500];Image.fromarray(np.vstack([a,b[:a.shape[0]]])).save(f'p{k}.png')
