"""Left taillight, back redrawn to the measured steel (draft 4). Car mm."""
import sys; sys.path.insert(0,'work/w')
from lib import *
import lib
from scipy.interpolate import RegularGridInterpolator as RGI
from scipy.ndimage import gaussian_filter,distance_transform_edt
SRC='work/m-coupe-master/for-other-threads-2027-01-01/taillight/'
lib.OUTDIR=OUTDIR='work/w/t4/out'
# The lamp's details were measured against the first draft of the steel; they move with the steel as one rigid piece.
J0=json.load(open(SRC+'tail-panel-first-draft-OLD.json')); which=sys.argv[1:]
want=lambda n: not which or any(n.startswith(w) for w in which if w!='move')
J=json.load(open(SRC+'tail-panel.json')); H={k:v['center'] for k,v in J['holes'].items()}; FG=J['face_grid']
_k=[k for k in H if k in J0['holes']]; _a=np.array([J0['holes'][k]['center'] for k in _k]); _b=np.array([H[k] for k in _k]); _u,_,_v=np.linalg.svd((_a-_a.mean(0)).T@(_b-_b.mean(0))); _r=_v.T@np.diag([1,1,np.sign(np.linalg.det(_v.T@_u.T))])@_u.T
MV=lambda *p:_r@(np.array(p,float)-_a.mean(0))+_b.mean(0); off=lambda *p:MV(*p)-np.array(p,float)
if 'move' in sys.argv: print('rotation about Z',round(math.degrees(math.atan2(_r[1,0],_r[0,0])),2),'leftover mm',dict(zip(_k,[(MV(*p)-q).round(1).tolist() for p,q in zip(_a,_b)])))
SX,SZ=np.array(FG['x'],float),np.array(FG['z'],float); SY=np.array([[np.nan if q is None else q for q in r] for r in FG['y']],float).T
def fillgrid(y):   # holes in the sheet: the smoothest surface through what surrounds them
    import scipy.sparse as sp, scipy.sparse.linalg as sl
    n,m=y.shape; I=np.arange(n*m).reshape(n,m); R=[]; 
    for a,b,c in ((I[:-2],I[1:-1],I[2:]),(I[:,:-2],I[:,1:-1],I[:,2:])):
        a,b,c=a.ravel(),b.ravel(),c.ravel(); k=np.arange(len(a)); R.append(sp.csr_matrix((np.r_[np.ones(len(k)),-2*np.ones(len(k)),np.ones(len(k))],(np.r_[k,k,k],np.r_[a,b,c])),(len(k),n*m)))
    D=sp.vstack(R).tocsr(); u=np.isnan(y.ravel()); x=y.ravel().copy(); x[u]=sl.spsolve((D[:,u].T@D[:,u]+1e-9*sp.eye(u.sum())).tocsc(),-D[:,u].T@(D[:,~u]@x[~u])); return np.clip(x.reshape(n,m),np.nanmin(y),np.nanmax(y))
SY=fillgrid(SY)
steel=RGI((SX,SZ),SY,bounds_error=False,fill_value=None); ST=lambda x,z:steel(np.stack([np.clip(x,SX[0],SX[-1]),np.clip(z,SZ[0],SZ[-1])],-1))
GAP=4.                                                                # 1 mm sheet and 3 mm gasket
# ------ raster of the bent lens skin
X=np.arange(378,732,1.5); Z=np.arange(562,758,1.5); GX,GZ=np.meshgrid(X,Z,indexing='ij')
def raster():
    f='work/w/t4/skin.npy'
    if os.path.exists(f): return np.load(f)
    Y=np.full(GX.shape,np.nan)
    for n in ('red','clear_turn','clear_reverse'):
        m=trimesh.load(SRC+f'taillight_lens_{n}.stl'); t=m.triangles; 
        for a,b,c in t:                                                # painter: highest y at every grid point under the triangle
            i0,i1=np.searchsorted(X,[min(a[0],b[0],c[0]),max(a[0],b[0],c[0])]); j0,j1=np.searchsorted(Z,[min(a[2],b[2],c[2]),max(a[2],b[2],c[2])])
            if i0>=i1 or j0>=j1: continue
            x,z=GX[i0:i1,j0:j1],GZ[i0:i1,j0:j1]; d=(b[2]-c[2])*(a[0]-c[0])+(c[0]-b[0])*(a[2]-c[2])
            if abs(d)<1e-9: continue
            u=((b[2]-c[2])*(x-c[0])+(c[0]-b[0])*(z-c[2]))/d; v=((c[2]-a[2])*(x-c[0])+(a[0]-c[0])*(z-c[2]))/d; w=1-u-v; k=(u>-1e-6)&(v>-1e-6)&(w>-1e-6); y=u*a[1]+v*b[1]+w*c[1]
            Y[i0:i1,j0:j1]=np.where(k,np.fmax(Y[i0:i1,j0:j1],y),Y[i0:i1,j0:j1])
    np.save(f,Y); return Y
