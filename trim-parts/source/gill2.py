"""Printable side gill, left and right, from the traced gill in the master model.
Usage: gill2.py FOLDER_WITH_BREPS OUT. Long axis X, height Y, outward Z. Cuts are staggered so no two joints line up."""
from OCP.BRepTools import BRepTools
import cadquery as cq,numpy as np,sys,os,trimesh,manifold3d as mf
S,O=sys.argv[1:3]; os.makedirs(O,exist_ok=True)
def man(v,f):
    m=trimesh.Trimesh(v,f,process=True); m.merge_vertices(digits_vertex=5); return mf.Manifold(mf.Mesh(np.asarray(m.vertices,np.float32),np.asarray(m.faces,np.uint32)))
R={}
for n in('body','backing','chrome'):
    h=cq.Shape.importBrep(f'{S}/{n}.brep'); BRepTools.Clean_s(h.wrapped); v,f=h.tessellate(.02,.1); R[n]=(np.array([p.toTuple() for p in v])[:,[1,2,0]],np.array(f))
v=R['body'][0]; c=v.mean(0); a,b,_=np.linalg.lstsq(np.c_[v[:,:2]-c[:2],np.ones(len(v))],v[:,2],rcond=None)[0]
z=np.array([-a,-b,1]); z/=np.linalg.norm(z); x=np.array([1,0,a])/np.hypot(1,a); y=np.cross(z,x); M=np.array([x,y,z])
B={k:man((q-c)@M.T,f) for k,(q,f) in R.items()}
for k,m in B.items(): print(k,m.status(),round(m.volume()/1e3,1),np.round(m.bounding_box(),1))
for p,q in(('body','chrome'),('body','backing'),('backing','chrome')): 
    w=B[p]^B[q]; print('overlap',p,q,round(w.volume(),1),np.round(w.bounding_box(),1) if w.volume()>0 else '')
gap=.15   # glue room, made by growing the piece that is cut away
def grow(m,g): return m+sum((m.translate(d) for d in((0,0,g),(0,0,-g),(g,0,0),(-g,0,0),(0,g,0),(0,-g,0))),mf.Manifold())
ch=B['chrome']-B['body']; bk=B['backing']-grow(B['body'],gap)-grow(ch,gap)
def main(m): return max(m.decompose(),key=lambda q:q.volume())
P={'body':B['body'],'backing':main(bk),'chrome':main(ch)}
for k,m in P.items(): print('final',k,round(m.volume()/1e3,1),'dropped mm3',round({'body':B['body'],'backing':bk,'chrome':ch}[k].volume()-m.volume(),1),np.round(m.bounding_box(),1))
# give the backing a flat back to print on; its depth is a guess anyway and stays the same
bz=P['backing'].bounding_box()[2]; lowp=P['backing']^mf.Manifold.cube((900,400,100),True).translate((0,0,-61))
fl=mf.Manifold()
for i in range(1,17): fl+=lowp.translate((0,0,-.5*i))
P['backing']=main(P['backing']+(fl^mf.Manifold.cube((900,400,100),True).translate((0,0,bz+50.)))-grow(B['body'],gap)-grow(ch,gap))
def out(m,n): e=m.to_mesh(); t=trimesh.Trimesh(e.vert_properties[:,:3],e.tri_verts); t.export(f'{O}/{n}.stl'); print(n,t.is_watertight,len(t.faces),t.extents.round(1))
for k,m in P.items(): out(m,f'whole-{k}')
import pickle
ys=lambda m,x,w=.01: m^mf.Manifold.cube((w,400,400),True).translate((x,0,0))
# find a cut for the bright piece that misses every blade
c=min((x for x in np.arange(0,70,1.)),key=lambda x:(len(ys(P['chrome'],x,3).decompose()),abs(x-35)))
cut={'body':15.,'backing':-17.,'chrome':float(c)}; print('cuts',cut)
def half(m,x,s): return m^mf.Manifold.cube((600,400,400),True).translate((x+300*s,0,0))
s=ys(P['chrome'],cut['chrome']).bounding_box(); pin=mf.Manifold.cylinder(20,1.,1.,32,True).rotate((0,90,0)).translate((cut['chrome'],(s[1]+s[4])/2,s[2]+3.2))
P['chrome']=P['chrome']-pin   # 2.0 mm hole, 10 mm each way, for a pin of 1.75 mm filament
for k,m in P.items():
    for i,sg in enumerate((-1,1)):
        h=half(m,cut[k],sg); print(k,i+1,'solids',[round(q.volume()) for q in h.decompose()]); b=h.bounding_box(); h=h.translate((-b[0],-b[1],-b[2]))
        out(h,f'side-gill-{k}-left-{i+1}'); out(h.mirror((1,0,0)).translate((b[3]-b[0],0,0)),f'side-gill-{k}-right-{i+1}')
