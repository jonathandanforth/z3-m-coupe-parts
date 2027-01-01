exec(open('build.py').read().split("pickle.dump")[0])
PT=d['pt']; PTS=['bf','br','u1o','u1i','u2o','u2i','u3o','u3i','l1i','l2i','l3i','l3o','l1o','l2o','TL','BL','TR','BR']; pt={k:PT[i] for i,k in enumerate(PTS)}
fuse=lambda a,*b:a.fuse(*b).clean() if 0 else a.fuse(*b)
def pos(s): return cq.Solid(s.wrapped.Reversed()) if s.Volume()<0 else s
import trimesh
from mtest import M as MM
def mv(q): m=MM(q,.08,.25); return m.volume if m.is_watertight else -1
def pos(s): return cq.Solid(s.wrapped.Reversed()) if s.Volume()<0 else s
def one(s):
    v=sorted(s.Solids(),key=lambda q:-q.Volume())
    if len(v)>1: say('  pieces',[round(q.Volume(),1) for q in v][:6])
    return v[0]
Sl=lambda a,b_:slab(a,b_)[0]
im=lambda n:cq.Shape.importBrep(n+'.brep').Solids()[0]
import glob,sys
body=im('body'); cuts=[im(f'cut{i}') for i in range(len(glob.glob('cut*.brep')))]
if 'film' in sys.argv:
    PUy,PLy=d['PU'][:,1:],d['PL'][:,1:]; PUy=sm(PUy,len(PUy)*.1**2,90); PLy=sm(PLy,len(PLy)*.1**2,90)
    pw_=outline([pick(PUy,26),[PUy[-1],PLy[-1]],pick(PLy,22)[::-1],[PLy[0],PUy[0]]],700,900); film=Sl(d['F']+.2,d['F']).intersect(pw_).cut(im('rl'),*cuts)
    lo_=lambda y:barsec(y)[4]; Z=lambda y:float(pz(N(y))); ys=[405,412,420,430,445,465,490,530,570,600,632.9]
    sd=lambda a_,b_:outline([[(y,Z(y)+b_) for y in ys],[(ys[-1],Z(ys[-1])+b_),(ys[-1],Z(ys[-1])+a_)],[(y,Z(y)+a_) for y in ys[::-1]],[(ys[0],Z(ys[0])+a_),(ys[0],Z(ys[0])+b_)]],700,900)
    Lo=np.array([lo_(min(max(y,392),755)) for y in GY])[:,None]*np.ones((1,len(GZ))); kp=Sl(Lo-.12,Lo-45.); un=Sl(d['F']+.24,d['F']-60); stp=[q for k_ in((4.91,5.11),(-5.11,-4.91)) for q in sd(*k_).intersect(kp).cut(un).Solids() if q.Volume()>2]; say('rail sides',[round(q.Volume(),1) for q in stp])
    film=cq.Compound.makeCompound([q for q in film.Solids() if q.Volume()>5]+stp)
    fs=[q for q in film.Solids() if q.Volume()>5]; say('film',[(round(q.Volume(),1),q.isValid()) for q in fs]); cq.Compound.makeCompound(fs).exportBrep('black.brep')
if 'insert' in sys.argv:
    names=[f'blade{i}' for i in range(6)]+[f'tab{i}' for i in range(12)]; v0=mv(bar); r=bar
    for nm in names:
        q=im(nm); vq=mv(q)
        for k_,(dy,dx) in enumerate([(0,0),(.03,.02),(-.04,.03),(.06,-.02),(-.08,.04),(.1,.05)]):
            t=r.fuse(q.moved(cq.Location(V(dx,dy,0))),tol=1e-3 if k_%2 else None); v=[x for x in t.Solids()]
            if len(v)!=1 or not v[0].isValid(): continue
            v1=mv(v[0])
            if v0+.02*vq-20<v1<v0+vq+40: r,v0=v[0],v1; say(nm,'on at try',k_,round(vq)); break
        else: say('FAILED',nm,round(vq),[round(x.Volume()) for x in v])
    say('insert',r.isValid(),round(v0))
    r.exportBrep("insert.brep"); c_=r.intersect(body); say('insert against body',[ (round(q.Volume(),1),[round(t) for t in (q.BoundingBox().ymin,q.BoundingBox().ymax,q.BoundingBox().zmin,q.BoundingBox().zmax)]) for q in c_.Solids()])
if 'fit' in sys.argv:
    from scipy.interpolate import RectBivariateSpline
    import hfit as H; yy_,zz_=np.meshgrid(np.linspace(320,812,400),np.linspace(606,706,160),indexing='ij'); k=ev(cF,yy_.ravel(),zz_.ravel())-(H.Ff(yy_.ravel(),zz_.ravel(),np.load('hfit.npy'))+ref(yy_.ravel())); print('surface against its formula: max',abs(k).max().round(3),'99%',np.percentile(abs(k),99).round(3))