YK=raster(); bad=np.isnan(YK); ix=distance_transform_edt(bad,return_distances=False,return_indices=True); YF=gaussian_filter(YK[tuple(ix)],1.6)
gx,gz=np.gradient(YF,1.5); SL=np.minimum(np.sqrt(1+gx**2+gz**2),2.6)
skin=RGI((X,Z),YF,bounds_error=False,fill_value=None); slope=RGI((X,Z),gaussian_filter(SL,2),bounds_error=False,fill_value=None)
q_=lambda x,z:np.stack([np.clip(x,X[0],X[-1]),np.clip(z,Z[0],Z[-1])],-1)
FR=lambda x,z,d:skin(q_(x,z))-d*slope(q_(x,z))                        # depth d below the lens skin, seen along the car
# ------ back of the housing: follows the steel, pressed ribs smoothed away but never closer than 2.6 mm to the sheet
fx=np.arange(372,735,2.); fz=np.arange(556,765,2.); BX,BZ=np.meshgrid(fx,fz,indexing='ij')
def rpanel():
    f='work/w/t4/panel.npy'
    if os.path.exists(f): return np.load(f)
    R=np.full(BX.shape,np.nan)
    for a,b,c in trimesh.load(SRC+'tail_panel.stl').triangles:
        i0,i1=np.searchsorted(fx,[min(a[0],b[0],c[0]),max(a[0],b[0],c[0])]); j0,j1=np.searchsorted(fz,[min(a[2],b[2],c[2]),max(a[2],b[2],c[2])])
        if i0>=i1 or j0>=j1: continue
        x,z=BX[i0:i1,j0:j1],BZ[i0:i1,j0:j1]; d=(b[2]-c[2])*(a[0]-c[0])+(c[0]-b[0])*(a[2]-c[2])
        if abs(d)<1e-9: continue
        u=((b[2]-c[2])*(x-c[0])+(c[0]-b[0])*(z-c[2]))/d; v=((c[2]-a[2])*(x-c[0])+(a[0]-c[0])*(z-c[2]))/d; w=1-u-v; k=(u>-1e-6)&(v>-1e-6)&(w>-1e-6); y=u*a[1]+v*b[1]+w*c[1]; R[i0:i1,j0:j1]=np.where(k,np.fmax(R[i0:i1,j0:j1],y),R[i0:i1,j0:j1])
    np.save(f,R); return R
RP=rpanel(); print('sheet',np.isfinite(RP).mean().round(2)); RF=fillgrid(RP); sheet=RGI((fx,fz),RF,bounds_error=False,fill_value=None)      # outer face of the sheet itself, its holes bridged
raw=np.max([sheet(np.stack([np.clip(BX+a,fx[0],fx[-1]),np.clip(BZ+b,fz[0],fz[-1])],-1))+math.sqrt(max(9-a*a-b*b,0)) for a in range(-3,4) for b in range(-3,4) if a*a+b*b<=9],0)      # 3 mm true distance everywhere, also beside the steep inner flange
sm=gaussian_filter(raw,2.5); BY=np.maximum(sm,raw-.3); BY=gaussian_filter(BY,1.); back=RGI((fx,fz),BY,bounds_error=False,fill_value=None); bq=lambda x,z:np.stack([np.clip(x,fx[0],fx[-1]),np.clip(z,fz[0],fz[-1])],-1)
BK=lambda x,z,o=0.:np.minimum(back(bq(x,z))+o,FR(x,z,9.)+o)            # thin outer end: never in front of the lens's own depth
SC=lambda f,x,z:float(np.ravel(f(np.array([float(x)]),np.array([float(z)])))[0])
def fgrid(p,m=3,st=1.): a,b,c,d=p.bounds; return np.meshgrid(np.linspace(a-m,c+m,int((c-a+2*m)/st)+2),np.linspace(b-m,d+m,int((d-b+2*m)/st)+2),indexing='ij')
def ly(p,f,b):                                                         # solid over polygon p between y=b(x,z) and y=f(x,z)
    x,z=fgrid(p); g=lambda q:q(x,z) if callable(q) else np.full(x.shape,float(q)); F,B=g(f),g(b); B=np.minimum(B,F-.02); return grid((np.stack([x,F,z],-1),np.stack([x,B,z],-1)))^prism(p,2700,3300)
old=trimesh.load(SRC+'taillight_housing.stl')
def sil():
    f='work/w/t4/sil.npy'
    if not os.path.exists(f):
        cs=M(old).rotate([90,0,0]).project(); P=max([Polygon(c) for c in cs.to_polygons()],key=lambda p:p.area); np.save(f,np.array(P.exterior.coords))
    return Polygon(np.load(f))
