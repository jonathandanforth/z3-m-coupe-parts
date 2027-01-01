"""Long clip plate behind the rear edge of the door panel, drawn again with one smooth face in front and one behind, rounded corners, and marks that follow the surface. Places are those of doorback.py."""
import sys; sys.path.insert(0,'work/w/build')
src=open('work/w/build/doorback.py').read().split('\n'); _i=next(k for k,l in enumerate(src) if l.startswith('# ---- brackets')); exec('\n'.join(src[:_i]))
import doorplate as DP, bspl, ccad, doorstretch
from surfmesh import fmesh
from scipy.interpolate import griddata
from scipy.ndimage import gaussian_filter as gf, maximum_filter as mfi
val=lambda s:s.is_valid if isinstance(s.is_valid,bool) else s.is_valid(); say=lambda *a:print(*a,flush=True); V=lambda s:fmesh(s,.08,.3).volume; big=lambda s:max(s.solids(),key=V)
W=DP.PLATE.intersection(F.OUT.buffer(-5)); W=max(getattr(W,'geoms',[W]),key=lambda q:q.area)
c_=np.array([(y,z) for y in np.arange(1766,1858,4.) for z in np.arange(526,738,4.) if W.contains(shapely.Point(y,z))]); xx=bk(c_)
gy=np.arange(1758,1866,6.); gz=np.arange(514,750,6.); Y,Z=np.meshgrid(gy,gz,indexing='ij'); rim=np.array([[BACK+EB(y)-.05 for z in gz] for y in gy]); k=np.isfinite(xx)
X=griddata(c_[k],xx[k],(Y,Z),method='nearest'); X=np.minimum(gf(mfi(X,3),2.5)+.1,rim-3.2)
u=(Y-1812)/54; v=(Z-632)/118; B=np.stack([u**i*v**j for i in range(4) for j in range(6) if i+j<6],-1); ins=np.array([[W.buffer(3).contains(shapely.Point(a,b)) for b in gz] for a in gy]); w=np.where(ins,1.,.05)
a=np.linalg.lstsq((B*w[...,None]).reshape(-1,B.shape[-1]),(X*w).ravel(),rcond=None)[0]; Xs=B@a; r=(Xs-X)[ins]; off=max(0.,float(np.quantile(-r,.98))); say('smooth plate face against the card back: mean',r.mean().round(2),'from',r.min().round(2),'to',r.max().round(2),'set back',round(off,2)); Xs=Xs+min(off,.6)
at=lambda y,z:float(np.stack([((y-1812)/54)**i*((z-632)/118)**j for i in range(4) for j in range(6) if i+j<6])@a)+min(off,.6)
S=lambda d:bspl.surf(np.dstack([Xs+d,Y,Z]),8,12,False)
def cut(d,s): q=Solid.extrude(S(d),Vector(60*s,0,0)); return q if V(q)>0 else -q
C={}
import os
def tst(t,s_):
    p=os.fork()
    if p==0:
        try: export_step(s_,'work/w/c13/tmpnew/tst.step')
        except Exception as e: print(e)
        os._exit(0)
    say('   export test',t,'ok' if os.waitpid(p,0)[1]==0 else 'CRASH')
def between(s,d0,d1):      # part of a prism between two parallels of the plate's face
    for d,sg in((d0,-1),(d1,1)):
        if (d,sg) not in C: C[d,sg]=cut(d,sg)
        s=s-C[d,sg]
    return s
def pts(g,t=.7): q=np.array(shapely.geometry.polygon.orient(g.simplify(t)).exterior.coords)[:-1]; return q
def pr(g,r,x0=620,x1=720):
    for rr in(r,r*.6,r*.3,.2):
        try:
            s=ccad.ry([tuple(p) for p in pts(g)],rr,x0,x1); s=s if V(s)>0 else -s
            if val(s) and abs(V(s)/(x1-x0)/g.area-1)<.05: return s
        except Exception as e: pass
    say('plain outline'); return pz(g,x0,x1)
