import sys,time; W=sys.argv[1]; sys.argv=['x']; t0=time.time()
exec(open('pad61.py').read()); S1f=S1; SMOOTH=BCI; FB=Fb; lidpoly=shapely.Polygon(np.load('work/lid_in.npz')['p']) if 'shapely' in globals() else None
_xs,_ys=np.arange(-640,-80,8.),np.arange(786,1100,7.); _ZZ=S1(np.array([(x,y) for x in _xs for y in _ys])).reshape(len(_xs),len(_ys)); SX=globals()['seam']; XB=xb; YL=ylow; E0_=E0; CX=crx
exec(open('bs.py').read())
from OCP.BRepAlgoAPI import BRepAlgoAPI_Fuse,BRepAlgoAPI_Cut
from OCP.TopTools import TopTools_ListOfShape
xs,ys,ZZ=_xs,_ys,_ZZ
sx=make_interp_spline(xs,ZZ,k=3); sy=make_interp_spline(ys,sx.c.T,k=3); CZ=sy.c.T; tx_,ty_=sx.t,sy.t; gx_=np.array([tx_[i+1:i+4].mean() for i in range(len(xs))]); gy_=np.array([ty_[i+1:i+4].mean() for i in range(len(ys))])
D='dashboard/step/'
def lst(*a): l=TopTools_ListOfShape(); [l.Append(x) for x in a]; return l
def boo(op,a,*b):
    o=op(); o.SetArguments(lst(a)); o.SetTools(lst(*b)); o.SetFuzzyValue(1e-3); o.SetRunParallel(True); o.Build(); return o.Shape()
def prs(g):   # shapely -> prism
    g=g.simplify(.05); mk=lambda r:Wire.make_polygon([Vector(a,b,700) for a,b in list(r.coords)[:-1]],close=True); f=Face(mk(g.exterior),[mk(r) for r in g.interiors]); return pr(f,300.).wrapped
def sheet(top,bot,g): return boo(BRepAlgoAPI_Common,pr(surf(bot),top-bot).wrapped,prs(g))
def out(s,n,ref):
    from build123d import export_step
    c=Compound(s) if not isinstance(s,Compound) else s; so=[x for x in c.solids()]; so=[x for x in so if abs(x.volume)>50]; c=so[0] if len(so)==1 else Compound(children=so); export_step(c,f's61/{n}.step'); r=trimesh.load(f'n6/{ref}.stl'); b=c.bounding_box(); print(n,'solids',len(so),'valid',c.is_valid(),'vol',round(sum(abs(x.volume) for x in so)/1e3,1),'stl',round(r.volume/1e3,1),'box',np.round([b.min.X,b.min.Y,b.min.Z,b.max.X,b.max.Y,b.max.Z]).tolist(),r.bounds.round().ravel().tolist(),round(time.time()-t0),'s',flush=True)
ysv=np.arange(788,1080,6.); sm=np.c_[SX(ysv),ysv]; left=shapely.Polygon(np.vstack([sm,[(-60,1079),(-60,770),(float(SX(770)),770)]]))
if W=='frame':
    g=lidpoly.buffer(12).difference(lidpoly.buffer(-9)).difference(left.buffer(1.5)).intersection(shapely.Polygon(np.vstack([[(-700,700),(-90,700)],[(x,float(YL(x))-3-(6 if x<-440 else 0)) for x in range(-90,-700,-10)]])))
    g=max(getattr(g,'geoms',[g]),key=lambda q:q.area); out(sheet(-4.6,-7.4,g),'dash_airbag_lid_frame','airbag_lid_frame')
if W=='outlet':
    k=np.load('work/outk.npy'); s=rd(D+'dash_window_outlet_right.step')
    def fn(P): P=np.asarray(P).copy(); P[:,2]+=np.c_[P[:,:2],np.ones(len(P))]@k; return P
    out(warp(s,fn,1e9),'dash_window_outlet_right','window_outlet_right')
if W in('cover_flange','window_duct_right','screw_cap'):
    s=rd(D+'dash_'+W+'.step')
    from OCP.BRepTools import BRepTools_PurgeLocations
    q=BRepTools_PurgeLocations(); q.Perform(s); s=q.GetResult(); w=warp(s,FB,12.); r,ok=fixed(w); r=r if r is not None else w; out(r,'dash_'+W,W)
if W=='body':
    ys_=np.arange(790,1079,6.); g=shapely.Polygon(np.vstack([np.c_[SX(ys_)+.9,ys_],np.c_[XB(ys_)+16,ys_][::-1]])).buffer(0); out(boo(BRepAlgoAPI_Fuse,rd(D+'dash_body.step'),sheet(0.02,-3.,g)),'dash_body','dash_body')
if W=='cover':
    def fn(P): P=np.asarray(P).copy(); a=P[:,:2]; ins=(a[:,0]<-105)&(a[:,1]<1130)&(P[:,2]>740); k=np.clip((P[:,2]-742)/40,0,1); P[ins,2]+=(SMOOTH(a)*k)[ins]; return P
    s=rd(D+'dash_passenger_cover.step'); r,ok=fixed(warp(s,fn,14.)); print('warped',ok,round(time.time()-t0),flush=True)
    old=shapely.Polygon(E0_).buffer(4).difference(left)
    sh_=sheet(-.05,-3.05,old); print('sheet',Compound(sh_).is_valid(),round(time.time()-t0),flush=True)
    r=boo(BRepAlgoAPI_Cut,r,prs(lidpoly.buffer(1.3)),prs(left)); print('cut',r is None or r.IsNull(),round(time.time()-t0),flush=True)
    sh_=boo(BRepAlgoAPI_Cut,sh_,prs(lidpoly.buffer(1.3))); print('sheet cut',sh_.IsNull(),round(time.time()-t0),flush=True)
    f=boo(BRepAlgoAPI_Fuse,r,sh_); print('fused',f.IsNull(),round(time.time()-t0),flush=True)
    if f.IsNull(): f=Compound(children=[Solid(x.wrapped) for x in list(Compound(r).solids())+list(Compound(sh_).solids())]).wrapped
    out(f,'dash_passenger_cover','passenger_cover')