S0=sil(); S0=S0 if S0.bounds[1]>0 else affinity.scale(S0,1,-1,origin=(0,0)); L0=S0.buffer(.4).simplify(.03); O=sq(L0,2.9).simplify(.05); O2=sq(L0,8.).simplify(.05)
_m=np.array([L0.contains(Point(a,b)) for a,b in zip(GX.ravel(),GZ.ravel())]); _p=lambda x,z:np.stack([((x-550)/170)**i*((z-660)/90)**j for i in range(5) for j in range(4) if i+j<5],-1); _w=np.linalg.lstsq(_p(GX.ravel()[_m],GZ.ravel()[_m]),FR(GX,GZ,38.).ravel()[_m],rcond=None)[0]
MID=lambda x,z:(lambda a,b:.5*(a+b+np.sqrt((a-b)**2+16)))(BK(x,z,1.),_p(x,z)@_w)      # below this even line the body steps in, clear of the rain channel
def channel():   # where the rain channel reaches into the lamp's outline behind the lens part
    f='work/w/t4/chan.npy'
    if not os.path.exists(f):
        k=M(trimesh.load(SRC+'hatch_opening.stl'))^ly(O2,lambda x,z:FR(x,z,34.),lambda x,z:BK(x,z,-.5)); q=[np.array(c)*[1,-1] for c in k.rotate([90,0,0]).project().to_polygons()] if not k.is_empty() else []
        q=[c if c[:,1].mean()>0 else c*[1,-1] for c in q]; np.save(f,np.array([np.r_[[[len(q),0]]]]+[np.r_[[[len(c),0]],c] for c in q],dtype=object) if 0 else np.concatenate([np.c_[np.full(len(c),n),c] for n,c in enumerate(q)]) if q else np.zeros((0,3)))
    a=np.load(f); return [Polygon(a[a[:,0]==n][:,1:]).buffer(0) for n in np.unique(a[:,0])]
CH=channel(); print('channel',[tuple(round(v) for v in c.bounds) for c in CH if c.area>1])
CH=[c for c in CH if c.area>1 and c.bounds[1]>700]; NY=3031.      # only the small corner above the turn signal gets a notch; the other overlap is the car model's to settle
# ------ seats of the bulb holders: y of the face the holder's disc turns against, from the photographed mouths of the plug shafts
SEAT={'turn':2990.3,'reverse':3014.3,'tail':2970.7,'brake':2995.6}; LONG={'turn':0,'reverse':0,'tail':90,'brake':90}
C={k:(H[k][0],H[k][2]) for k in SEAT}; h0=J0['holes']; SEAT={k:float(MV(h0[k]['center'][0],v,h0[k]['center'][2])[1]) for k,v in SEAT.items()}; C['reverse']=(H['reverse'][0]-1.5,H['reverse'][2]-1.4); C['turn']=(C['turn'][0]-.9,C['turn'][1]+.5); RX,RZ=C['reverse'][0]-430.8,C['reverse'][1]-659.2
FC=(H['fog'][0]-.6,H['fog'][2]+.4); _c=(h0['fog']['center'][0]-.6,h0['fog']['center'][2]+.4); FX,FZ=FC[0]-_c[0],FC[1]-_c[1]; FSEAT=float(MV(_c[0],3016.,_c[1])[1])+.7
WX,WZ=H['window'][0]-h0['window']['center'][0],H['window'][2]-h0['window']['center'][2]; WY=float(off(482.6,3005.,627.4)[1]); SCR=(445.4+FX,597.4+FZ)
WIN=sbox(461.6+WX,597.2+WZ,500.6+WX,657.8+WZ); WF=3016.+WY                          # pocket for the connector, and its floor
TS=[(J['studs'][k]['steel'][0],J['studs'][k]['steel'][2]) for k in ('stud_1','stud_2')]                            # the two measured studs; how the hidden outer end is held is not known
def fr(k): # local: u short side of the shaft, v long side, w into the cabin
    a=math.radians(LONG[k]); s=np.array([.86,.5]); s/=np.linalg.norm(s); s=np.array([s[0]*math.cos(a)-s[1]*math.sin(a),s[0]*math.sin(a)+s[1]*math.cos(a)]); x,z=C[k]; return cq.Location(cq.Plane(V(x,SEAT[k],z),xDir=V(s[0],0,s[1]),normal=V(0,-1,0)))
