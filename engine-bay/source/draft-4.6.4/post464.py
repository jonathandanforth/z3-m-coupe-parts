"""4.6.4, last step: wires that end on moved studs follow them, close neighbours get air"""
import sys,os,json,re
from apron464 import *
import trimesh
sys.path[:0]=['project/w/s3'];from clash463 import g
D='project/w/d3/';N='work/n464/';CH=set(json.load(open('work/fit464.json')))
def P(n,w):
    f=N+f'{w}/{n}.stl';return f if os.path.exists(f) and (n in CH or n.startswith(('panel-','front-'))) else D+f'{w}/{n}.stl'
def grow(k,e=.05):return M.Manifold.batch_boolean([k]+[k.translate(tuple(e*np.array(d))) for d in((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1))],M.OpType.Add)
def put(n,w,m):
    m.export(N+f'{w}/{n}.stl');CH.add(n)
L=open('work/fit.log').read();lz_=eval(re.search(r'lift of the left loom, mm (\{.*?\})',L)[1]);LY,LZ=map(np.array,zip(*sorted(lz_.items())));lz=lambda y:np.interp(y,LY,LZ)
def warp(n,f):
    for w in('stl','light'):
        m=trimesh.load(D+f'{w}/{n}.stl');V=np.asarray(m.vertices).copy();m.vertices=V+f(V);put(n,w,m)
S=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
off=lambda n:trimesh.load(P(n,'stl')).bounds.mean(0)-trimesh.load(D+f'stl/{n}.stl').bounds.mean(0)
# ground wire: one end on its terminal, the other in the loom
tv=off('ground-stud');ct=trimesh.load(D+'stl/ground-stud.stl').bounds.mean(0);print('ground stud moved',tv.round(2))
def f(V):w=S((V[:,2]-ct[2]-8)/25)[:,None];return tv*(1-w)+np.c_[V[:,0]*0,V[:,0]*0,lz(V[:,1])]*w
warp('ground-wire',f)
cr=trimesh.load(D+'stl/ground-stud-rear-right.stl').bounds.mean(0);rv=off('ground-stud-rear-right');print('rear right stud moved',rv.round(2))
warp('ground-cable-rear-right',lambda V:rv*(1-S((np.linalg.norm(V-cr,axis=1)-14)/50))[:,None])
def trim(a,*bs,e=.05,only=None):
    """a gives way to the others"""
    for w in('stl','light'):
        k=g(P(a,w));n0=len(k.decompose());v0=k.volume();r=k
        for b in bs:r=r-grow(g(P(b,'stl')),e)
        d=sorted(r.decompose(),key=lambda q:-q.volume());keep=d[:n0];m=unman(M.Manifold.batch_boolean(keep,M.OpType.Add).simplify(.004));print('  trim',a,w,'by',bs,'volume %.4f'%(sum(q.volume() for q in keep)/v0),'bodies',n0,'to',len(d),'lost',round(sum(q.volume() for q in d[n0:]),1),'tri',len(m.faces));put(a,w,m)
trim('ground-cable-rear-right','front-apron-right','ground-stud-rear-right') if 0 else None
trim('harness-clip','fender-harness');trim('hood-latch-cover','panel-plug-3')
trim('camber-plate','front-apron');trim('rear-inner-fender','front-apron');trim('rear-inner-fender-right','front-apron-right');trim('ground-wire','fender-harness','front-apron','ground-terminal') ;trim('ground-cable-rear-right','front-apron-right')
json.dump(sorted(CH),open('work/fit464.json','w'))
for n in sorted(CH):
    for w in('stl','light'):
        r=trimesh.load(N+f'{w}/{n}.stl')
        if not r.is_watertight or w=='stl' and len(r.faces)>20000:print('  CHECK',n,w,r.is_watertight,len(r.faces))
