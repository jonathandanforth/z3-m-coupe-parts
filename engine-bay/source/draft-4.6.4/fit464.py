"""4.6.4: the new sheets and their neighbours. Wires and clips are lifted onto the sheet, pins and plugs get true round holes, everything else is trimmed flush"""
import sys,os,json;from apron464 import *
import apron464 as A,trimesh
from scipy.ndimage import maximum_filter1d as MX
sys.path[:0]=['project/w/s3'];from clash463 import g as load_
D='project/w/d3/';N='work/n464/'
os.system('python3 apron464.py >work/ap.log; python3 panel464.py >work/pa.log')
K={'front-apron':man(trimesh.load('work/raw_L.stl')),'front-panel':man(trimesh.load('work/raw_P.stl'))}
t=trimesh.load('work/raw_R.stl');t.vertices[:,0]*=-1;t.invert();K['front-apron-right']=man(t)
TL=np.load('T_L.npz');fL=RB(TL['ys'],TL['xs'],TL['T'],s=0);TR=np.load('T_R.npz');fR=RB(TR['ys'],TR['xs'],TR['T'],s=0)
M_={}                                                                                   # changed parts: name -> {stl, light} meshes
def get(n,w):
    if n in M_:return M_[n][w]
    f=D+f'{w}/{n}.stl';return trimesh.load(f if os.path.exists(f) else D+f'stl/{n}.stl')
def setm(n,w,m):
    if n not in M_:M_[n]={q:get(n,q) for q in('stl','light')}
    M_[n][w]=m
# ---- lift of the left loom and the cable beside it
yb=np.arange(-300,165,4.);need=np.zeros(len(yb))
for n in('fender-harness','fender-cable'):
    v=get(n,'light');p,_=trimesh.sample.sample_surface(v,60000,seed=1);q=(p[:,0]<XE(p[:,1])-4)&(p[:,1]>-312);p=p[q];d=fL.ev(p[:,1],p[:,0])-p[:,2];i=np.clip(np.round((p[:,1]+300)/4).astype(int),0,len(yb)-1)
    for a,b in zip(i,d):need[a]=max(need[a],b if b<9 else 0)
lift=G1(MX(np.where(need>0,need+.15,0),7),3.5);lz=lambda y:np.interp(y,yb,lift);print('lift of the left loom, mm',dict(zip(yb[::8].astype(int).tolist(),lift[::8].round(1).tolist())))
for n in('fender-harness','fender-cable'):
    for w in('stl','light'):
        m=get(n,w);m=trimesh.Trimesh(m.vertices,m.faces)
        v,f=trimesh.remesh.subdivide_to_size(m.vertices,m.faces,1e9);V=np.asarray(m.vertices).copy();V[:,2]+=lz(V[:,1]);m.vertices=V;setm(n,w,m)
for n in 'cable-holder-12 cable-holder-14 cable-holder-27 cable-holder-01 cable-holder-15 cable-holder-05 cable-holder-16 hood-cable-clamp-1 hood-cable-clamp-2 harness-clip'.split():
    z=float(lz(get(n,'stl').bounds.mean(0)[1]))
    if z>.05:
        for w in('stl','light'):m=get(n,w).copy();m.apply_translation((0,0,z));setm(n,w,m)
        print('   ',n,'up',round(z,1))
# branch: lifted where it leaves the loom, still at its plug
n='fender-branch'
for w in('stl','light'):m=get(n,w).copy();V=np.asarray(m.vertices).copy();V[:,2]+=lz(V[:,1])*np.clip((V[:,2]-650)/25,0,1);m.vertices=V;setm(n,w,m)
def mk(n,w='stl'):
    if n in M_:return man(M_[n][w]) if man_ok(M_[n][w]) else load_mesh(M_[n][w])
    f=(N if os.path.exists(N+f'{w}/{n}.stl') and n in('panel-bolt','panel-bolt-front','panel-bolts-right','panel-clip-nuts') else D)+f'{w}/{n}.stl';return load_(f)
def man_ok(m):
    try:return man(m).status()==M.Error.NoError
    except Exception:return False
def load_mesh(m):
    k=M.Manifold()
    for b in m.split(only_watertight=False):
        try:k=k+man(b)
        except Exception:pass
    return k
P_=None
def PN(x,y):
    global P_
    if P_ is None:
        import panel464 as B;_,f,_h=B.build();P_=f
    h=2.;v=np.array([-(P_.ev(y,x+h)-P_.ev(y,x-h))/2/h,-(P_.ev(y+h,x)-P_.ev(y-h,x))/2/h,1.]);return v/np.linalg.norm(v)