disc=lambda c,r:Point(c).buffer(r,quad_segs=24)
ycyl=lambda c,r,y0,y1:prism(disc(c,r),min(y0,y1),max(y0,y1))
if want('taillight_housing'):
    t=2.; ring=L0.buffer(1).difference(sq(L0,4.9)); K=M(old)^ly(ring,3200,lambda x,z:np.maximum(BK(x,z),FR(x,z,17.5)))     # flange and rim as fitted to the lens
    A=[K,ly(O.difference(sq(O,t)),lambda x,z:FR(x,z,7.),BK),ly(O.difference(sq(O2,t)),lambda x,z:MID(x,z)+2.,MID),ly(O2.difference(sq(O2,t)),lambda x,z:MID(x,z)+1.,BK),ly(O,lambda x,z:BK(x,z,t),BK)]
    z1=640.6; walls=unary_union([LineString([(501.8,556),(501.8,772)]),LineString([(598.6,556),(598.6,690)]),LineString([(300,z1),(501.8,z1)]),LineString([(501.8,689.4),(598.6,689.4),(638,687),(666,682.),(760,680)])]).buffer(.9,cap_style=2,join_style=2).intersection(sq(O,.5))
    A.append(ly(walls,lambda x,z:FR(x,z,7.),BK))
    cut=[];post=[]
    for k in SEAT:
        c=C[k]; s=SEAT[k]; b=SC(BK,c[0],c[1]); R=19.2; rim=disc(c,R+1.5).intersection(sq(O,.3)); lo=min(s-0,b); 
        A.append(ly(rim,lambda x,z:np.maximum(s+2.4,BK(x,z,t)),BK)); cut.append(ycyl(c,R,2700,s))
        post.append(ycyl(c,13.3,s+2.4,s+10)); A.append(ycyl(c,16.,s,s+2.4)); post.append(ycyl(c,13.-.6-1.5,s-5,s+9))          # bore 10.9 for the cup
        for a in (20,140,260): a+=LONG[k]; post.append(prism(affinity.rotate(affinity.translate(sbox(9,-3.2,13.2,3.2),c[0],c[1]),a,origin=c),s-5,s+9))
        A.append(mm(rev([(13.8,-1.9),(15.8,-1.9),(15.8,.3),(13.8,.3)],(c[0],s,c[1]))))                            # collar round the disc
        cut.append(prism(affinity.rotate(affinity.translate(sbox(0,-22,22,3),c[0],c[1]),60+LONG[k],origin=c).intersection(disc(c,16.4)),s-3,s-.02))
    for q in CH: A.append(ly(q.buffer(4.5).intersection(O2),NY+1.5,BK)); cut.append(prism(q.buffer(2.5),2700,NY-.5))
    # blank cover opening
    c=FC; A.append(ly(disc(c,19.4).union(disc(SCR,5.6)).intersection(sq(O,.3)),FSEAT+2.4,BK)); cut.append(prism(disc(c,18.2).union(disc(SCR,4.2)),2700,FSEAT)); post.append(ycyl(c,11.,FSEAT-1,FSEAT+9))
    for a in (20,140,260): post.append(prism(affinity.rotate(affinity.translate(sbox(9,-3.2,13.2,3.2),*c),a,origin=c),FSEAT-1,FSEAT+9))
    sc=SCR; A.append(ycyl(sc,3.6,FSEAT-3.,FSEAT+7)); post.append(ycyl(sc,1.2,FSEAT-4,FSEAT+6))
    # connector pocket
    A.append(ly(WIN.buffer(1.8,join_style=1).intersection(sq(O,.3)),WF+2.,BK)); cut.append(prism(WIN,2700,WF)); post.append(prism(sbox(474.2+WX,614.6+WZ,488.8+WX,641.4+WZ),WF-1,WF+5))
    for x,z in TS: y=SC(BK,x,z); A.append(ly(disc((x,z),6.4),y+9,BK)); post.append(ycyl((x,z),2.45,y-4,y+7))
    RB=unary_union([LineString([(x_,570),(x_,750)]) for x_ in (395,452,508,556,604,650,668,684)]+[LineString([(380,z_),(715,z_)]) for z_ in (584,645,676,724)]).buffer(.8,cap_style=2).intersection(sq(O2,9.))
    for k in SEAT: RB=RB.difference(disc(C[k],18.9))
    RB=RB.difference(disc(FC,19.6)).difference(WIN.buffer(2)); 
    for p in TS: RB=RB.difference(disc(p,10.5))
    A+=[ly(g,lambda x,z:BK(x,z,.5),lambda x,z:BK(x,z,-1.)) for g in geoms(RB)]
    k=(add(*A)^add(prism(O2,2700,3300),ly(L0.buffer(1),lambda x,z:0*x+3250,MID)))-add(*cut); k=k-add(*post)-add(*[M(trimesh.load(SRC+n+'.stl')) for n in ('tail_panel','taillight_gasket','taillight_lens_red','quarter_left','rear_bumper')]); k=k^ly(L0.buffer(.5),lambda x,z:np.maximum(FR(x,z,1.),0),2700) if 0 else k
    k=k.simplify(.01); P=T(k).split(only_watertight=False); print([round(p.volume) for p in P if p.volume>20]); save('taillight_housing',None,max(P,key=lambda q:q.volume))
if want('taillight_back_gasket'):
    G=sq(O2,.4).difference(sq(O2,7.5))
    for k in SEAT: G=G.difference(disc(C[k],20.5))
    G=G.difference(unary_union([q.buffer(2.6) for q in CH])).difference(disc(FC,20.5)).difference(disc(TS[1],3.2)).difference(disc(TS[0],3.2)).simplify(.05); g=max(geoms(G),key=lambda q:q.area); print('gasket pieces',[round(q.area) for q in geoms(G)])
    k=ly(g,lambda x,z:BK(x,z,.5),lambda x,z:BK(x,z,-2.9))-M(trimesh.load(OUTDIR+'/taillight_housing.stl'))-M(trimesh.load(SRC+'tail_panel.stl')); save('taillight_back_gasket',None,max(T(k).split(only_watertight=False),key=lambda q:q.volume if q.bounds[1][1]>3000 else 0))
