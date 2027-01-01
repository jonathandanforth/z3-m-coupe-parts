"""Draft 4: gauges, lettering and light switch from the photos in the two listings (US black car, yellow car)."""
s=open('old_src3.py').read()
a=s.index("def marks(cx,cy,r,n_)"); b=s.index("def clip(P,n,up=")
new='''from matplotlib.textpath import TextPath; from matplotlib.font_manager import FontProperties
CP=type('Many',(),{}); 
def many(L):   # many small loose pieces kept as one named body
    c=TopoDS_Compound(); B_=BRep_Builder(); B_.MakeCompound(c); [B_.Add(c,x) for x in L]; return c
def tx(t,h,x=0,y=0,sx=1.,w=700,gap=0):   # text centred on x,y with capital height h
    fp=FontProperties(fname=f'rc{w}.ttf'); o=[]; X_=0
    for ch in t:
        if ch==' ': X_+=2.4; continue
        g=None
        for q in TextPath((0,0),ch,size=10,prop=fp).to_polygons(closed_only=True):
            q=Polygon(q).buffer(0); g=q if g is None else g.symmetric_difference(q)
        x0,_,x1,_=g.bounds; o.append(affinity.translate(g,X_-x0)); X_+=x1-x0+.75+gap
    g=unary_union(o); k=h/7.11; x0,_,x1,_=g.bounds; return affinity.translate(affinity.scale(affinity.translate(g,-(x0+x1)/2,-3.555),k*sx,k,origin=(0,0)),x,y).simplify(h*.006)
rad=np.radians
def pol(a,r,c=(0,0)): return (c[0]+r*np.cos(rad(a)),c[1]+r*np.sin(rad(a)))
def tick(a,r0,r1,w,c=(0,0)): p_,q_=pol(a,r0,c),pol(a,r1,c); return LineString([p_,q_]).buffer(w/2,cap_style=2)
def arc(a0,a1,r0,r1,c=(0,0)): T_=np.linspace(a0,a1,24); return Polygon([pol(t,r1,c) for t in T_]+[pol(t,r0,c) for t in T_[::-1]])
def disc(c,r,k=1.): q=Polygon([pol(t,r,c) for t in np.linspace(0,360,121)[:-1]]); return q.intersection(sbox_(c[0]-2*r,c[1]-k*r_flat(r),c[0]+2*r,c[1]+2*r)) if k<1 else q
r_flat=lambda r:r
def dial_ink(kind,R):   # printed marks of one dial, in units of its own radius: white, red, blue
    W,Rd,B=[],[],[]
    if kind=='mph':
        A=lambda v:186.5-1.4936*(v-20)
        for v in range(10,161,5): W.append(tick(A(v),.945,.825 if v%10==0 else .84,.034 if v%10==0 else .010)) if v!=55 else Rd.append(tick(A(v),.945,.84,.012))
        for v in range(20,161,20): W.append(tx(str(v),.108,*pol(A(v),.735 if v<150 else .715)))
        for v in range(20,261,10): W.append(tick(A(v/1.609),.57,.51 if v%20==0 else .535,.011))
        for v in range(20,261,20): W.append(tx(str(v),.074,*pol(A(v/1.609),.452)))
        W+= [tx('km/h',.05,0,.275,w=600),tx('MPH',.075,0,-.27),tx('SAE',.036,0,-.363)]
    if kind=='rpm':
        A=lambda v:182.3-30*(v-1) if v>=1 else 182.3+25.2*(1-v)
        red=[]
        for h in range(0,17):
            v=h/2; (red if v>=7 else W).append(tick(A(v),.945,.825 if h%2==0 else .855,.034 if h%2==0 else .011))
        for v in range(0,9): W.append(tx(str(v),.118,*pol(A(v),.725)))
        z=arc(A(6.72),A(8),.845,.945).union(Polygon([pol(A(6.45),.945),pol(A(6.72),.945),pol(A(6.72),.845)])).difference(unary_union(red).buffer(.012)); W+=red; Rd.append(z)
        W+=[tx('1/min',.066,0,.42),tx('x1000',.066,0,.31)]
        m=tx('M',.115,.075,-.53,sx=1.35); sl=lambda x:Polygon([(x,-.5875),(x+.042,-.5875),(x+.085,-.4725),(x+.043,-.4725)]); W.append(affinity.skew(m,14,0)); B+=[sl(-.175),sl(-.125)]; Rd.append(sl(-.075))
    if kind in('fuel','temp'):
        c=(0,-.45); A=lambda f:127.5-80*f
        for f in(0,.25,.5,.75,1): W.append(tick(A(f),.98,.84 if f in(0,.5,1) else .87,.034 if f in(0,.5,1) else .026,c))
        if kind=='fuel':
            Rd.append(arc(A(.02),A(.17),.85,.97,c)); W+=[tx('0',.13,-.665,.42),tx('1/2',.12,0,.68),tx('1/1',.13,.68,.42),tx('UNLEADED GASOLINE',.105,0,-.07,sx=.98),tx('ONLY',.12,0,-.80)]
            W+=[sbox_(-.10,.08,.05,.33).difference(sbox_(-.065,.21,.015,.29)),sbox_(-.13,.05,.08,.08),LineString([(.05,.17),(.10,.17),(.10,.10),(.15,.10),(.15,.24),(.09,.31)]).buffer(.013)]
        else:
            B.append(arc(A(.02),A(.17),.85,.97,c)); Rd.append(arc(A(.98),A(.83),.85,.97,c)); t_=np.linspace(-.17,.17,25)
            W+=[sbox_(-.022,.12,.022,.36),sbox_(.02,.30,.075,.32),sbox_(.02,.24,.075,.26)]+[LineString(np.c_[t_,y+.02*np.sin(t_*37)]).buffer(.012) for y in(.05,.11)]
    return W,Rd,B
R=min(W_/2/3.52,H_*.415); cx_,cy_=ce.x,ce.y+H_*.015; ds=[(cx_-1.08*R,cy_,R,'mph'),(cx_+1.08*R,cy_,R,'rpm'),(cx_-2.72*R,cy_-.39*R,.575*R,'fuel'),(cx_+2.72*R,cy_-.39*R,.575*R,'temp')]; print('cluster',round(W_,1),round(H_,1),'big dial radius',round(R,1))
FL=.845; Z=-46.6
def dshape(q,g=0): c=disc(q[:2],q[2]+g); return c.intersection(sbox_(-900,q[1]-(FL*q[2]+g),900,900)) if q[3] in('mph','rpm') else c
base=loft([rg(1,-9.5,-48),rg(.985,-6,-83)]); lcd=sbox_(ds[0][0]-.56*R,cy_-.80*R,ds[0][0]+.56*R,cy_-.45*R)
S1=lambda P,a_,b_:[loc(x) for x in sharp(P,a_,b_)]
rb=lambda x0,y0,x1,y1,r:sbox_(cx_+x0*R+r,cy_+y0*R+r,cx_+x1*R-r,cy_+y1*R-r).buffer(r,quad_segs=8)
wins=[rb(-.42,.86,.42,1.10,1.5),rb(-.19,-.82,.19,-.60,1.5)]; strip=[rb(-2.43,-1.16,-1.03,-.93,R*.11).union(sbox_(cx_-1.6*R,cy_-1.16*R,cx_-1.03*R,cy_-.93*R)),rb(-.98,-1.16,.98,-.93,.6),rb(1.03,-1.16,2.43,-.93,R*.11).union(sbox_(cx_+1.03*R,cy_-1.16*R,cx_+1.6*R,cy_-.93*R))]
ar=[Polygon([(cx_+s_*R*2.40,cy_+.42*R),(cx_+s_*R*2.27,cy_+.55*R),(cx_+s_*R*2.27,cy_+.47*R),(cx_+s_*R*2.16,cy_+.47*R),(cx_+s_*R*2.16,cy_+.37*R),(cx_+s_*R*2.27,cy_+.37*R),(cx_+s_*R*2.27,cy_+.29*R)]) for s_ in(1,-1)]
btn=(cx_-2.10*R,cy_-.76*R)
if not ONLY or ONLY&{'instrument_cluster','cluster_face','cluster_rings','cluster_markings','cluster_needles','cluster_blue_marks'}:
    face=e2.buffer(-9.8).intersection(sbox_(-500,cy_-1.27*R,500,500)).difference(unary_union([dshape(q,1.0) for q in ds]+wins+strip+ar+[disc(btn,3.6)])).difference(disc((cx_+2.0*R,cy_-.72*R),.075*R).difference(disc((cx_+2.0*R,cy_-.72*R),.055*R)))
    fp_=sorted(face.geoms,key=lambda g:-g.area) if hasattr(face,'geoms') else [face]; print('face pieces',[round(g.area,1) for g in fp_])
    ink=[]
    for q in ds:
        f_=lambda P:affinity.translate(affinity.scale(P,q[2],q[2],origin=(0,0)),q[0],q[1]); w_,r_,b_=[[f_(P) for P in L] for L in dial_ink(q[3],q[2])]; sh=dshape(q,-1.0)
        hub=disc((q[0],q[1]-(.45*q[2] if q[2]<R else 0)),(.15 if q[2]==R else .22)*q[2]); gs=lambda u:list(u.geoms) if hasattr(u,'geoms') else [u]; cl_=lambda L,no:[k for g in gs(unary_union(L).intersection(sh).difference(no)) if g.geom_type=='Polygon' for k in gs(g.buffer(-.02,join_style=2)) if k.area>.02] if L else []
        no=hub.buffer(.3).union(lcd.buffer(.3)) if q[3]=='mph' else hub.buffer(.3); ink.append((cl_(w_,no),cl_(r_,no),cl_(b_,no),hub))
    lift=lambda k,z0,z1:[x for i_ in ink for g in i_[k] for x in S1(g,z0,z1)]
    ZT=Z+.8   # dial plates end here, the print sits .15 mm proud and .35 mm deep
    dials=[x for q in ds for x in S1(dshape(q,.6),-48.6,ZT)]; dials+=S1(lcd.difference(lcd.buffer(-1)),ZT-.1,ZT+.9)+S1(unary_union(wins+strip).buffer(.5),-48.6,Z+.5)+[loc(cyl((btn[0],btn[1],-48.6),(0,0,1),3.1,8.6))]+[x for i_ in ink for x in S1(i_[3],ZT-.1,ZT+2.6)]
    put('instrument_cluster','Instrument cluster, housing and dial plates',main(cut(fuse(base,dials+S1(e2.buffer(-5.4),-52.6,-48.15)),[x for x in lift(0,ZT-.35,ZT+3)+lift(1,ZT-.35,ZT+3)+lift(2,ZT-.35,ZT+3)])),'17181a',src='listing')
    put('cluster_face','Instrument cluster, dark grey mask',S1(fp_[0],-48.2,-45.0),'3b3c3e',src='listing')
    put('cluster_rings','Instrument cluster, chrome dial rings',[loft_ring(q) for q in ds] if 0 else [fuse(S1(dshape(q,.95).difference(dshape(q,-.9)),Z+.82,-44.4)[0],S1(dshape(q,.4).difference(dshape(q,-.35)),-44.5,-43.7)) for q in ds],'d4d6d8',src='listing')
    put('cluster_markings','Instrument cluster, white numbers and marks',many(lift(0,ZT-.35,ZT+.15)),'f0efe9',src='listing')
    def ndl(q,a_,c,L,bk,w):   # tapered needle, a_ = where it points
        P=Polygon([(-bk*q[2],-w),(-bk*q[2],w),(L*q[2],w*.35),(L*q[2],-w*.35)]); P=affinity.translate(affinity.rotate(P,a_,origin=(0,0)),q[0],q[1]+c*q[2]); return S1(P,ZT+2.6,ZT+3.6)
    nd=ndl(ds[0],206.7,0,.89,.22,.055*R)+ndl(ds[1],207.5,0,.86,.22,.055*R)+ndl(ds[2],127.5,-.45,.90,.26,.036*R)+ndl(ds[3],127.5,-.45,.90,.26,.036*R)
    put('cluster_needles','Instrument cluster, red needles and marks',many(nd+lift(1,ZT-.35,ZT+.15)),'e0412c',src='listing')
    put('cluster_blue_marks','Instrument cluster, blue marks',many(lift(2,ZT-.35,ZT+.15)),'2f7fc4',src='listing')
'''
s=s[:a]+new+s[b:]
# put() keeps a compound whole
s=s.replace("    q=main(s,keep) if not isinstance(s,list)","    q=(s if isinstance(s,list) else [s]) if n in MANY else main(s,keep) if not isinstance(s,list)",1).replace("BLK='232528'","MANY={'cluster_markings','cluster_needles','cluster_blue_marks','light_switch_symbols'}\nBLK='232528'",1)
# SRS AIRBAG: outlined letters pressed into the lid
a=s.index("def letters("); b=s.index("put('airbag_lid',"); e=s.index("\n",b)
s=s[:a]+'''def lettering(uv,width):   # two lines, wide letters drawn as grooves
    X=p.hit(np.array([uv],float))[0][0]; a_,b_,_=p.to(X[None]); e_=.5; n=np.cross(p.ev(a_+e_,b_)[0]-X,p.ev(a_,b_+e_)[0]-X); n/=np.linalg.norm(n); n=n if n[2]>0 else -n; u=np.array([-1.,0,0]); u-=n*(u@n); u/=np.linalg.norm(u); t=gp_Trsf(); t.SetTransformation(gp_Ax3(P3(X),gp_Dir(*map(float,n)),gp_Dir(*map(float,u))),gp_Ax3())
    def line(txt,h,y,gap):
        g=tx(txt,h,0,0,gap=gap); x0,_,x1,_=g.bounds; return affinity.translate(affinity.scale(g,width/(x1-x0),1,origin=(0,0)),0,y)
    g=unary_union([line('AIRBAG',width*.115,0,1.9),line('SRS',width*.085,width*.135,1.1)]); o=[]
    w_=width*.0065
    ring=g.buffer(w_).difference(g.buffer(-w_)).simplify(.02); return [mv(x,t) for x in sharp(ring,-.55,3)]
put('airbag_lid','Passenger airbag lid (51458401073)',max(main(cut(LG,lettering((1622,641),LW*.135))),key=vol),'26282b')'''+s[e:]
s=s.replace("LG=main(common(layer2","LW=float(np.ptp(np.array(p.lid)[:,0])); print('lid width',LW)\nLG=main(common(layer2",1)
# light switch: flat round knob with a chrome rim, plaque with two symbols under it
a=s.index("def switch():"); b=s.index("put('light_switch',"); e=s.index("\n",b)
s=s[:a]+'''def sw_(k_):
    b0=inn.bounds; w=b0[2]-b0[0]; h=b0[3]-b0[1]; ic=inn.centroid; X=ic.x; Y=b0[3]-.30*h; up_=inn.intersection(sbox_(-300,Y-1,300,Y+1)).bounds; X=(up_[0]+up_[2])/2; r=min(.385*w,(up_[2]-up_[0])/2-1.,b0[3]-Y-.5); print('switch panel',round(w,1),round(h,1),'knob radius',round(r,1))
    L=lambda P,a_,b_:[mv(x,plD.t) for x in sharp(P,a_,b_)]; ci=lambda q:Polygon([pol(t,q,(X,Y)) for t in np.linspace(0,360,121)[:-1]]); so=lambda g:affinity.scale(g,1 if plD.u[0]<0 else -1,1,origin=(0,0))
    pc=(X,Y-1.62*r); pill=LineString([(pc[0]-.42*r,pc[1]),(pc[0]+.42*r,pc[1])]).buffer(.24*r)
    if k_=='rim': return main(fuse(L(ci(r).difference(ci(r*.925)),7.2,10.6)[0],L(ci(r*.985).difference(ci(r*.945)),10.5,11.1)))
    j=r*.18; ics=[]; q=(-.40*r,0)   # lamp symbol and side light symbol
    ics+=[disc((q[0],.0),j*.62).difference(disc((q[0],.0),j*.40)),sbox_(q[0]-j*.28,j*.55,q[0]+j*.28,j*.95)]+[tick(a_,j*.85,j*1.25,j*.16,(q[0],0)) for a_ in(0,180,215,325,270,145,35)]
    for s_ in(1,-1):
        cxs=.40*r+s_*j*.18; D_=Polygon([(cxs,-j*.5)]+[(cxs+s_*j*.62*np.cos(t),j*.5*np.sin(t)) for t in np.linspace(-np.pi/2,np.pi/2,15)]); ics+=[D_.difference(D_.buffer(-j*.16))]+[LineString([(cxs+s_*j*.80,y*.6),(cxs+s_*j*1.30,y)]).buffer(j*.08) for y in(-.55*j,-.18*j,.18*j,.55*j)]
    ics=[affinity.translate(so(g),*pc).intersection(pill.buffer(-.1)) for g in ics]; ics=[y for g in ics for y in (g.geoms if hasattr(g,'geoms') else [g]) if y.area>.02]
    U=unary_union(ics); U=list(U.geoms) if hasattr(U,'geoms') else [U]
    if k_=='sym': return many([x for g in U for x in L(g,-2.0,-1.5)])
    base=L(rnd(inn,2),-24,-1)[0]; base=cut(base,L(inn.buffer(-2.2,join_style=2),-26,-4.5)); c_=TopoDS_Shape(); BRepTools.Read_s(c_,'out/driver_cover.0.brep',BRep_Builder()); base=main(cut(base,[c_]),.03)[0]; print('base',time.time()-T0_,flush=True); plq=sbox_(X-.92*r,pc[1]-.42*r,X+.92*r,Y).buffer(-.3*r).buffer(.3*r)
    base=cut(base,L(plq.difference(plq.buffer(-.7)),-1.6,2)+L(pill,-1.65,2)+[x for g in U for x in L(g,-2.0,2)])
    s=fuse(base,L(ci(r*.80),-3,4)+L(ci(r*.97),3.5,7.5)+L(ci(r*.925-.05),7,10.7)); print('knob',time.time()-T0_,flush=True)
    q=inn.buffer(9,join_style=2).intersection(sbox_(-300,-300,cutx-.6,300) if sgn>0 else sbox_(cutx+.6,-300,300,300)).difference(inn.buffer(-2,join_style=2))
    return fuse(s,under([mv(x,plD.t) for x in sharp(q,-24,14)],dA)[:1])
def rboxat(x,y,w,h): return sharp(sbox_(x-w/2,y-h/2,x+w/2,y+h/2).buffer(-1).buffer(1),-5,1.4)[0]
put('light_switch','Light switch panel and knob',sw_('body'),BLK2,src='listing')
put('light_switch_rim','Light switch, chrome rim',sw_('rim'),'d4d6d8',src='listing')
put('light_switch_symbols','Light switch, white symbols',sw_('sym'),'f0efe9',src='listing')'''+s[e:]
a=s.index("R=min(H_*.39"); s=s[:a]+s[s.index('def turn(',a):]
s=s.replace("for uv in((538,603),(690,600)): cl.append(clip(on(np.array([uv],float),y=1040.)","print('plane',plI.o,plI.n)\nfor uv in((538,603),(690,600)): cl.append(clip(on(np.array([uv],float),y=965.)")
# louvred fronts: plate with rounded slots, scalloped wheel, white I / 0 and wheel mark (listing photos 60, 90, 99)
a=s.index("def lipped("); s=s[:a]+'''def fronts(s,pl,w,wins,wheel,io=1,n=7,sl=3,want='body',ztop=-1.):   # io: +1 when local +y is up
    q=w.buffer(-3.).buffer(-1.2).buffer(1.2); x0,y0,x1,y1=q.bounds; at=lambda x:(lambda g:(g.bounds[1],g.bounds[3]))(q.intersection(LineString([(x,-500),(x,500)]))); loc_=lambda L:[mv(x,pl.t) for x in L]
    ya,yb=[],[]
    def mp(x,f):   # height f (0 bottom, 1 top) of the recess at x, straight between its two ends
        a_,b_=at(x0+6),at(x1-6); t=(x-x0-6)/(x1-x0-12); lo=a_[0]+(b_[0]-a_[0])*t; hi=a_[1]+(b_[1]-a_[1])*t; return lo+(hi-lo)*f
    F0,F1=.13,.87; slots=[]; plates=[]; sliders=[]; vanes=[]
    for a_,b_ in wins:
        plates.append(Polygon([(a_,mp(a_,F0)),(b_,mp(b_,F0)),(b_,mp(b_,F1)),(a_,mp(a_,F1))]).buffer(-1).buffer(1)); pt=(F1-F0)/n; h=(mp((a_+b_)/2,1)-mp((a_+b_)/2,0))*pt
        for k in range(n):
            f=F1-pt*(k+.5); r_=h*.40; g=LineString([(a_+1.8+r_,mp(a_+1.8+r_,f)),(b_-1.8-r_,mp(b_-1.8-r_,f))]); slots.append(g.buffer(r_,quad_segs=6))
            if k==sl-1:
                xm=(a_+b_)/2; ym=mp(xm,f); hw=min(9.,(b_-a_)*.2); sliders+=[box(xm-hw,ym-r_*.86,ztop-5.5,xm+hw,ym+r_*.86,ztop+1.2)]+[cyl((xm+d,ym-r_*.86,ztop+1.2),(0,1,0),.95,r_*1.72) for d in np.linspace(-hw+1.,hw-1.,5)]+[box(xm-1.5,ym-r_-1,ztop-5.4,xm+1.5,ym+r_+1,ztop-3.4)]
    c0,c1=wheel; xc=(c0+c1)/2; wy0,wy1=mp(xc,F0),mp(xc,F1); hs=sbox_(c0-.7,wy0,c1+.7,wy1).buffer(-.6).buffer(.6)
    ytop=mp(xc,.935 if io>0 else .065); ybot=mp(xc,.065 if io>0 else .935)
    wh=(wy1-wy0)/2-.6; dp=min(5.5,wh*.3); rw=(wh*wh+dp*dp)/(2*dp); yc=(wy0+wy1)/2; cz=ztop+1.6-rw
    if want=='marks':
        o=LineString([(1.15*np.cos(t)+xc,1.75*np.sin(t)+ybot) for t in np.linspace(0,2*np.pi,33)]).buffer(.33); am=.42*np.arcsin(min(1,wh/rw))*io; t_=gp_Trsf(); t_.SetRotation(gp_Ax1(gp_Pnt(0,float(yc),float(cz)),gp_Dir(1,0,0)),-am); m=box(c0+.8,yc-.8,cz+rw-.5,c1-.8,yc+.8,cz+rw+.12)
        return loc_(sharp(o,-4.9,-4.35)+[box(xc-.4,ytop-1.8,-4.9,xc+.4,ytop+1.8,-4.35)]+[mv(m,t_)])
    OX=[P.buffer(-.6) for P in plates]; print('recess',[round(v) for v in q.bounds],'slots',[[round(v,1) for v in g.bounds] for g in slots[:2]])
    s=max(main(cut(s,loc_(sharp(q,-15.5,14)+[x for P in OX for x in sharp(P,-35.,-15)]+[box(xc-2.6,w.bounds[1]+.2,-2.4,xc+2.6,w.bounds[1]+5,9),box(xc-2.6,w.bounds[3]-5,-2.4,xc+2.6,w.bounds[3]-.9,9)]))),key=vol); vanes=[sharp(LineString([(x,-500),(x,500)]).buffer(.45).intersection(P.buffer(-1.)),-26,-6)[0] for P in OX for x in np.linspace(P.bounds[0],P.bounds[2],7)[1:-1]]
    allh=slots+[hs]; fl=unary_union([q.buffer(.8)]).difference(unary_union(plates).buffer(-.8)).difference(hs); fl=sharp(fl,-8,-4.5); pt_=[sharp(P,-7.,ztop)[0] for P in plates]
    pt_=[cut(P,[x for g in slots for x in sharp(g,-17,3)]) for P in pt_]; wl=main(common(cyl((c0,yc,cz),(1,0,0),rw,c1-c0),sharp(sbox_(c0-1,wy0-3,c1+1,wy1+3),-16.5,8)))[0]
    am=np.arcsin(min(1,wh/rw)); wl=cut(wl,[cyl((c0-1,yc+(rw+1.35)*np.sin(t),cz+(rw+1.35)*np.cos(t)),(1,0,0),2.1,c1-c0+2) for t in np.linspace(-am,am,6)[0:6]]); hz=[box(c0-2.5,wy0-1.5,-16.5,c1+2.5,wy1+1.5,-13.5)]
    s=fuse(s,loc_(fl+pt_+[wl]+hz+sliders+vanes)); return max(main(s),key=vol)
def sidef(pl,w,sg,k_,s=None):
    a_,_,b_,_=w.bounds; W=b_-a_; c=1 if (pl.u[0]>0)==(sg>0) else -1; wheel,win=((a_+.045*W+3,a_+.155*W+3),(a_+.185*W+3,b_-4.2)) if c>0 else ((b_-.155*W-3,b_-.045*W-3),(a_+4.2,b_-.185*W-3))
    return fronts(s,pl,w,[win],wheel,1 if pl.v[2]>0 else -1,7,4 if sg<0 else 3,k_)
'''+s[a:]
s=s.replace("recut('side_vent_left',plD,OUT_,1)","sidef(plD,OUT_,1,'body',recut('side_vent_left',plD,OUT_,1))").replace("recut('side_vent_right',plP,wP,-1)","sidef(plP,wP,-1,'body',recut('side_vent_right',plP,wP,-1))")
s=s.replace("(-4.7,4.7),deep=60),BLK2,src='scan')","(-4.7,4.7),deep=60),BLK2,src='scan')",1)
i=s.index("put('center_vent',"); j=s.index("\n",i); L=s[i:j]; e=L.index("lipped("); f=L.rindex(",BLK2"); L=L[:e]+"fronts("+L[e:f]+",plC,wC,[(-93,-7.5),(7.5,93)],(-4.4,4.4),1 if plC.v[2]>0 else -1,7,4,'body')"+L[f:]; s=s[:i]+"wC=rnd(Polygon(plC.to(cv)),3).buffer(-.3); "+L+s[j:]
j=s.index("\n",s.index("put('side_vent_left',")); s=s[:j]+"\nput('vent_marks','Vents, white I and 0 marks',[many(sidef(plD,OUT_,1,'marks')),many(sidef(plP,wP,-1,'marks')),many(fronts(None,plC,wC,[(-93,-7.5),(7.5,93)],(-4.4,4.4),1 if plC.v[2]>0 else -1,7,4,'marks'))],'f0efe9',src='listing')"+s[j:]
s=s.replace("'light_switch_symbols'}","'light_switch_symbols','vent_marks'}",1)
# lettering groove follows the curved lid
s=s.replace("return [mv(x,t) for x in sharp(ring,-.55,3)]","return [y for x in sharp(ring,-25,25) for y in main(common(mv(x,t),[layer(p,4,-.3,2)]))]")
open('build_src.py','w').write(s)