pl=between(pr(W,4.),0,2.2); up=between(pr(shapely.affinity.translate(DP.UPPER,0,-7).intersection(W),2.),0,3.4); say('plate',val(pl),round(V(pl)),'upper',round(V(up))); tst('plate',pl); pl=big(pl+up); tst('upper',pl)
for P,(cy,cz) in((DP.PAD1,DP.CLIP[0]),(DP.PAD2,DP.CLIP[1])):
    Pi=P.intersection(F.OUT.buffer(-3)); x1=BACK+EB(cy)-.05; xl=at(cy,cz); pl=big(pl+(pr(Pi,2.5,xl+.2,x1)-pr(Pi.buffer(-1.8),1.,xl-3,x1-1.8))); pl=big(pl-Pos(xl-5,cy,cz)*Rot(0,90,0)*Cylinder(4.4,40,align=MINB)); say('pad',val(pl),round(V(pl))); tst('pad',pl)
def slot(a,b,w): a,b=np.array(a),np.array(b); d=(b-a)/np.linalg.norm(b-a); n=np.array([-d[1],d[0]])*w; q=[a+n,a-n,b-n,b+n]; return SP([tuple(p) for p in q])
for r_ in DP.RIBS:
    g_=slot(*r_,.8).intersection(W.buffer(-.3))
    if g_.area>1: pl=big(pl+between(pr(g_,.5,600,BACK+EB(1850 if r_[0][1]>600 else 1790)-.3),1.8,6))
tst('ribs',pl); say('ribs',val(pl),round(V(pl)))
by,bz=DP.BOSS; xb=at(by,bz); xm=BACK+EB(by)-.1; hb=max(3.,xm-xb)
pl=big(pl+Pos(xb+.6,by,bz)*Rot(0,90,0)*rev([(0,hb-.6),(5.2,hb-.6),(7.6,hb-1.4),(8.6,hb*.45),(9.3,1.),(9.3,0),(0,0)])); pl=big(pl-Pos(xb-6,by,bz)*Rot(0,90,0)*Cylinder(2.35,40,align=MINB)); pl=big(pl-Pos(xb-6,by,bz)*Rot(0,90,0)*Cylinder(6.4,hb+4.2,align=MINB)); tst('boss',pl); say('boss',val(pl),round(V(pl)))
for q in DP.SQ: pl=big(pl-pr(q,.6,600,720))
XC=lambda c,r,x0=640,h=80:Pos(x0,*c)*Rot(0,90,0)*Cylinder(r,h,align=MINB)
q=pl-MN; say('less panel',val(q),[round(V(s)) for s in q.solids()]); pl=big(q)
tst('openings, less panel',pl)
mk=[]
for c,r in((DP.DISC,11.2),(DP.DISC+[2.5,7.],4.6),(DP.DISC+[-4.4,-5.2],4.6),(DP.DISC+[5.8,-3.6],4.2)): mk.append(between(XC(c,r)-XC(c,r-.45),2.,2.45))
c0=np.array(DP.BOX.centroid.coords[0]); up_=math.atan2(*(DP.T([(775,768)])[0]-DP.T([(775,1000)])[0])[::-1]); u_=np.array([math.cos(up_),math.sin(up_)]); v_=np.array([-u_[1],u_[0]])
def label(t,c,h,ang):
    for f in extrude(Plane(origin=(650,*c),x_dir=(0,math.cos(ang),math.sin(ang)),z_dir=(1,0,0)).location*Text(t,font_size=h,font_path='/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf',align=(Align.CENTER,Align.CENTER)),60).solids(): mk.append(between(f,2.,2.45))
label('> ABS + PC <',c0-v_*2.6,3.6,up_); label('LH',DP.RH,10.,math.radians(-3)); mk.append(between(pz(DP.BOX,650,710)-pz(DP.BOX.buffer(-.45),640,720),2.,2.45))
print("before marks",round(V(pl)))
s_all=[]
mk=[q for m in mk for q in m.solids() if V(q)>.02]
say('marks',len(mk),[val(m) for m in mk].count(False))
REG.clear(); S=[]; c_=CAR(pl,False); tst('car',c_); tst('stretched',doorstretch.sol('door_clip_brackets',c_))
for p_ in [pl]+mk: q_=doorstretch.sol('door_clip_brackets',CAR(p_,False)); S+=list(q_.solids())
old=import_step('work/w/c13/all/door_clip_brackets.step').solids(); i=max(range(len(old)),key=lambda j:len(old[j].faces())); say('old plate',old[i].bounding_box(),'new',S[0].bounding_box(),len(S))
import pickle
from build123d import export_brep
for j,o_ in enumerate(S): export_brep(o_,f'work/w/c13/tmpnew/pl{j}.brep')
say('breps',len(S))