if want('taillight_reflector'):   # bright lining of the chambers
    t=2.; z1=640.6; walls=unary_union([LineString([(501.8,556),(501.8,772)]),LineString([(598.6,556),(598.6,690)]),LineString([(300,z1),(501.8,z1)]),LineString([(501.8,689.4),(598.6,689.4),(638,687),(666,682.),(760,680)])]).buffer(.93,cap_style=2,join_style=2)
    hs=M(trimesh.load(OUTDIR+'/taillight_housing.stl')); N=['reverse','side','fog','brake','tail','turn']
    for g in geoms(sq(O2,t+.04).difference(walls)):
        if g.area<150: continue
        g=g.simplify(.03); c=[k for k in C if g.contains(Point(C[k]))]; nm=(c or ['inner' if g.contains(Point(FC)) else 'side'])[0]
        k=ly(g,lambda x,z:FR(x,z,7.6),lambda x,z:BK(x,z,t+.03))-ly(sq(g,.8),lambda x,z:FR(x,z,5.),lambda x,z:BK(x,z,t+.83))-hs
        k=k-add(*[ycyl(C[q],13.6,2900,3100) for q in C],ycyl(FC,13.6,2900,3100),prism(sbox(472+WX,612+WZ,491+WX,643+WZ),2900,3100),ycyl(SCR,4.,2900,3100),*[ycyl(p,4,2900,3100) for p in TS])
        k=k-add(*[prism(q.buffer(4.5),2700,NY+1.55) for q in CH]) if CH else k
        k=k-add(*[ycyl(C[q],20.8,2700,SEAT[q]+2.45) for q in C],prism(WIN.buffer(1.9),2700,WF+2.05),ycyl(FC,19.5,2700,FSEAT+2.45))
        P=[p for p in T(k).split(only_watertight=False) if p.volume>15]; print(nm,[round(p.volume) for p in P]); save('taillight_reflector_'+nm,None,trimesh.util.concatenate(P))
# ------ bulb holder: bayonet disc, cup, plug shaft 28 x 12 mm
SB=5.
def holder():
    w=1.2; a=lz0([(0,12.1+.2),(7.8,12.3),(7.8,-7.),(10.5,-7.),(10.5,0),(13.,0),(13.,2.),(10.8,2.),(10.8,13.6),(0,13.6)])
    L=[bx(9.8,12.8,-2.6,2.6,-4.4,-2.5).rotate(V(0,0,0),V(0,0,1),g) for g in (55,175,295)]
    o=a.fuse(*L,bx(-1.7,9.9,-15.6,12.4,2.3,22.6),cq.Solid.makeCylinder(12.9,11.8,V(0,0,1.9),V(0,0,1)).intersect(bx(-14,0,-1.,14,0,20)))
    o=o.cut(cq.Solid.makeCylinder(7.8,20.3,V(0,0,-8.),V(0,0,1)),bx(-.5,8.7,-14.4,11.2,13.6,23.))                              # mouth
    o=o.fuse(bx(-.6,8.8,3.9,5.1,13.4,20.),bx(.7,7.5,-12.4,-.6,13.4,17.8),cq.Solid.makeCylinder(3.4,4.4,V(4.1,-.6,13.4),V(0,0,1)))
    o=o.cut(bx(-8.2,-4.2,2.4,6.4,12.2,15.),cq.Workplane('XY',origin=(0,0,12.2)).polyline([(-4.4,-4.6),(-1.75,-4.6),(-1.75,-.4)]).close().extrude(8).val())        # windows over the contacts
    o=o.cut(*[bx(11.6,14,-3.4,3.4,-.1,2.1).rotate(V(0,0,0),V(0,0,1),g) for g in (200,290)])          # steps in the disc's edge
    o=o.cut(*[bx(s*8.2-1.2,s*8.2+1.2,-1.2,1.2,-8.,SB+1.2) for s in (-1,1)])                      # slots for the bulb's pins
    o=o.cut(cq.Solid.makeCylinder(.72,8,V(4.1,-9.6,12.8),V(0,0,1)))
    return o
lz0=lambda pr:rev(pr,(0,0,0),(0,0,1))
def contacts():   # bulb spring, its strip to the plug, and the second blade
    return [bx(-8.1,-4.3,2.5,6.3,12.35,12.85).fuse(bx(-4.9,-4.3,2.5,6.3,12.35,14.6)),cq.Workplane('XY',origin=(0,0,12.35)).polyline([(-4.1,-4.45),(-1.9,-4.45),(-1.9,-.9)]).close().extrude(.6).val(),cq.Solid.makeCylinder(.7,5.4,V(4.1,-9.6,13.),V(0,0,1)).fuse(cq.Solid.makeSphere(.7,V(4.1,-9.6,18.4),V(0,0,1),-90,90,360))]
