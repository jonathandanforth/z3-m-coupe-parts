s=open('old1/build_src.py').read()
def rep(a,b,n=1):
    global s; assert s.count(a)>=1,a[:80]; s=s.replace(a,b,n)
# --- fine skins; the inner face stays on the smooth field
rep("SK=3.; dS,pS=layer(d,0,-SK,2),layer(p,0,-SK,2); dA,pA=layer(d,120,-SK-.15,2,'D'),layer(p,120,-SK-.15,2,'D')",
"""from relief import *
def outplane(uv,n):
    from scipy.interpolate import CubicSpline
    q=np.array(uv,float)
    if n: c=np.r_[q,q[:1]]; s=np.r_[0,np.cumsum(np.hypot(*np.diff(c,axis=0).T))]; q=CubicSpline(s,c,bc_type='periodic')(np.linspace(0,s[-1],n+1)[:-1])
    A=mir(np.array([[616,891,794],[525,866,826],[544,919,795]],float)); m=np.cross(A[1]-A[0],A[2]-A[0]); r=ray(q); return C+r*(((A[0]-C)@m)/(r@m))[:,None]
@@DEFS@@
import hashlib; KEY=hashlib.md5(b''.join(open(f,'rb').read() for f in('relief.py','pods.py','hf.py','pods.pkl'))+defs_).hexdigest()[:8]; os.makedirs('cache',exist_ok=True)
def cached(n,f):
    q=f'cache/{n}.{KEY}.brep'
    if os.path.exists(q): c=TopoDS_Shape(); BRepTools.Read_s(c,q,BRep_Builder()); return c
    c=f(); BRepTools.Write_s(c,q+str(os.getpid())); os.replace(q+str(os.getpid()),q); return c
SK=3.; dS=cached('dS',lambda:layer2(resample(d,rel_driver(d,vD,oD,PK)),0,1,resample(d),-SK,2)); pS=cached('pS',lambda:layer2(resample(p,rel_pass(p,vP,oP,p.lid)),0,1,resample(p),-SK,2)); dA,pA=cached('dA',lambda:layer(d,120,-SK-.15,2,'D')),cached('pA',lambda:layer(p,120,-SK-.15,2,'D'))
from OCP.BRepOffsetAPI import BRepOffsetAPI_MakePipe
from OCP.GC import GC_MakeCircle
def pipe(P,r):   # round bead along points: skinned through circles square to the path
    P=np.asarray(P,float); P=P[np.r_[True,np.linalg.norm(np.diff(P,axis=0),axis=1)>.4]]; T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]
    u=np.cross(T[0],[0,0,1.] if abs(T[0][2])<.8 else [1.,0,0]); t=BRepOffsetAPI_ThruSections(True,False,1e-4); t.CheckCompatibility(False)
    for q,d_ in zip(P,T):
        u=u-d_*(u@d_); u/=np.linalg.norm(u); t.AddWire(BRepBuilderAPI_MakeWire(BRepBuilderAPI_MakeEdge(gp_Circ(gp_Ax2(P3(q),gp_Dir(*map(float,d_)),gp_Dir(*map(float,u))),r)).Edge()).Wire())
    t.Build(); return pos(t.Shape())
def onskin(g,pl,c,lift):   # 2D points in a plane -> points on the skin, moved along the plane's normal
    X=pl.o+np.asarray(c)@np.array([pl.u,pl.v]); z=np.zeros(len(X))
    for _ in range(60): q=X+z[:,None]*pl.n; a,b,h=g.to(q); z-=(h-g.f.ev(a,b))*.5
    return X+(z+lift)[:,None]*pl.n
def frame_(g,P,rail):   # moulded frame round a side vent opening, groove outside it, second ridge along the bottom
    pl=Plane(P,(0,1,0)); w=rnd(Polygon(pl.to(P)),5); f=lambda off:(lambda r:np.array([r.interpolate(x).coords[0] for x in np.linspace(0,r.length,161)]))(w.buffer(off).exterior)
    add=[];sub=[]
    for off,r,l,o in((1.7,2.7,-.7,add),(5.6,1.1,.25,sub)):
        c=f(off); q=onskin(g,pl,c[:-1],l); n=len(q)//2; o+=[pipe(np.r_[q[:n+2:2],q[n+2:n+3]],r),pipe(np.r_[q[n-1::2],q[:2]],r)]
    x=np.linspace(*rail,24); yb_=[min(y for _,y in w.buffer(9.5).intersection(LineString([(k,-200),(k,200)])).coords) for k in x]; add.append(pipe(onskin(g,pl,np.c_[x,yb_],-.6),2.))
    return add,sub""")
