import numpy as np,trimesh,pickle,json
import manifold3d as mf
from con3 import M
FR=pickle.load(open('FR.pkl','rb'))
B=M('con/console_body.stl')
def T(m,v): return m.translate(tuple(map(float,v)))
S={}
for s,n in((1,'right'),(-1,'left')):
    q=M(f'out/strip_{n}.stl');S[n]=q
    b=q
    for d in((1.2,0,0),(-1.2,0,0),(0,0,1.5),(0,0,3),(0,0,-1.2),(0,1.5,0),(0,-1.5,0)): b=b+T(q,d)
    B=B-b
# keep only the big pieces of the console, and nothing far behind
B=B^mf.Manifold.cube((500,392,400),True).translate((0,136,60))
P=[c for c in B.decompose() if c.volume()>3000]; print('pieces',[round(c.volume()) for c in P])
B=sum(P[1:],P[0])
box=lambda x0,x1,y0,y1,z0,z1: mf.Manifold.cube((x1-x0,y1-y0,z1-z0)).translate((x0,y0,z0))
cyl=lambda x,y,z0,z1,d: mf.Manifold.cylinder(z1-z0,d/2,d/2,32).translate((x,y,z0))
screws=[]
add=mf.Manifold()
# trim screws, straight ones beside the switches
for s in(1,-1):
    xs=sorted((s*66,s*101)); tab=box(*xs,68.8,88,-18.4,-15.2)-cyl(s*72.3,79,-30,0,4.4); add+=tab
    w=sorted((s*96,s*108)); add+=box(*w,70,88,-40,-15.2)
    screws.append(('trim',[s*72.3,79,-18.4],[0,0,1]))
# panel screws
sl,sk=np.radians(35.3),np.radians(3.8);N=np.array([-np.sin(sl)*np.sin(sk),-np.sin(sl)*np.cos(sk),np.cos(sl)]);X=np.array([np.cos(sk),-np.sin(sk),0]);Yv=np.cross(N,X);O=np.array([0,201.2/np.cos(sk),0])
A=np.c_[X,Yv,N,O]
for s,(px,py) in((-1,(-84.5,21.4)),(1,(90,24.2))):
    xs=sorted((px-s*5,px+s*22)); t=(box(*xs,py-6,py+6,-22.4,-19.3)-cyl(px,py,-30,0,4.4)).transform(A); add+=t
    screws.append(('trim',(A@[px,py,-22.4,1]).tolist(),N.tolist()))
add+=box(-94,94,19.2,22.3,-24,-9.5)
# rear pockets under the console for the trim's three tongues
for x in(65.76,-.65,-65.76): add+=box(x-7.5,x+7.5,-12,-1.6,-10.2,-8.1)+box(x-7.5,x+7.5,-12,-6.2,-10.2,-2.2)
# side strip screws: tabs under the pad
FR2=[]
for s,n in((1,'right'),(-1,'left')):
    for i in(1,5,8):
        o,t,w=FR[(s,i)]; n_=np.array([0,-np.sin(t),np.cos(t)]);u=np.array([s,0,0]);al=np.array([0,np.cos(t),np.sin(t)])
        c=o+u*(w*.38)-n_*7.2; a=np.c_[u*s,al*1,n_,c]  # right-handed: x, along, normal
        tab=(box(-4.5*1,4.5+1,-7,7,-3,0)-cyl(0,0,-9,9,4.4)).transform(a)
        arm=box(*sorted((s*4,s*(w*.62+1))),-7,7,-3,0) if False else mf.Manifold()
        add+=tab; screws.append(('strip_'+n,(c-n_*3).tolist(),n_.tolist()))
        print(n,i,c.round(1),round(np.degrees(t)))
T0=sum([M(f'out/{p}.stl') for p in('trim','plain')],mf.Manifold())
clear=mf.Manifold()
for d in((0,0,0),(1.2,0,0),(-1.2,0,0),(0,0,-1),(0,0,2),(0,0,4),(0,0,7),(0,0,11),(0,0,16)): clear+=T(T0,d)
inner=mf.Manifold()
for s,k in((1,'right'),(-1,'left')):
    inner+=T(S[k],(-s*7.4,0,-7.6))+T(S[k],(-s*4,0,-7.4))
inner=inner-clear
inner+=box(-112,112,262,268,6,18)-clear
inner+=box(-110,110,324,330,186,198)
inner+=box(-100,100,-15,-8,-15,-9)
C=B+inner
# the console can't stand where a fitted switch and its hole's sleeve are (older stand-in pieces did)
for s in(1,-1):
    C=C-mf.Manifold.cube((23.4,43.4,45),True).translate((0,-.3,-10.5)).rotate((0,0,-s*2.7)).translate((s*71,46.5,0))
C=C+add
for k in('right','left'): C=C-S[k]
for k,p,n in screws:
    n=np.array(n);p=np.array(p[:3]);u=np.array([1.,0,0]) if abs(n[0])<.9 else np.array([0,1.,0]);a=np.cross(n,u);a/=np.linalg.norm(a);b=np.cross(n,a);A2=np.c_[a,b,n,p]
    C=C-(cyl(0,0,-1,9,4.6)+cyl(0,0,-90,0,10)).transform(A2)
D=[c for c in C.decompose()];print([(round(c.volume()),[round(v) for v in c.bounding_box()]) for c in D])
D=[c for c in D if c.volume()>2500];C=sum(D[1:],D[0])
for p in('trim','plain','trim_solid','plain_solid'):
    t=M(f'out/{p}.stl'); x=C^t; print(p,'overlap with console',round(x.volume(),1),[ [round(v) for v in c.bounding_box()] for c in x.decompose() if c.volume()>.5]); 
    for k in('right','left'):
        x=S[k]^t; print('   strip',k,round(x.volume(),1),[[round(v,1) for v in c.bounding_box()] for c in x.decompose() if c.volume()>.5])
print([ (round(c.volume()),[round(v) for v in c.bounding_box()]) for c in C.decompose()])
m=C.simplify(.03).to_mesh(); tm=trimesh.Trimesh(m.vert_properties[:,:3],m.tri_verts); print(len(tm.faces),tm.is_watertight); tm.export('out/console_frame.stl')
json.dump(screws,open('screws.json','w'))