up=lambda q,d:q.moved(cq.Location(V(0,0,d)))
base=lambda:up(lz0([(0,7.1),(3,7.1),(3,5.8),(7.5,5.8),(7.5,-13.4),(6.9,-13.4),(6.9,4.8),(0,4.8)]).fuse(cyl(.95,(-9.1,0,0.),18.2,(1,0,0)).cut(cyl(6.9,(0,0,-3),6,(0,0,1)))),SB)
glass21=lambda:up(lz0([(0,-7.),(6.3,-7.),(6.5,-14.4),(7.3,-17.4),(9.2,-21.2),(11.2,-24.9),(12.3,-28.4),(12.5,-31.),(12.,-34.4),(10.6,-37.6),(8.2,-40.3),(5.,-42.1),(2.4,-42.7),(0,-42.8),(0,-41.9),(2.2,-41.8),(4.7,-41.2),(7.6,-39.6),(9.8,-37.1),(11.1,-34.1),(11.6,-31.),(11.4,-28.6),(10.4,-25.4),(8.4,-21.7),(6.5,-17.8),(5.6,-14.6),(5.5,-8.),(0,-8.)]),SB)
glass5=lambda:up(lz0([(0,-7.),(6.3,-7.),(6.4,-13.4),(7.,-14.6),(7.9,-16.6),(8.3,-19.),(7.9,-21.6),(6.7,-24.2),(4.7,-26.1),(2.3,-27.1),(0,-27.4),(0,-26.6),(2.1,-26.3),(4.2,-25.4),(6.,-23.7),(7.1,-21.3),(7.5,-19.),(7.1,-16.9),(6.2,-15.),(5.5,-13.6),(5.5,-8.),(0,-8.)]),SB)
def fil(L,w): return [up(q,SB) for q in [helix((-w,0,-L),(1,0,0),.62,.7,2*w,.13)]+[tube([(k*2.,0,-8.2),(k*2.3,.3,-8.2-(L-8.2)*.35),(k*(w*.9),.3,-8.2-(L-8.2)*.7),(k*(w+.1),0,-L+.4)],.3) for k in (-1,1)]]
for k in SEAT:
    l=fr(k)
    if want('taillight_socket'): save('taillight_socket_'+k,holder().moved(l))
    if want('taillight_contact'): save('taillight_contact_'+k,[q.moved(l) for q in contacts()])
    if want('taillight_bulb'):
        save(f'taillight_bulb_{k}_base',base().moved(l)); save('taillight_turn_bulb_glass' if k=='turn' else f'taillight_bulb_{k}_glass',(glass5() if k=='tail' else glass21()).moved(l)); save(f'taillight_bulb_{k}_filament',[q.moved(l) for q in (fil(19.,2.4) if k=='tail' else fil(31.8,3.6))])
# ------ black blank cover, its screw
if want('taillight_blank'):
    l=cq.Location(cq.Plane(V(FC[0],FSEAT,FC[1]),xDir=V(1,0,0),normal=V(0,-1,0)))      # local x = car X, local y = -car Z?
    P=lambda x,z:(x-FC[0],z-FC[1])
    o=rev([(0,-1.2),(10.6,-1.2),(10.6,7.),(9.2,7.),(9.2,.3),(0,.3)],(FC[0],FSEAT,FC[1])).fuse(rev([(0,-3.6),(7,-3.3),(12.6,-2.3),(15.4,-1.5),(15.4,-.02),(0,-.02)],(FC[0],FSEAT,FC[1])))
    o=o.fuse(*[q for g in (55,175,295) for q in cprism(affinity.rotate(affinity.translate(sbox(9.6,-2.6,12.8,2.6),*FC),g,origin=FC),FSEAT+2.6,FSEAT+4.6)])
    band=LineString([(441.3+FX,604.9+FZ),(428.6+FX,609.4+FZ),(421.6+FX,621.2+FZ)]).buffer(2.7,cap_style=2,join_style=2).intersection(disc(FC,14.4))
    o=o.fuse(*cprism(band,FSEAT-3.9,FSEAT-1.)) ; gro=unary_union([LineString([(441.3+FX,604.9+FZ),(428.6+FX,609.4+FZ),(421.6+FX,621.2+FZ)]).buffer(2.7,cap_style=2,join_style=2).exterior]).buffer(.22).intersection(disc(FC,13.9)); o=o.cut(*cprism(gro,FSEAT-5,FSEAT-3.3)) if 0 else o
    arc=disc(FC,17.6).difference(disc(FC,15.3)).intersection(affinity.rotate(affinity.translate(sbox(0,-20,20,8),*FC),160,origin=FC)); o=o.fuse(*cprism(disc(FC,15.7).difference(disc(FC,14.3)),FSEAT-2.9,FSEAT-.1),*cprism(arc.union(disc(FC,15.6).difference(disc(FC,14.5)).intersection(affinity.rotate(affinity.translate(sbox(0,-20,20,8),*FC),160,origin=FC))),FSEAT-2.2,FSEAT-.1))
    ear=Point(SCR).buffer(3.5).union(LineString([SCR,(440.+FX,600.8+FZ)]).buffer(2.2)); hole=Point(SCR).buffer(1.7); o=o.fuse(*cprism(ear,FSEAT-4.4,FSEAT-3.05)).cut(*cprism(hole,FSEAT-6,FSEAT-2.9))
    o=o.cut(*cprism(Point(SCR).buffer(3.75),FSEAT-3.02,FSEAT+9)); save('taillight_blank_cover',o)
    s=(SCR[0],FSEAT-4.5,SCR[1]); save('taillight_blank_screw',thread((s[0],s[1]+.2,s[2]),(0,1,0),1.15,8.,.9,.25).fuse(rev([(0,-2.1),(1.6,-1.9),(2.6,-1.1),(2.8,0),(2.8,.02),(0,.3)],s)).cut(bx(s[0]-.35,s[0]+.35,s[1]-3,s[1]-1.,s[2]-1.5,s[2]+1.5),bx(s[0]-1.5,s[0]+1.5,s[1]-3,s[1]-1.,s[2]-.35,s[2]+.35)))