PN(0,-500)
def SN(sh,c):
    """square to the sheet"""
    if sh=='front-panel':return PN(c[0],c[1])
    s=-1 if 'right' in sh else 1;f=fR if s<0 else fL;h=2.;gx=(f.ev(c[1],s*c[0]+h)-f.ev(c[1],s*c[0]-h))/2/h;gy=(f.ev(c[1]+h,s*c[0])-f.ev(c[1]-h,s*c[0]))/2/h;nn=np.array([-gx*s,-gy,1.]);return nn/np.linalg.norm(nn)
def move(ns,v):
    for n in ns:
        for w in('stl','light'):m=get(n,w).copy();m.apply_translation(v);setm(n,w,m)
def seat(sh,ns,mx=4.,eps=3.,nn=None):
    """push parts out along the sheet's normal until they rest on it"""
    k=mk(ns[0]);x=K[sh]^k
    if x.volume()<eps:return
    b=x.bounding_box();c=np.array([(b[i]+b[i+3])/2 for i in range(3)]);nn=SN(sh,c) if nn is None else nn;v0=x.volume()
    for t in np.arange(.1,mx+.05,.1):
        v=(K[sh]^k.translate(tuple(nn*t))).volume()
        if v<eps:break
    print(f'   seat {ns[0]} on {sh}: out {t:.1f} mm, shared {v0:.0f} to {v:.0f}');move(ns,nn*t)
def stem(sh,ns,gap=.25,rmax=9.):
    """flange rests on the sheet, stem goes through a round hole: the radius comes from the section just behind the sheet"""
    import cv2
    th=2.4 if sh=='front-panel' else 3.;k=mk(ns[0]);x=K[sh]^k
    if x.volume()<2:print('   stem',ns[0],'does not touch');return
    b=max(x.decompose(),key=lambda e:e.volume()).bounding_box();c=np.array([(b[i]+b[i+3])/2 for i in range(3)]);nn=SN(sh,c);s=-1 if 'right' in sh else 1
    top=(P_ if sh=='front-panel' else fR if s<0 else fL).ev(c[1],s*c[0]);a=np.cross(nn,[1,0,0]);a/=np.linalg.norm(a);e=np.cross(nn,a);R=np.array([a,e,nn]);o=np.array([c[0],c[1],float(top)])
    m=unman(k);V=(np.asarray(m.vertices)-o)@R.T;q=man(trimesh.Trimesh(V,m.faces))
    best=None
    for z in(-th-1.,-th-2.,-th-.3):
        S=[p for p in q.slice(z).to_polygons() if len(p)>2]
        if S:
            (cx,cy),r=cv2.minEnclosingCircle(np.vstack(S).astype('f4'));best=(cx,cy,r,z);break
    if best is None:print('   stem',ns[0],'nothing behind the sheet');return seat(sh,ns)
    cx,cy,r,z=best;cc=o+cx*a+cy*e
    if r>rmax:print(f'   stem {ns[0]}: behind the sheet radius {r:.1f}, too wide');return
    K[sh]=K[sh]-cyl(cc,nn,r+gap,th*1.6+3,72);v0=(K[sh]^k).volume()
    for t in np.arange(0,5.05,.1):
        v=(K[sh]^k.translate(tuple(nn*t))).volume()
        if v<1.5:break
    print(f'   stem {ns[0]} in {sh}: hole r {r+gap:.1f} at {cc.round(1).tolist()}, seated out {t:.1f}, shared {v0:.0f} to {v:.1f}')
    if v>=1.5:print('      NOT SEATED')
    elif t>0:move(ns,nn*t)
