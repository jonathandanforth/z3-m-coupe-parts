"""small parts that go with the new cowl cover: clips of the second hole pair, plug, screws, trimmed control box seal"""
import sys;sys.path[:0]=['project/w/cad3/sheets','work','project/w/s2']
import trimesh,numpy as np,manifold3d as M,cadquery as cq,shutil,os
from sdfkit import man,unman
import cowl45 as C
D='project/w/d3/';N='work/n45/';os.makedirs(N+'step',exist_ok=True)
def put(n,d):
    m=trimesh.load(D+f'stl/{n}.stl');m.apply_translation(d);m.export(N+n+'.stl');m.export(N+'fine/'+n+'.stl')
    w=cq.importers.importStep(D+f'step/{n}.step');cq.exporters.export(cq.Workplane(obj=cq.Compound.makeCompound([q.moved(cq.Location(cq.Vector(*map(float,d)))) for q in w.vals()]) if len(w.vals())>1 else w.val().moved(cq.Location(cq.Vector(*map(float,d))))),N+f'step/{n}.step',opt={'write_pcurves':False});print(n,np.round(d,1))
old=trimesh.load(D+'stl/cowl-cover.stl');new=trimesh.load(N+'fine/cowl-cover.stl')
def top(m,x,y):
    k,_,_=m.ray.intersects_location([[x,y,2000.]],[[0,0,-1.]],multiple_hits=True);return k[:,2].max() if len(k) else np.nan
O={'right-outer':'Ro','right-2':'R2','right-3':'R3','right-inner':'Ri','left-inner':'Li','left-3':'L3','left-2':'L2','left-outer':'Lo'}
for n,k in O.items():
    b=trimesh.load(D+f'stl/cowl-clip-{n}.stl').bounds.mean(0);x,y,a=C.CL[k];x0,y0=b[:2]
    if k[1]=='2':x0,y0=(-453 if x<0 else 453),697.
    elif k[1]=='o':x0,y0=(-612.5 if x<0 else 612.5),764.9
    elif k[1]=='3':x0,y0=(-288 if x<0 else 288),650.6
    else:x0,y0=(-80.2 if x<0 else 80.2),630
    dz=np.nanmean([top(new,x+q,y)-top(old,x0+q,y0) for q in(-8,8)]);d=(x-x0,y-y0,float(dz))
    for p in('cowl-clip-','cowl-clip-pin-'):put(p+n,d)
c=trimesh.load(D+'stl/wiper-hole-cap.stl');h=float(np.mean([top(new,-601+21*np.cos(t),656+21*np.sin(t))-top(old,-601+21*np.cos(t),656+21*np.sin(t)) for t in np.arange(0,6.2,.52)]));put('wiper-hole-cap',(0,0,h))
# control unit box seal: only its own part, up to the long seal it butts against
m=man(trimesh.load(D+'stl/control-box-seal.stl'));p=C.smp(C.SEALP,6);d=np.gradient(p,axis=0);d/=np.hypot(*d.T)[:,None];e=p+np.c_[d[:,1],-d[:,0]]*10.9;e=e[e[:,0]<-250]
P=[tuple(q) for q in e]+[(-250,700),(-760,700),(-760,e[0][1])];ar=sum(P[i-1][0]*P[i][1]-P[i][0]*P[i-1][1] for i in range(len(P)));P=P if ar>0 else P[::-1]
k=(m-M.CrossSection([np.array(P)]).extrude(300).translate((0,0,650)));q=sorted(k.decompose(),key=lambda a:-a.volume());print('box seal pieces',[round(a.volume()/1e3,1) for a in q]);t=trimesh.util.concatenate([unman(a) for a in q[:2]]);t.export(N+'control-box-seal.stl');t.export(N+'fine/control-box-seal.stl');print(t.is_watertight,t.bounds.round(1).tolist())

o=[];q=trimesh.load(D+'stl/cowl-intake-screws.stl').split()
H=trimesh.load(N+'fine/cowl-intake-hood.stl')
for t in((-563.5,701.5),(-423.5,656),(-366,588)):
    b=q[0].copy();c=b.bounds.mean(0);h=[top(w,*t) for w in((new,) if t[0]==-423.5 else (new,H,trimesh.load(N+'fine/cowl-intake-rim-right.stl')))];z=float(np.nanmax(h));b.apply_translation((t[0]-c[0],t[1]-c[1],z+1.7-b.bounds[1,2]));o.append(b);print('screw',t,np.round(h,1))
o=trimesh.util.concatenate(o);o.export(N+'cowl-intake-screws.stl');o.export(N+'fine/cowl-intake-screws.stl')