# ------ connector: lamp side collar, plug, latch, six wires.  4 rows of 2 cavities, 4.05 x 4.7 mm apart
CX,CZ=482.6+WX,627.4+WZ; YP=2993.5+WY
ROW=[CZ+7.05,CZ+2.35,CZ-2.35,CZ-7.05]; COL=(CX+2.05,CX-2.05)
if want('taillight_connector'):
    y0=YP; B=lambda x0,x1,ya,yb,z0,z1:bx(x0,x1,ya,yb,z0,z1)
    h=B(CX-9.4,CX+7.4,y0+5,WF-.05,CZ-14.2,CZ+15.4).cut(B(CX-7.2,CX+6.2,y0+4,WF-2,CZ-12.6,CZ+13.2)).fuse(B(CX-15.6,CX-9.2,y0+9,WF-.05,CZ-10,CZ-8.4),B(CX-15.6,CX-9.2,y0+9,WF-.05,CZ-1,CZ+.6),B(CX-15.6,CX-9.2,y0+9,WF-.05,CZ+8,CZ+9.6),B(CX-13,CX-9.2,y0+7,y0+11,CZ+1.8,CZ+7.),B(CX-13,CX-9.2,y0+7,y0+11,CZ-7.4,CZ-2.2))
    h=h.cut(B(CX-3.4,CX+3.4,y0+4,y0+12,CZ+13,CZ+16)).fuse(B(CX-6.6,CX+6.,WF-2.5,WF+4.5,CZ-12.,CZ+12.)); save('taillight_connector_collar',h)
    pins=[B(x-.35,x+.35,y0+13.5,WF+4.4,z-1.1,z+1.1) for x in COL for z in ROW]
    save('taillight_connector_collar',h.cut(*[B(x-.37,x+.37,y0,WF+20,z-1.12,z+1.12) for x in COL for z in ROW])); save('taillight_connector_pins',pins)
    p=B(CX-6.9,CX+5.9,y0+1.2,WF-3.,CZ-12.2,CZ+12.).fuse(B(CX-4.9,CX+4.9,y0-.6,y0+2,CZ-10.4,CZ+10.))
    p=p.fuse(B(CX-3.2,CX+3.2,y0+1.5,y0+12,CZ+11.8,CZ+14.4),B(CX-2.6,CX+2.6,y0-.8,y0+3.,CZ+13.2,CZ+15.6))                # latch and its thumb edge
    tn=cq.Workplane('XZ',origin=(0,0,0)).polyline([(CX-5.2,CZ+11.6),(CX-6.9,CZ+9.),(CX-7.4,CZ-1),(CX-7.2,CZ-12.4),(CX-6.3,CZ-12.4),(CX-6.2,CZ-1),(CX-5.7,CZ+8.4),(CX-4.2,CZ+10.6)]).close().extrude(-(8.)).translate((0,y0-4.6,0)).val(); p=p.fuse(tn,B(CX-5.,CX+4.4,y0-2.2,y0,CZ+10.,CZ+11.2),B(CX+3.9,CX+5.,y0-2.2,y0,CZ+3.,CZ+11.2))
    save('taillight_connector_hook',cq.Workplane('XZ').center(482.3+WX,652.1+WZ).rect(7.8,3.4).extrude(-(15.)).edges('|Y').fillet(1.2).translate((0,WF-15.-.02,0)).val())
    p=p.cut(*[cyl(1.72,(x,y0-3,z),12,(0,1,0)) for x in COL for z in ROW],*[B(x-.5,x+.5,y0+5,WF,z-1.25,z+1.25) for x in COL for z in ROW],*[cyl(.55,(CX,y0-3,z),8,(0,1,0)) for z in (CZ+4.7,CZ,CZ-4.7)])
    save('taillight_connector_plug',p)