# ---- clamp of the left loom: a strap over the loom, its foot bolted to the shelf
def clamp():
    h=get('fender-harness','light').section([0,1,0],[0,26,0]).vertices;h=h[(h[:,0]>625)&(h[:,0]<655)&(h[:,2]>740)];c=(h.max(0)+h.min(0))[[0,2]]/2;r=float(np.ptp(h[:,[0,2]],axis=0).max()/2);print('   loom at the clamp',c.round(1),'r',round(r,2))
    CS=M.CrossSection;ci=lambda q,a,n=96:CS.circle(a,n).translate(tuple(q));t=2.
    z0=float(fL.ev(26.,667.))+.12;s1=float(fL.ev(26.,674.)-fL.ev(26.,660.))/14;L=lambda x:z0+s1*(x-667.)
    P=[(c[0]+(r+t/2)*np.cos(a),c[1]+(r+t/2)*np.sin(a)) for a in np.radians(np.arange(205,-16,-5.))]+[(657.5,L(657.5)+5.),(658.6,L(658.6)+2.3),(661.,L(661.)+t/2),(677.,L(677.)+t/2)]
    k=CS()
    for a,b in zip(P[:-1],P[1:]):
        if b[0]>676:a_,b_=ci(a,t/2,32),CS([[(b[0]-.01,b[1]-t/2),(b[0],b[1]-t/2),(b[0],b[1]+t/2),(b[0]-.01,b[1]+t/2)]])
        else:a_,b_=ci(a,t/2,32),ci(b,t/2,32)
        k=k+CS.batch_hull([a_,b_])
    k=k-ci(c,r+.03,128);e=k.extrude(18.)                                                # section in x,z; length along y
    e=e.transform(np.array([[1.,0,0,0],[0,0,-1.,26+9.],[0,1.,0,0]]))
    # foot seen from above: narrows to a round end over the bolt
    w=CS.batch_hull([CS.square((1,18)).translate((656.,17.)),ci((669.,26.),6.5)])+CS.square((60,18)).translate((597.,17.))
    e=e^w.extrude(900.);nn=np.array([-s1,0,1.]);nn/=np.linalg.norm(nn);o=np.array([669.,26.,L(669.)])
    hx=M.Manifold.cylinder(4.6,5.77,5.77,6)+M.Manifold.cylinder(1.1,7.,7.,64);hx=hx^M.Manifold.cylinder(4.6,8.2,4.9,64)
    b=hx+M.Manifold.cylinder(3.,2.85,2.85,48).translate((0,0,-2.5));u=nn;a=np.cross([0,1,0],u);b=b.transform(np.c_[a,[0,1.,0],u,o+u*(t-.06)])
    b=b-cyl(o,nn,2.95,0.1,48) if False else b
    k=(e-cyl(o,nn,3.1,12,64))+b;d=sorted(k.decompose(),key=lambda q:-q.volume());print('   clamp bodies',len(d),[round(q.volume()) for q in d]);return k
CL=clamp();m=unman(CL)
for w in('stl','light'):setm('harness-clip',w,m)
DR={'front-apron':'cable-holder-12 cable-holder-14 cable-holder-27 cable-holder-01 cable-holder-15 cable-holder-05 cable-holder-11 cable-holder-16 ground-stud hood-cable-clamp-1 hood-cable-clamp-2'.split(),
 'front-apron-right':'cable-holder-26 cable-holder-04 cable-holder-03 cable-holder-22 cable-holder-24 cable-holder-13 cable-holder-21 washer-tank-button cable-holder-20'.split(),
 'front-panel':'hood-latch-cover-rivet'.split()}
for sh,L in {'front-apron':[['strut-nut-1'],['strut-nut-2'],['strut-nut-3'],['ground-terminal','ground-stud'],['air-cleaner-bracket-front']],'front-apron-right':[['washer-tank-button']],'front-panel':[['latch-pad'],['warning-label','warning-label-print-left','warning-label-print-right']]}.items():
    for ns in L:seat(sh,ns,eps=12. if ns[0]=='paint-plate' else 3.)
def drill(sh,n):
    """true round hole for what passes the sheet, square to it"""
    k=mk(n);x=K[sh]^k;th=2.4 if sh=='front-panel' else 3.
    if x.volume()<1:return
    for b in x.decompose():
        if b.volume()<4:continue
        v=np.asarray(unman(b).vertices);c=b.bounding_box();c=np.array([(c[i]+c[i+3])/2 for i in range(3)])
        nn=SN(sh,c)
        d=(v-c)@nn;mid=v[d<d.min()+.8];q=mid-c-((mid-c)@nn)[:,None]*nn
        a=np.cross(nn,[1,0,0]);a/=np.linalg.norm(a);e=np.cross(nn,a);P=np.c_[q@a,q@e]
        import cv2
        (cx,cy),r=cv2.minEnclosingCircle(P.astype('f4'));cc=c+cx*a+cy*e;area=M.CrossSection.hull_points(P.astype(float)).area() if hasattr(M.CrossSection,'hull_points') else 0
        full=np.ptp(d)>th*.75
        if not full:continue
        print(f'   {sh}: hole for {n} at {cc.round(1).tolist()} radius {r+.2:.1f}, filled {area/np.pi/r**2:.2f}')
        if r>9.5:print('      too wide, left for trimming');continue
        K[sh]=K[sh]-cyl(cc,nn,r+.2,th*1.6+2,72)
