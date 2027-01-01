"""Draft 13.7: map pocket, front leather insert, molding strip (argument: pocket | insert | strip), each one body between two smooth faces, cut once with its outline."""
import sys; sys.path[1:1]=['work/w/build']
from doorbase import *
from slab import slab
import shapely, shapely.affinity, doorcut as DC
W=sys.argv[1]; raw='work/w/b137/raw/'
def sh(n,s): s=max(s.solids(),key=lambda q:q.volume); s=CAR(s); export_step(s,raw+n+'.step'); print(n,s.is_valid,len(s.solids()),round(s.volume/1e3,1),[round(v,1) for v in (*s.bounding_box().min,*s.bounding_box().max)],flush=True)
if W=='insert':
    g=F.FRONT.difference(INSH).difference(DC.CUT.buffer(-1)).difference(shapely.Point(*DC.DRILL).buffer(3.65,quad_segs=10)); g=max(getattr(g,'geoms',[g]),key=lambda q:q.area)
    sh('door_insert_front',pz(g,590,705)&slab(F.PADF,F.FLOOR-.15,YS,ZS))
if W=='strip':
    gy=F.grev(890,1892,290); gz=F.grev(572,748,76); GY,GZ=np.meshgrid(gy,gz,indexing='ij'); SX=F.STRIPX(GY,GZ)+F.edge5(F.STRIP,shapely.points(GY,GZ))+F.E(gy)[:,None]
    sh('door_molding',pz(F.STRIP,590,705)&slab(SX,np.maximum(674.4+F.E(gy)[:,None],SX+2.6),gy,gz))
if W=='pocket':
    # at the opening's upper edge the panel's own cut edge closes the box, as far back as y 1086
    top=[(970,521.2),(985,521.2),(991,525.2),(1053,517.),(1172,515.9)]; zt=np.interp; R=SP([(p[0],float(np.interp(p[0],[a for a,b in top],[b for a,b in top]))) for p in top]+[(1172,560),(970,560)])
    _o=F.OPEN; ty=np.linspace(980,1086,44); R=SP([(960,521.5)]+[(float(y),_o.intersection(LS([(y,400),(y,600)])).bounds[3]+.1 if not _o.intersection(LS([(y,400),(y,600)])).is_empty else 521.5) for y in ty]+[(1086,560),(960,560)]).buffer(0)
    TB=rnd(unary_union([F.OPEN.buffer(3),SP([(977,514),(990,402.5),(1264,402.5),(1270,476),(1273,518)])]),7).union(F.OPEN.buffer(3)).buffer(-1).buffer(1).intersection(F.OUT.buffer(-6)); tb2=TB.buffer(2.2)
    big=lambda g:max(getattr(g,'geoms',[g]),key=lambda q:q.area)
    oi=big(TB.difference(shapely.affinity.translate(R,0,.7))); oo=big(tb2.difference(SP(R.exterior).intersection(SP([(900,300),(1083.8,300),(1083.8,700),(900,700)])))); P0=668-F.HLIP+F.EY
    CR=SP([(950,499),(984,499),(984,540),(950,540)]).difference(F.OPEN.buffer(.35)).intersection(oo); CR=big(CR); oo=big(oo.difference(CR))
    sl=lambda o:prx([(1206,300),(1456,300),(1456,700),(1206,700)],560,720)&Plane(origin=(680.4+o,1232,500),x_dir=(0,0,1),z_dir=Vector(66,33,0).normalized()).location*Pos(0,0,100)*Box(900,900,200)
    a=pz(oo,590,705)&slab(P0+3.25,F.PWALL+1.5,YS,ZS); tick(f'outside {a.is_valid} {a.volume/1e3:.0f}'); a=a-sl(2.4); b=pz(oi,590,705)&slab(P0-25.,F.PWALL,YS,ZS); b=b-sl(0); b=b-bx(674.3,720,940,1300,380,428.2); tick(f'inside {b.is_valid} {b.volume/1e3:.0f}')
    a=a-bx(BACK-.4,720,940,1300,380,426); a=max((a-b).solids(),key=lambda q:q.volume); tick(f'box {a.is_valid} {a.volume/1e3:.1f}')
    c=pz(big(tb2.buffer(4).difference(F.OPEN.buffer(.35))),580,710)&slab(np.full_like(F.Y,585.),F.MAIN+3.15,YS,ZS); a=max((a-c).solids(),key=lambda q:q.volume); tick(f'trimmed {a.is_valid} {a.volume/1e3:.1f}')
    from scipy.ndimage import grey_dilation; import doorstretch as DS
    B1=grey_dilation(F.MAIN,size=(3,3))+3.5; n0=a.volume; best=None                # front corner: a small solid block closes the box behind the panel's shell
    for e in(.0,.15,.3,-.1):
        cb=pz(big(CR.buffer(e,join_style=2)),590,705)&slab(B1,F.PWALL+1.5+(.02 if e else 0),YS,ZS); cb=max(cb.solids(),key=lambda q:q.volume); q=a+cb; q=max(q.solids(),key=lambda t:t.volume); w=CAR(q).transform_geometry(DS.M); print('corner block',e,cb.is_valid,round(cb.volume),'joined',q.is_valid,round(q.volume-n0),'stretched',w.is_valid,flush=True)
        if q.is_valid and w.is_valid: best=q; break
    a=best or a
    sh('door_map_pocket',a)