W={'gray_yellow':(0,0),'blue_red_1':(0,1),'blue_red_2':(0,2),'blue_yellow':(0,3),'blue_brown':(1,2),'brown':(1,3)}
EN={'gray_yellow':(1.2,3.6),'blue_red_1':(1.2,1.2),'blue_red_2':(1.2,-1.2),'blue_yellow':(1.2,-3.6),'blue_brown':(-2.4,0.6),'brown':(-2.9,-2.9)}
if want('taillight_wire'):
    for n,(c,r) in W.items():
        x,z=COL[c],ROW[r]; r0=1.15 if n=='brown' else 1.; e=EN[n]
        pt=[(x,YP+4.,z),(x,YP-1.,z),(x+2.5,YP-6.5-c*1.5,z),(x+9.,YP-10.5-c*1.8,z*.6+.4*(615.5+WZ+e[1])),(x+20.,YP-17.5+e[0],z*.2+.8*(615.5+WZ+e[1])),(518.+WX,2970.5+WY+e[0],611.+WZ+e[1]),(531.+WX,2960.+WY+e[0],603.5+WZ+e[1])]
        save('taillight_wire_'+n,tube(pt,r0))
    # yellow lead and its clip beside the reversing light
    c=C['reverse']; s=SEAT['reverse']; save('taillight_wire_yellow',tube([(415.2+RX,s-3.4,668.+RZ),(414.4+RX,s-3.9,671.8+RZ),(414.6+RX,s-1.2,676.5+RZ),(414.4+RX,s+1.4,681.+RZ)],1.))
    d=affinity.rotate(sbox(-3.4,-2.1,3.4,2.1),-62,origin=(0,0)); d=affinity.translate(d,415.7+RX,666.+RZ); save('taillight_wire_clip',cq.Workplane(obj=cprism(d,s-2.6,s-1.95)[0]).val().fuse(*cprism(affinity.translate(sbox(-1.6,-1.6,1.6,1.6),415.2+RX,667.8+RZ),s-2.9,s-2.3)).cut(tube([(415.2+RX,s-3.4,668.+RZ),(414.4+RX,s-3.9,671.8+RZ),(414.6+RX,s-1.2,676.5+RZ)],1.03)))
# ------ studs, washers, nuts
for i,(x,z) in enumerate(TS,1):
    y=SC(BK,x,z); f=SC(ST,x,z); 
    if want('taillight_stud'): 
        tip=f-20.; L=y+6.5-tip; n=int((L-3)/.8); save(f'taillight_stud_{i}',thread((x,y+6.5,z),(0,-1,0),2.42,L-3.2,.8,.38).fuse(cq.Solid.makeCone(1.9,1.3,3.4,V(x,tip+3.4,z),V(0,-1,0))))
    hx=lambda y1,h:cq.Workplane(cq.Plane(V(x,y1,z),normal=V(0,-1,0))).polygon(6,8/math.cos(math.pi/6)).extrude(h)
    a_=np.linspace(0,2*np.pi,48); rr=np.r_[np.full(48,8.75),np.full(48,5.)]; aa=np.r_[a_,a_]; yw=float(ST(x+rr*np.cos(aa),z+rr*np.sin(aa)).min())-.25
    if want('taillight_washer'): save(f'taillight_washer_{i}',rev([(2.6,0),(8.75,0),(8.75,-1.4),(8.2,-2.),(2.6,-2.)],(x,yw,z)).fuse(bx(x-1.2,x+1.2,yw-1.6,yw-.3,z-10.6,z-8.2)))
    if want('taillight_nut'): save(f'taillight_nut_{i}',hx(yw-2.03,5.).val().cut(cyl(2.48,(x,yw+3,z),14,(0,-1,0))))
if which==[] or 'info' in which:
    for k in SEAT: print(k,'seat',SEAT[k],'back',SC(BK,*C[k]).__round__(1),'lens skin',SC(lambda x,z:skin(q_(x,z)),*C[k]).__round__(1),'filament',SEAT[k]+(19 if k=='tail' else 31.8)-SB,'glass tip',SEAT[k]+(27.4 if k=='tail' else 42.8)-SB)
    d=BK(BX,BZ)-ST(BX,BZ)-1; ins=np.array([O.contains(Point(a,b)) for a,b in zip(BX.ravel(),BZ.ravel())]).reshape(BX.shape); print('gap to sheet inside outline',np.percentile(d[ins],[0,2,10,50,90,98,100]).round(1)); i=np.argsort(d[ins])[:5]; print(np.c_[BX[ins][i],BZ[ins][i],d[ins][i]].round(1)); print('depth front-back',np.percentile((FR(BX,BZ,5.6)-BK(BX,BZ))[ins],[0,5,50,95,100]).round(1))