for sh,L in {'front-apron':['fender-knob','apron-nut'],'front-apron-right':['fender-knob-right','ground-stud-right','ground-stud-rear-right','body-plug-right'],'front-panel':['panel-plug-1','panel-plug-2','panel-plug-3','front-panel-bolt','headlight-knob',]}.items():
    for n in L:stem(sh,[n],rmax=12 if n in('body-plug-right','headlight-knob') else 9.)
for sh,L in DR.items():
    for n in L:drill(sh,n)
# the outer aiming screw passes the front edge: one clean clearance
x=K['front-panel']^mk('headlight-aim-outer');v=np.asarray(unman(x).vertices);c_=M.CrossSection.hull_points(v[:,:2].astype(float)).offset(3.5,M.JoinType.Round,2,48).offset(-2.,M.JoinType.Round,2,48);K['front-panel']=K['front-panel']-c_.extrude(900)
# clip nuts of the front panel's outer bolts: even air round them in the inner fenders
cn=load_(N+'light/panel-clip-nuts.stl');cn=M.Manifold.batch_boolean([cn.translate(tuple(.3*np.array(d)/max(1,np.linalg.norm(d)))) for d in np.ndindex(3,3,3) for d in [np.array(d)-1]],M.OpType.Add)
for sh in('front-apron','front-apron-right'):
    g0=K[sh].genus();v0=K[sh].volume();K[sh]=max((K[sh]-cn).decompose(),key=lambda e:e.volume());print('clip nut slots',sh,'genus',g0,'to',K[sh].genus(),'volume',round(v0-K[sh].volume()))
for sh in K:
    d=sorted(K[sh].decompose(),key=lambda q:-q.volume());print(sh,'bodies',len(d),[round(q.volume()) for q in d[1:4]],'genus',d[0].genus());K[sh]=d[0];m=unman(d[0]);m.export(f'work/fit_{sh}.stl')
# the two clip nuts are U's over the panel's edge, the barrel stands in a tight slot
import cv2
def best_lift(n,v0):
    k=mk(n);o=[]
    for t in np.arange(-2,2.6,.25):
        x=K['front-panel']^k.translate(tuple(v0+np.array([0,0,t])));o.append((x.volume()+2*abs(t),t))
    return v0+np.array([0,0,min(o)[1]])
for n_,v in(('panel-clip-1',np.array([-2.2,0,-.5])),('panel-clip-2',None)):
  v=best_lift(n_,np.zeros(3)) if v is None else v;move([n_],v);k=mk(n_);x=K['front-panel']^k;b=max(x.decompose(),key=lambda e:e.volume());q=np.asarray(unman(b).vertices);(cx,cy),r=cv2.minEnclosingCircle(q[:,:2].astype('f4'));cc=np.array([cx,cy,q[:,2].mean()])
  print('   '+n_+' moved',v.round(2),'barrel at',cc.round(1),'r',round(r,2),'pieces',[round(e.volume(),1) for e in x.decompose()])
  sl=[M.CrossSection.hull_points(np.asarray(unman(e).vertices)[:,:2].astype(float)).offset(.35,M.JoinType.Round,2,48) for e in x.decompose() if e.volume()>3];K['front-panel']=K['front-panel']-M.CrossSection.batch_hull(sl).extrude(900);K['front-panel']=max(K['front-panel'].decompose(),key=lambda e:e.volume());print('      left in the sheet',round((K['front-panel']^k).volume(),1),'genus',K['front-panel'].genus())
unman(K['front-panel']).export('work/fit_front-panel.stl')
# the paint sticker and its lettering follow the sheet
S_=unman(K['front-apron']);p=get('paint-plate','stl');c,nn=trimesh.points.plane_fit(p.vertices);nn=nn if nn[1]<0 else -nn;ax=np.cross(nn,[0,0,1.]);ax/=np.linalg.norm(ax);ay=np.cross(nn,ax)
q,_=trimesh.sample.sample_surface(p,4000,seed=2);l,i,_=S_.ray.intersects_location(q+nn*25,np.tile(-nn,(len(q),1)),multiple_hits=False);d=(l-q[i])@nn
B=lambda v:np.c_[(v-c)@ax/40,(v-c)@ay/15,((v-c)@ax/40)**2,((v-c)@ax/40)*((v-c)@ay/15),((v-c)@ay/15)**2,((v-c)@ax/40)**3,np.ones(len(v))]
co=np.linalg.lstsq(B(q[i]),d,rcond=None)[0];back=np.array([d_-B(q_[None])[0]@co for d_,q_ in zip(d,q[i])]);off=np.percentile(back,99.9)+.02;print('   sticker follows the sheet, offset',round(off,2),'plate thickness seen',np.percentile(back,[1,50,99]).round(2))
for n in('paint-plate','paint-plate-text'):
    for w in('stl','light'):m=get(n,w).copy();V=np.asarray(m.vertices);m.vertices=V+nn*(B(V)@co+off)[:,None];setm(n,w,m)
