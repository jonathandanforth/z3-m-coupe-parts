"""4.6.4: front panel over the radiator on an even net: surface and outlines of 4.6 (panel46.py) at their places, flat seats for the outer bolts, true round holes"""
import sys,os
from apron464 import *
import apron464 as A
sys.path[:0]=['project/w/s2/t46','engine-bay/source/draft-4.6']
from field46 import tps
import panel46 as P6
from press import poly
_cap={}
P6.make=lambda n,z,dom,outer,holes,t,cr,**k:_cap.update(z=z,outer=outer,holes=holes,t=t)
P6.front_panel()
HP=1.25;px=np.arange(-688,689,HP);py=np.arange(-570,-218,HP);PX,PY=np.meshgrid(px,py);TP=2.4
def field():
    x0=np.arange(-696,697,1.5);y0=np.arange(-586,-218,1.5);X0,Y0=np.meshgrid(x0,y0);Z=GF(_cap['z'](X0,Y0),1.1/1.5,mode='nearest');d=tps(np.c_[X0.ravel(),Y0.ravel(),Z.ravel()])
    D=[RB(y0,x0,d[:,i].reshape(X0.shape),s=0) for i in range(3)];zi=RB(y0,x0,Z,s=0);a,b=PX.copy(),PY.copy()
    for _ in range(8):a,b=PX-D[0].ev(b,a),PY-D[1].ev(b,a)
    T=zi.ev(b,a)+D[2].ev(b,a);mv=lambda o:(lambda o:np.c_[o[:,0]+D[0].ev(o[:,1],o[:,0]),o[:,1]+D[1].ev(o[:,1],o[:,0])])(np.array(o,float))
    return T,mv(poly(_cap['outer'],e=.01,mx=3)),[mv(poly(h,e=.01,mx=3)) for h in _cap['holes']],D
def seats(T):
    for s in(1,-1):
        for x,y in BOLT:
            r=np.hypot(s*PX-x,(PY-y)/CO);w=1-sm((r-11.5)/12.);T=T*(1-w)+w*(PAD(PY)+.45/CO*0+(1.5+.15)/CO+TP/CO)
    return T
def grid(xs_,ys_):A.xs,A.ys=xs_,ys_;A.X,A.Y=np.meshgrid(xs_,ys_)
def ccw(p):return p if np.sum(p[:,0]*np.roll(p[:,1],-1)-np.roll(p[:,0],-1)*p[:,1])>0 else p[::-1]
def build():
    T,o,H_,D=field();T=seats(T);grid(px,py);U=under(T,TP);k=man(slab(T,U));c=M.CrossSection([ccw(o)]);k=k^c.extrude(1200)
    f=RB(py,px,T,s=0);h=M.CrossSection([ccw(q) for q in H_]);k=k-h.extrude(1200)
    for s in(1,-1):
        for x,y in BOLT:q=M.Manifold.cylinder(40,3.5,3.5,64,True).transform(PF(x,y));k=k-(q if s>0 else q.mirror((1,0,0)))
    return k,f,H_
if __name__=='__main__':
    k,f,H_=build();d=k.decompose();print(k.status(),k.num_tri(),len(d),'genus',k.genus(),round(k.volume()));k=max(d,key=lambda q:q.volume());m=unman(k);m.export('work/raw_P.stl');print(m.bounds.round(1).tolist())
    # against the delivered panel
    t=trimesh.load('project/w/d3/light/front-panel.stl');p,i=trimesh.sample.sample_surface(t,6000,seed=1);n=t.face_normals[i];k_=n[:,2]>.6;p=p[k_];e=p[:,2]-f.ev(p[:,1],p[:,0]);print('height against 4.6.3',np.percentile(e,[1,5,50,95,99]).round(2))
    for q in H_:print(q.mean(0).round(1),np.round((q.max(0)-q.min(0)),1))