i=s.index("OUTD=[(212"); j=s.index("def outplane(uv,n):",i); defs=s[i:j]; k=s.index("oP=outplane(OUTP,120)",j); s=s[:i]+s[k:]
a=s.index("oP=outplane(OUTP,120)"); b=s.index("sl=px(d,"); defs+=s[a:b]; s=s[:a]+s[b:]
s=s.replace("@@DEFS@@",defs.strip()).replace("+defs_)","+repr(OUTD+OUTP+SVD+SVP).encode())")
rep("sl=px(d,[(914,828),(928,826),(928,850),(916,852)])","sl=px(d,[(913,831),(935,829),(934,853),(914,855)]); hook=px(d,[(527,821),(530,821),(530,832),(526,832)])")
rep("[rp(d,sl,1)]","[rp(d,sl,1),rp(d,hook,.6)]")
rep("OD=unary_union([OD,tab]).buffer(0)","tab2=poly(d,px(d,[(294,868),(294,879),(308,878.5),(308,868)])); OD=unary_union([OD,tab,tab2]).buffer(0)")
# --- main pad front lip and the three-step rail
rep("LIP=[box(-102,1072.5,802,102,1076.3,814)]","LIP=[box(-102,1072.5,808.2,102,1076.3,814),cyl((-102,1074.9,809.2),(1,0,0),2.1,204)]")
rep("lip=main(cut(LIP[0],[padc]))","lip=main(cut(fuse(LIP[0],LIP[1:]),[padc]))")
rep("rails=[box(-102,1074,z,102,1080,z+3) for z in(744,750.2)]","rails=[box(-102,1070,z,102,y,z+1.9) for z,y in((744,1076.5),(747.6,1079.5),(750.9,1081.5))]")
rep("put('driver_cover','Instrument surround, driver side (51458399919)',cov[0],BLK)","fa,fs=frame_(d,vD,(-92,25)) if not ONLY or 'driver_cover' in ONLY else ([],[]); put('driver_cover','Instrument surround, driver side (51458399919)',main(cut(fuse(cov[0],fa),fs))[0],BLK)")
rep("put('passenger_cover','Dash cover, passenger side (51458399940)',main(common(pS,prism(p,OP.difference(unary_union(hP)),900,1650)))[0],BLK)","fa,fs=frame_(p,vP,(-36,74)) if not ONLY or 'passenger_cover' in ONLY else ([],[]); put('passenger_cover','Dash cover, passenger side (51458399940)',main(cut(fuse(main(common(pS,prism(p,OP.difference(unary_union(hP)),900,1650)))[0],fa),fs))[0],BLK)")
# --- pockets: framed recess; pocket 1 has a small nub, pocket 2 a blank insert
rep("o=cut(o,pl.pr(w.buffer(-.2),-22,40));","o=cut(o,pl.pr(w.buffer(-.2),-12,40)); o=fuse(o,pl.pr(w.buffer(-3.2,join_style=2),-13,-3.2)+pl.pr(w.buffer(-5.5,join_style=2).intersection(sbox_(-300,w.bounds[1],300,w.bounds[1]+8)),-4,-2.4) if i else [mv(cyl((-2,-1,-13),(0,0,1),3.6,4.5),pl.t)]);")
rep("G=1.2\n","G=1.2\nfrom shapely.geometry import box as sbox_\n")
# --- gauge opening: sleeve with an inner bezel step, side tabs and the center tab
rep("put('instrument_tunnel','Instrument opening, inner sleeve',under(tun,dA),BLK2)",
"""tun=under(tun,dA)[0]; bz=[cut(loft([rg(1,-1.6,z+3),rg(1,-1.6,z)]),[loft([rg(1,-w_,z+5),rg(1,-w_,z-3)])]) for z,w_ in((-38,5.),(-56,8.5))]
def tabat(uv,y,w,h,dp): X=on(np.array([uv],float),y=y)[0]; return box(X[0]-w/2,X[1]-dp,X[2]-h/2,X[0]+w/2,X[1]+dp,X[2]+h/2)
put('instrument_tunnel','Instrument opening, inner sleeve',fuse(tun,bz),BLK2)
BP=[(372,695),(540,652),(540,640),(702,643),(716,667),(730,694),(772,738),(800,752),(862,742),(890,640),(800,580),(700,560),(600,555),(480,565),(374,612)]
bp=on(np.array(BP,float),y=962.); gy=type('G',(),{'Q':np.array([0,0,1.]),'D':np.array([0,1.,0])}); P2=lambda uv:(lambda q:Polygon(np.c_[q[:,0],q[:,2]]))(on(np.array(uv,float),y=962.))
bk=prism(gy,Polygon(np.c_[bp[:,0],bp[:,2]]).buffer(0),959,962)[0]; hb=P2([(757,640),(765,690),(790,703),(850,701),(850,636)]); bk=fuse(bk,prism(gy,hb.buffer(-1).buffer(1),961,977)+prism(gy,hb.buffer(-6).buffer(-1).buffer(1),976,978.5)+prism(gy,LineString([tuple(x) for x in on(np.array([(375,622),(545,640),(702,632)],float),y=962.)[:,[0,2]]]).buffer(2.2),961,967))
put('gauge_backing','Panel and housing behind the gauge opening',[max(main(cut(bk,[dA])),key=vol)],BLK2)
# instrument cluster: a stand-in, no photo of it
ce=e2.centroid; w0=e2.bounds; W_,H_=w0[2]-w0[0],w0[3]-w0[1]; loc=lambda x:mv(x,plI.t)
def dial(cx,cy,r):
    o=[cut(cyl((cx,cy,-46),(0,0,1),r,4),[cyl((cx,cy,-44.5),(0,0,1),r-2.2,9)])]
    for i_ in range(0,41 if r>30 else 13):
        n_=40 if r>30 else 12; th=np.radians(225-270*i_/n_); L=(6 if i_%4==0 else 3.5); t=gp_Trsf(); t.SetRotation(gp_Ax1(gp_Pnt(0,0,0),gp_Dir(0,0,1)),th); t2=gp_Trsf(); t2.SetTranslation(gp_Vec(float(cx),float(cy),0)); o.append(mv(mv(box(r-3.6-L,-.45,-45,r-3.6,.45,-44),t),t2))
    th=np.radians(222); t=gp_Trsf(); t.SetRotation(gp_Ax1(gp_Pnt(0,0,0),gp_Dir(0,0,1)),th); t2=gp_Trsf(); t2.SetTranslation(gp_Vec(float(cx),float(cy),0)); return o+[mv(mv(box(-6,-.8,-43.4,r-6,.8,-42.4),t),t2),cyl((cx,cy,-45),(0,0,1),5 if r>30 else 3.4,3.4)]
R=min(H_*.40,52); cx_,cy_=ce.x,ce.y; ds=[(cx_-R*1.08,cy_+1,R),(cx_+R*1.08,cy_+1,R),(cx_-R*2.75,cy_-3,R*.55),(cx_+R*2.75,cy_-3,R*.55)]
base=loft([rg(1,-9.5,-46),rg(.985,-6,-83)]); put('instrument_cluster','Instrument cluster, stand-in',fuse(base,[loc(x) for q in ds for x in dial(*q)]),'151617',src='estimate')""")
# --- feet of the two legs: sockets
rep("put('clip_legs','Clip leg, lower edge',lg,BLK2)",
"""
def socket(uv,y,w,h,A,n=(0,1,.05)):
    X=on(np.array([uv],float),y=y)[0]; o=cut(box(X[0]-w/2,X[1]-20,X[2]-h/2,X[0]+w/2,X[1]+1.5,X[2]+h/2),[box(X[0]-w/2+2,X[1]-17,X[2]-h/2+2.2,X[0]+w/2-2,X[1]+5,X[2]+h/2-2)]); o=fuse(o,[box(X[0]+k-1,X[1]-9,X[2]-h/2+1,X[0]+k+1,X[1]-1,X[2]-h/2+6) for k in(-3.2,3.2)])
    return main(cut(o,[A]))[0]
put('clip_legs','Clip leg, lower edge',lg,BLK2); put('clip_sockets','Clip socket, foot of the leg',[socket((924,843),1093.,19,22,dA),socket((1233,838),1092.,15,24,pA)],BLK2)""")
# --- lid from the plain field, lettering
rep("put('airbag_lid','Passenger airbag lid (51458401073)',main(common(layer(p,.4,-3.4,2),prism(p,lid.buffer(-.9),900,1650)))[0],'26282b')",
"""
LG=main(common(layer2(resample(p,lambda P:.4-1.3*np.clip(1-dist(P,fill(p.lid,True))[0]/3.5,0,1)**2),0,1,resample(p),-3.4,2),prism(p,lid.buffer(-.9),900,1650)))[0]
def letters(txt,uv,width):
    from matplotlib.textpath import TextPath; from matplotlib.font_manager import FontProperties
    X=p.hit(np.array([uv],float))[0][0]; a_,b_,_=p.to(X[None]); e_=.5; n=np.cross(p.ev(a_+e_,b_)[0]-X,p.ev(a_,b_+e_)[0]-X); n/=np.linalg.norm(n); n=n if n[2]>0 else -n; u=np.array([-1.,0,0]); u-=n*(u@n); u/=np.linalg.norm(u); t=gp_Trsf(); t.SetTransformation(gp_Ax3(P3(X),gp_Dir(*map(float,n)),gp_Dir(*map(float,u))),gp_Ax3())
    g=None
    for q in TextPath((0,0),txt,size=10,prop=FontProperties(family='DejaVu Sans',weight='bold')).to_polygons(): q=Polygon(q).buffer(0); g=q if g is None else g.symmetric_difference(q)
    x0,y0,x1,y1=g.bounds; g=affinity.scale(affinity.translate(g,-(x0+x1)/2,-(y0+y1)/2),width/(x1-x0),width/(x1-x0),origin=(0,0)); return [mv(x,t) for x in sharp(g.simplify(.05),-1.2,1.0)]
put('airbag_lid','Passenger airbag lid (51458401073)',fuse(LG,letters('AIRBAG',(1622,641),36)),'26282b')""")
# sharp() is needed earlier: move its definition up
a=s.index("from OCP.BRepBuilderAPI import BRepBuilderAPI_MakePolygon,BRepBuilderAPI_MakeFace\ndef sharp"); b=s.index("# Vent layout read from"); q=s[a:b]; s=s[:a]+s[b:]
rep("BLK='232528'",q+"BLK='232528'")
rep("layer(p,-3.6,-6,2)","layer(p,-3.6,-6,2)")
# --- window outlets: blanks at both ends flush, five thin blades near flush, closed-in throat behind
a=s.index("def outlet(P,A,sx):"); b=s.index("put('window_outlet_left'"); s=s[:a]+"""def outlet(P,A,sx):
    pl=Plane(P,(0,.5,.8)); w=Polygon(pl.to(P)).buffer(-.7); i=w.buffer(-2.6); fr=under(pl.pr(w.buffer(4).difference(i),-15,12),A)[0]; L=[]; f=lambda uv:pl.to((lambda q:q if sx<0 else mir(q))(outplane(uv,0)))
    B0,B1=f(list(BARS[0])),f(list(BARS[-1])); far=lambda a,b,s_:Polygon([a+(a-b)*3,b+(b-a)*3,b+(b-a)*3+s_,a+(a-b)*3+s_]); st=(B1.mean(0)-B0.mean(0)); st*=200/np.linalg.norm(st)
    L+=pl.pr(w.buffer(-.2).difference(w.buffer(-3.2)),-9,-.3)
    for ab in BARS: L+=pl.pr(LineString(f(list(ab))).buffer(6,cap_style=2).buffer(-5.2).intersection(w.buffer(-2)),-14,-1.1)
    for a,b_,s_ in((B0[0],B0[1],-st),(B1[0],B1[1],st)): L+=pl.pr(far(a,b_,s_).intersection(w.buffer(-2)),-3.4,-1.1)
    L+=[cut(pl.pr(w.buffer(-1.5),-34,-8)[0],pl.pr(w.buffer(-3.4),-36,-6))]; return fuse(fr,L)
"""+s[b:]
# --- ducts
rep("# ---------- defroster strip under the windshield","""# ---------- ducts: center throat; side ducts sized from the loose duct in the owner's photo (round ribbed collar to a wide flat mouth)
def sup(c,u,v,a,b,e,m=96): th=np.linspace(0,2*np.pi,m+1)[:-1]; k=2/e; return np.array(c)+np.outer(a*np.sign(np.cos(th))*np.abs(np.cos(th))**k,u)+np.outer(b*np.sign(np.sin(th))*np.abs(np.sin(th))**k,v)
def tube(st,th=2.):  # stations (centre,u,v,half width,half height,roundness)
    f=lambda o,ex:loft([sup(c+(ex if k==len(st)-1 else -ex if k==0 else 0)*np.array(ax),u,v,a-o,b-o,e) for k,(c,u,v,a,b,e,ax) in enumerate(st)],False); return cut(f(0,0),[f(th,1.5)])
ex_,ey_,ez_=np.eye(3); put('center_duct','Center vent, duct throat',tube([(np.array([0,1000,779.]),ex_,ez_,101,26,6,-ey_),(np.array([0,960,781.]),ex_,ez_,92,27,5,-ey_),(np.array([0,900,784.]),ex_,ez_,78,30,4,-ey_)]),BLK2)
from duct import sduct,bracket
put('side_duct_left','Side air duct, left',sduct(1),BLK2); put('side_duct_right','Side air duct, right',sduct(-1),BLK2); put('vent_bracket','Sheet bracket behind the side vent',[bracket(1),bracket(-1)],'8a8d91')
# ---------- defroster strip under the windshield""")
rep('cov=main(common(dS,prism(d,OD.difference(unary_union(hD)),900,1650)))','cov=main(common(dS,prism(d,OD.difference(unary_union(hD)),900,1650))) if not ONLY or "driver_cover" in ONLY else [None]')
open('build_src.py','w').write(s)
b=open('old1/brep.py').read()
b=b.replace("def edge(P):","""def layer2(g0,o0,s0,g1,o1,s1):   # skins from two different fields over the same rectangle
    a,b=graph(g0,o0,s0),graph(g1,o1,s1); f=lambda s:BRepBuilderAPI_MakeFace(s,1e-6).Face(); S=BRepBuilderAPI_Sewing(.05); S.Add(f(a[0]));S.Add(f(b[0]))
    for sl,k in(((0,slice(None)),3),((-1,slice(None)),3),((slice(None),0),2),((slice(None),-1),2)): S.Add(f(GeomFill.Surface_s(crv(a[1][sl],a[k]),crv(b[1][sl],b[k]))))
    S.Perform(); e=TopExp_Explorer(S.SewedShape(),TopAbs_SHELL); return pos(BRepBuilderAPI_MakeSolid(TopoDS.Shell_s(e.Current())).Solid())
def edge(P):""",1); open('brep.py','w').write(b)
r=open('old1/run.sh').read()
r=r.replace('clip_legs"','clip_legs,clip_sockets,gauge_backing,instrument_cluster" "center_duct,side_duct_left,side_duct_right,vent_bracket"').replace("clip_legs spring_nuts'","clip_legs clip_sockets spring_nuts gauge_backing instrument_cluster center_duct side_duct_left side_duct_right vent_bracket'")
r=r.replace('for n in O: m','for n in O:\n  if __import__("os").path.exists(f"out/{n}.json"): m').replace('cd project/dash; ','cd project/dash; v/bin/python -m py_compile build_src.py || exit 1; ',1)
open('run.sh','w').write(r)
# --- centre vent from the stack scan: the "0" sits at the bottom, a stepped lip runs down to the gauge panel
_s=open('build_src.py').read()
_a="o=LineString([(1.5*np.cos(t)*.62+xm,1.5*np.sin(t)+y1-2.9) for t in np.linspace(0,2*np.pi,25)]).buffer(.3); z=float(zf(y1-2.9)); add+=[sharp(o,z-1.2,z+.3)[0],box(xm-.35,y0+1.2,float(zf(y0+2.6))-1.2,xm+.35,y0+3.9,float(zf(y0+2.6))+.3)]"
_b="Oz=flange is None; c0=y0+2.5 if Oz else y1-2.9; r0=1.95 if Oz else 1.5; o=LineString([(r0*np.cos(t)*.68+xm,r0*np.sin(t)+c0) for t in np.linspace(0,2*np.pi,33)]).buffer(.3); z=float(zf(c0)); t0=y1-4. if Oz else y0+1.2; z2=float(zf(t0+1.4)); add+=[sharp(o,z-1.2,z+.3)[0],box(xm-.35,t0,z2-1.2,xm+.35,t0+2.7,z2+.3)]"
assert _s.count(_a)==1; _s=_s.replace(_a,_b)
_c="[(-93,-7.5),(7.5,93)],(-4,4),deep=60),BLK2,src='photo')"; assert _s.count(_c)==1
_s=_s.replace("put('center_vent','Center air vent (64228397713)',vent(","put('center_vent','Center air vent (64228397713)',lipped(").replace(_c,"[(-93,-7.5),(7.5,93)],(-4.7,4.7),deep=60),BLK2,src='scan')")
_s=_s.replace("cv=np.array([[100,1077,804.5]","""def lipped(*a,**k):   # profile in car axes (Y,Z), read off the scan of the centre stack, brought back to the build frame
    s=vent(*a,**k); f=lambda y0,y1,z,r,n:[(y0+(y1-y0)*0+r*np.sin(t),z-r*np.cos(t)) for t in np.linspace(0,np.pi,n)]
    P=[(1096,745.6),(1099.2,745.6),(1099.2,731.2),(1102.6,731.2),(1103.3,732.4),(1103.3,734.4),(1101.9,735.2)]
    P+=[(1101.9+2.5*np.sin(t),738.7-3.5*np.cos(t)) for t in np.linspace(.15,np.pi-.15,13)]+[(1101.7,742.4),(1101.7,743.8),(1102.6,744.8),(1102.4,750.4),(1096,751.2)]
    import json; M=np.array(json.load(open('seat0.json'))); Q=np.linalg.solve(M[1:,1:3],(np.array(P)-M[1:,3]).T).T; print('lip',Q.min(0),Q.max(0))
    l=mv(sharp(Polygon(Q),-102.1,102.1)[0],yzx()); return fuse(s,[l]+[box(sx*100.8-1.3,1036,738,sx*100.8+1.3,1066,803) for sx in(1,-1)])
def yzx():   # local x,y,z -> car y,z,x
    t=gp_Trsf(); t.SetValues(0,0,1,0,1,0,0,0,0,1,0,0); return t
cv=np.array([[100,1077,804.5]""",1)
open('build_src.py','w').write(_s)
# --- back side and cluster from BMW's repair manual photos
_s=open('build_src.py').read()
i=_s.index("ex_,ey_,ez_=np.eye(3); put('center_duct'"); j=_s.index("# ---------- defroster strip under the windshield"); 
_s=_s[:i]+"""import back
put('center_duct','Center air duct',back.center(),BLK2,src='manual'); put('center_vent_seal','Felt ring behind the center vent',back.seal(),'8f8f8a',src='manual')
put('side_duct_left','Side air duct, left',back.side(1),BLK2,src='manual'); put('side_duct_right','Side air duct, right',back.side(-1),BLK2,src='manual')
_ol=Plane(oD,(0,.5,.8)); put('window_duct_left','Window outlet duct, left',back.demist(1,_ol.o,_ol.n),BLK2,src='manual'); put('window_duct_right','Window outlet duct, right',back.demist(-1,_ol.o,_ol.n),BLK2,src='manual')
def recut(nm,pl,w,sx):   # earlier vent with the deep box behind the vanes taken off, round neck put on
    c_=TopoDS_Shape(); BRepTools.Read_s(c_,f'keep/{nm}.0.brep',BRep_Builder()); s=main(cut(c_,[mv(x,pl.t) for x in sharp(w.buffer(30),-90,-35.5)]))[0]; return fuse(s,[back.collar(pl,w,sx)])
put('side_vent_left','Side air vent, left (64228397715)',recut('side_vent_left',plD,OUT_,1),BLK2); put('side_vent_right','Side air vent, right (64228397716)',recut('side_vent_right',plP,wP,-1),BLK2)
put('side_vent_seal','Felt ring behind the side vent',[back.felt(1),back.felt(-1)],'8f8f8a',src='manual')
put('cover_brackets','Cover bracket with speed nut',back.brackets(),BLK2,src='manual')
"""+_s[j:]
_s=_s.replace("sls=layer(S_,0,-3,1)","sls=layer(S_,0,-3,1); put('front_panel','Ribbed panel under the front edge',back.tray(S_,wd,layer,prism),BLK2,src='manual')",1)
i=_s.index("side(plD,OUT_,1,'side_vent_left'"); _s=_s[:i]+_s[_s.index("\n",i)+1:]
_s=_s.replace("; side(plP,wP,-1,'side_vent_right','Side air vent, right (64228397716)',pA)","")
i=_s.index("# instrument cluster: a stand-in"); j=_s.index("\ndef clip(P,n",i)
_s=_s[:i]+"""# instrument cluster: gauge layout from BMW's repair manual photo R62 0020
ce=e2.centroid; w0=e2.bounds; W_,H_=w0[2]-w0[0],w0[3]-w0[1]; loc=lambda x:mv(x,plI.t)
R=min(H_*.39,W_/2/3.72); cx_,cy_=ce.x,ce.y+H_*.02; ds=[(cx_+s_*k*R,cy_+dy*R,r*R,q) for s_,k,dy,r,q in((-1,1.13,0,1,32),(1,1.13,0,1,28),(-1,2.87,-.52,.6,8),(1,2.87,-.52,.6,8))]; print('cluster',round(W_),round(H_),'big dial radius',round(R,1))
def turn(s,cx,cy,a): t=gp_Trsf(); t.SetRotation(gp_Ax1(gp_Pnt(0,0,0),gp_Dir(0,0,1)),np.radians(a)); t2=gp_Trsf(); t2.SetTranslation(gp_Vec(float(cx),float(cy),0)); return mv(mv(s,t),t2)
def marks(cx,cy,r,n_):   # tick marks joined by a thin ring
    big=r>30; a0,sp=(212,244) if big else (150,120); o=[cut(cyl((0,0,-46.6),(0,0,1),r-1.6,.5),[cyl((0,0,-47),(0,0,1),r-2.4,2)])]
    for i_ in range(n_+1): L=(7 if i_%(4 if big else 4)==0 else 4)*(1 if big else .7); o.append(turn(box(r-2-L,-.45 if i_%4 else -.8,-46.6,r-1.8,.45 if i_%4 else .8,-46.1),0,0,a0-sp*i_/n_))
    return turn(fuse(o[0],o[1:]),cx,cy,0)
def needle(cx,cy,r,n_): big=r>30; dy=0 if big else -r*.35; return turn(fuse(cyl((0,0,-46.4),(0,0,1),r*.13,3.4),[box(-r*.2,-.9,-44.6,r*(.86 if big else .95),.9,-43.6)]),cx,cy+dy,207 if big else 150)
circ_=lambda q,g=0:Polygon([(q[0]+(q[2]+g)*np.cos(t),q[1]+(q[2]+g)*np.sin(t)) for t in np.linspace(0,2*np.pi,73)[:-1]])
base=loft([rg(1,-9.5,-47),rg(.985,-6,-83)]); lcd=sbox_(ds[0][0]-.55*R,ds[0][1]-.92*R,ds[0][0]+.55*R,ds[0][1]-.66*R); win=sbox_(cx_-.44*R,cy_+.86*R,cx_+.44*R,cy_+1.1*R)
face=e2.buffer(-11).intersection(sbox_(-500,cy_-1.12*R,500,500)); ar=[Polygon([(cx_+s_*R*(2.45),cy_+.5*R),(cx_+s_*R*2.28,cy_+.64*R),(cx_+s_*R*2.28,cy_+.56*R),(cx_+s_*R*2.12,cy_+.56*R),(cx_+s_*R*2.12,cy_+.44*R),(cx_+s_*R*2.28,cy_+.44*R),(cx_+s_*R*2.28,cy_+.36*R)]) for s_ in(1,-1)]
face=face.difference(unary_union([circ_(q,.4) for q in ds]+[win]+ar)); print('face pieces',face.geom_type)
put('instrument_cluster','Instrument cluster',fuse(base,[loc(x) for q in ds for x in [cut(cyl((q[0],q[1],-47.2),(0,0,1),q[2]+1.6,3.4),[cyl((q[0],q[1],-46.8),(0,0,1),q[2],9)])]]+[loc(x) for x in sharp(lcd.difference(lcd.buffer(-1)),-47.2,-45.6)]+[loc(cyl((cx_-2.2*R,cy_-.92*R,-47.2),(0,0,1),3.2,7))]),'151617',src='manual')
put('cluster_face','Instrument cluster, silver face',[loc(x) for x in sharp(max(face.geoms,key=lambda g:g.area) if hasattr(face,'geoms') else face,-47,-45.4)],'a9adb0',src='manual')
put('cluster_markings','Instrument cluster, scales and needles',[loc(f(*q)) for f in(marks,needle) for q in ds],'e8e6de',src='manual')"""+_s[j:]
open('build_src.py','w').write(_s)
_r=open('run.sh').read()
_r=_r.replace('gauge_backing,instrument_cluster"','gauge_backing,instrument_cluster,cluster_face,cluster_markings"').replace('"center_duct,side_duct_left,side_duct_right,vent_bracket"','"center_duct,center_vent_seal,side_duct_left,side_duct_right,window_duct_left,window_duct_right,side_vent_left,side_vent_right,side_vent_seal,cover_brackets,front_panel"').replace(',side_vent_left,light_switch,side_vent_right,',',light_switch,')
_r=_r.replace("instrument_cluster center_duct side_duct_left side_duct_right vent_bracket'","instrument_cluster cluster_face cluster_markings center_duct center_vent_seal side_duct_left side_duct_right window_duct_left window_duct_right side_vent_seal cover_brackets front_panel'")
open('run.sh','w').write(_r)