c_p,nn_p,B_p=c,nn,(lambda v:B(v)@co+off)
print('      shared',[round((K['front-apron']^mk(n)).volume(),1) for n in('paint-plate','paint-plate-text')])
# ---- trim the neighbours flush
def grow(k,e=.05):return M.Manifold.batch_boolean([k]+[k.translate(tuple(e*np.array(d))) for d in((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1))],M.OpType.Add)
def hgt(e,sh):
    v=np.asarray(unman(e).vertices)
    if sh=='front-panel':t=P_.ev(v[:,1],v[:,0])
    else:s=-1 if 'right' in sh else 1;t=(fR if s<0 else fL).ev(v[:,1],s*v[:,0])
    return float(np.median(v[:,2]-t))
KEEP={}
def sort_(L,n0,sh,n,w):
    """one body stays one body: the larger piece; the choice made for the print mesh also holds for the page mesh"""
    if len(L)<=n0:return L
    L=sorted(L,key=lambda e:-e.volume());h=[hgt(e,sh) for e in L]
    if w=='stl':print('      pieces (volume, height over the sheet):',[(round(e.volume()),round(x,1)) for e,x in zip(L,h)]);KEEP[n]=h[0]
    return [min(L[:3],key=lambda e:abs(hgt(e,sh)-KEEP[n]))] if n0==1 else L[:n0]
SK=set(K)|{'rear-inner-fender','rear-inner-fender-right','camber-plate','panel-clip-nuts','panel-bolt','panel-bolt-front','panel-bolts-right'}
import struct
def bb(f):d=np.fromfile(f,dtype=np.uint8)[84:].reshape(-1,50)[:,12:48].copy().view('<f4').reshape(-1,3);return d.min(0),d.max(0)
for sh,k in K.items():
    lo=np.array(k.bounding_box()[:3]);hi=np.array(k.bounding_box()[3:]);G_=None
    for f in sorted(os.listdir(D+'stl')):
        n=f[:-4]
        if n in SK:continue
        l,h=(M_[n]['stl'].bounds if n in M_ else bb(D+'stl/'+f))
        if (l>hi).any() or (h<lo).any():continue
        q=mk(n);v=(k^q).volume()
        if v<2:continue
        b=k.trim_by_plane((1,0,0),l[0]-3).trim_by_plane((-1,0,0),-h[0]-3).trim_by_plane((0,1,0),l[1]-3).trim_by_plane((0,-1,0),-h[1]-3);gk=grow(b)
        for w in('stl','light'):
            p=mk(n,w);v0=p.volume();n0=len(p.decompose());r=p-gk;d=r.decompose();keep=[e for e in d if e.volume()>max(6,.02*v0)];keep=sort_(keep,n0,sh,n,w) if n!='paint-plate-text' else [e for e in d if e.volume()>.02 and not S_.ray.intersects_any([max(np.asarray(unman(e).vertices),key=lambda q:q@nn_p)+.02*nn_p],[nn_p])[0]];r=M.Manifold.batch_boolean(keep,M.OpType.Add)
            if w=='stl':print(f'   {n}: {v:.0f} mm3 trimmed by {sh}, volume {r.volume()/v0:.3f}, pieces {n0} to {len(keep)}, crumbs {len(d)-len(keep)}')
            setm(n,w,unman(r.simplify(.004)))
json.dump(sorted(M_),open('work/fit464.json','w'))
for n in M_:
    for w in('stl','light'):
        m=M_[n][w];m.export(N+f'{w}/{n}.stl');r=trimesh.load(N+f'{w}/{n}.stl')
        if not r.is_watertight or len(r.faces)>20000 and w=='stl':print('  CHECK',n,w,r.is_watertight,len(r.faces))
