"""front panel over the radiator and both strut tower panels, redrawn as clean pressings"""
from press import *
def curve(p,n=60):
    from scipy.interpolate import CubicSpline
    p=np.array(p,float);t=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T)**.6)];return [tuple(q) for q in CubicSpline(t,p)(np.linspace(0,t[-1],n))]
def front_panel():
    plat=[(0,-505),(150,-508),(175,-500),(190,-475),(290,-470),(335,-478),(346,-506),(352,-532),(378,-508),(385,-492),(420,-478),(500,-445),(535,-415),(560,-390),(620,-370),(640,-330),(655,-285),(620,-292),(560,-322),(500,-366),(460,-388),(400,-420),(340,-445),(300,-447),(0,-447)]
    A=Poly(mask(plat,[],[(136,-499,32),(404,-446,30),(495,-411,26),(268,-452,30),(262,-497,14),(320,-455,30),(596,-337,44),(410,-388,20)]),4,mR=~mask([(585,-390),(495,-420),(495,-350),(585,-330)]),extra=[(660,-240,668),(684,-250,667),(650,-232,668),(672,-230,669)],show='plateau')
    led=[(0,-572),(110,-572),(150,-554),(222,-556),(300,-548),(340,-532),(330,-520),(300,-503),(230,-507),(205,-514),(165,-538),(0,-538)]
    B=Poly(mask(led,[],[(262,-531,24),(308,-541,20)]),2,mR=~mask([(120,-600),(248,-600),(248,-490),(120,-490)]),show='ledge')
    C1=curve([(-10,-525),(70,-525.5),(135,-528),(160,-526),(178,-516),(193,-502),(212,-492),(236,-488.5),(262,-488),(292,-489),(315,-494),(334,-507),(348,-524),(362,-548)],90)
    front=[(9,-577),(112,-577,60),(138,-563,30),(165,-555,40),(205,-556,60),(240,-562,20),(285,-564,80),(330,-551,80),(364,-527,60),(386,-502,12),(398,-490,14),(432,-489,18),(470,-473,90),(520,-447,90),(545,-428,8),(547,-413,10),(563,-392,20),(581,-384,16),(610,-386,20),(631,-370,28),(655,-336,24),(676,-318,12),(684,-298,24),(686,-262,30),(686,-244,16),(668,-229,15),(648,-237,14),(640,-257,8)]
    back=[(618,-279,40),(600,-288,40),(560,-308,40),(532,-325,16),(518,-340,8),(497,-350,30),(478,-364,12),(462,-371,24),(430,-375,30),(402,-391,14),(384,-402,6),(383,-412,5),(366,-416,10),(347,-420,10),(336,-435,10),(312,-443,30),(287,-446,12),(273,-441,5),(266,-430,4),(246,-429,4),(239,-440,5),(188,-440,5),(183,-431,4),(169,-431,4),(164,-438,5),(9,-438)]
    h=lines_arcs([(p[0],p[1],p[2] if len(p)>2 else 0) for p in front+back]);h=[s for s in h if not(s[0]=='l' and abs(s[1][0]-9)<1e-6 and abs(s[2][0]-9)<1e-6)]
    # join both halves across the middle
    i=next(k for k,s in enumerate(h) if np.hypot(*(s[1]-np.array((9,-577))))<1e-6);h=h[i:]+h[:i];a,b=h[0][1],h[-1][-1];M=lambda p:np.array((-p[0],p[1]))
    outer=h+[('l',b,M(b))]+flip(h)+[('l',M(a),a)]
    lipF=curve([(418,-481),(445,-475),(480,-459),(515,-441),(538,-422),(556,-404),(580,-386)],40);lipB=curve([(320,-441),(345,-440),(362,-436),(378,-429.5),(395,-421),(412,-411.5),(429,-400.5),(450,-387.5),(476,-371),(500,-357),(526,-339),(556,-322),(592,-308),(622,-291)],60)
    E=curve([(545,-376),(570,-377),(588,-377.5),(604,-376),(620,-365),(633,-346),(643,-328),(654,-314),(668,-306),(694,-303)],60);BR=[(604,-296),(628,-284),(645,-275),(692,-257)];SM=[(-5,-541),(22,-541),(27,-548),(60,-551.5),(110,-552),(160,-549.5),(196,-551),(225,-566)]
    def z(X,Y):
        x=abs(X);xc=np.where(x<100,x*x/200+50,x);d=side(x,Y,C1,[(800,-700),(900,-100),(-10,-100)]);k=smooth(d/19+.5);k=k+(1-k)*smooth((x-322)/34);zA=A(xc,Y);zB=B(xc,Y);Z=zB+(zA-zB)*k;far=smooth((x-345)/30)
        # rolled front edge of the wing, lower flange outside the S-shaped crease, rolled rear edge
        dl=side(x,Y,lipF,[(580,-300),(300,-300),(300,-470)]);Z-=5*(1-smooth(dl/9+.5))*smooth((x-405)/30)*smooth((556-x)/16)
        de=side(x,Y,E,[(694,-150),(400,-150),(400,-376)]);Z-=10.5*(1-smooth(de/13+.5))*smooth((x-566)/16)
        db=side(x,Y,lipB,[(700,-500),(320,-600)]);Z-=3*(1-smooth(db/6+.5))*smooth((x-350)/16)*smooth((640-x)/20)
        Z-=2.4*smooth((Y+447.5)/7+.5)*(1-smooth((x-222)/20));dr=side(x,Y,BR,[(692,-450),(604,-450)]);Z-=2.4*(1-smooth(dr/3.5+.5))*smooth((x-622)/8)
        ds=side(x,Y,SM,[(225,-480),(-5,-480)]);Z-=1.3*(1-smooth(ds/3.2+.5))*(1-smooth((x-205)/20))
        c=lambda a,b:np.hypot(x-a,Y-b)
        Z+=3.2*(1-smooth((c(403.6,-447)-19.5)/6));Z-=4.5*(1-smooth((c(136,-500)-17)/11));Z+=1.5*(1-smooth((c(261,-530)-20.5)/4))
        for q,r,hh,w in((slot,0,3.5,8),(eye,0,4.5,9)):Z-=hh*np.clip(1+sdist(x,Y,poly(q))/w,0,1)**2
        return Z
    slot=lines_arcs([(485,-428,9),(505,-428,9),(505,-394,9),(485,-394,9)]);eye=track(599,-337,38,30,53,32)
    H=[circ(308,-540.5,12.5),circ(136,-500,9),slot,eye,circ(261,-496.5,4.3),circ(67,-572,2.6),circ(187,-543,2.6),circ(158,-446,3.4),lines_arcs([(248,-439),(262,-439),(262,-433),(248,-433)]),track(244,-549.5,.75,.66,13,8),circ(261,-530,13),track(373,-422.5,.86,-.5,9,3.4)]
    holes=[circ(0,-446,3.5)]
    for q in H:holes+=[q,flip(q)]
    cr=[];o=(-10.5,-7,-3.5,0,3.5,7,10.5)
    for l,of in((C1,o),(lipF,(-4.5,-1.5,1.5,4.5)),(E,(-6.5,-2,2,6.5)),(lipB,(-3.6,-1.4,1.4,3.6)),(BR,(-1.7,1.7)),(SM,(-1.6,1.6)),([(0,-447.5),(225,-447.5)],(-3.5,3.5))):cr+=along(l,of,8)
    for x,y,rr in((403.6,-447,(19.5,21.5,23.5,25.5)),(136,-500,(17,22,28)),(261,-530,(20.5,24.5))):
        for r in rr:cr.append(np.array(ring2(x,y,r,26)))
    cr+=[np.c_[-np.asarray(q)[:,0],np.asarray(q)[:,1]] for q in cr];
    if 'DBG' in os.environ:
        xs=np.arange(-692,693,4.);ys=np.arange(-582,-220,4.);XX,YY=np.meshgrid(xs,ys);S,_=bsurf(xs,ys,z(XX,YY),.3)
        for t in (outer,):
            for q in range(len(t)):
                g=np.hypot(*(t[q][-1]-t[(q+1)%len(t)][1]))
                if g>1e-7:print('gap',q,g,t[q],t[(q+1)%len(t)])
        w=solid(S,outer,[],2.4);print('outer only',len(outer),len(w.faces().vals()),w.val().Volume());[print(i,h[0][1].round(1),len(w.faces().vals()),round(w.val().Volume())) for i,h in enumerate(holes) for w in [solid(S,outer,[h],2.4)]];return
    return make('front-panel',z,(-692,692,-582,-224),outer,holes,2.4,cr,cap=17000)
TOP=[(425,-10),(450,-30),(500,-40),(560,-30),(590,0),(595,60),(580,105),(530,120),(470,115),(430,95),(415,50)]
def apron(sd):
    """strut tower and inner fender panel; sd: L is the car's left, R its right (drawn on +x, mirrored at the end)"""
    L=sd=='L'
    T=Poly(mask(TOP,[],[(489,56,50),(489,-1,17),(437,85,17),(538,87,17)]),2,show='tower top')
    fl=[(655,-255),(690,-255),(712,-150),(716,0),(716,190),(665,190),(655,100),(655,-60),(645,-120)]
    W=Poly(mask(fl,[],[(665,-191,20),(676,-206,22),(694,8,10),(645,117,30)]),4,mR=~mask([(662,-255),(620,-255),(620,-90),(655,-90)]),mL=~mask([(620,-180),(668,-60),(700,100),(720,200),(640,200),(600,-60)]),show='flange')
    face=[(440,-285),(560,-285),(600,-260),(608,-225),(600,-150),(590,-125),(500,-122),(455,-122),(425,-150),(425,-250)]
    mR=~mask([(660,-100),(588,-150),(570,-250),(600,-330),(700,-300)]);mL=~(mask([(420,-215),(420,-120),(620,-120),(660,-180),(640,-300),(560,-300),(585,-150),(480,-140)]))
    F=Poly(mask(face,[],[(505,-133,16)]),2,sides='R' if L else 'L',mR=mR,mL=mL,show='sloped front')
    cx=lambda X:np.clip(X,425,640);cy=lambda Y:np.clip(Y,-300,-90)
    # plan outline of the tower's crown, and how steeply the wall falls from it on each side
    K=[(412,54,10),(411,20,10),(417,-10,9),(434,-33,6.5),(462,-48,3.8),(503,-52,2.7),(542,-47,2.3),(572,-34,1.8),(591,-12,1.4),(601,18,1.27),(603,60,1.27),(593,100,1.5),(566,128,2.0),(520,139,2.3),(468,135,2.8),(434,113,5),(418,88,9)]
    q=np.array(K+K[:1],float);from scipy.interpolate import CubicSpline
    t=np.r_[0,np.cumsum(np.hypot(*np.diff(q[:,:2],axis=0).T))];cs=CubicSpline(t,q,bc_type='periodic');q=cs(np.linspace(0,t[-1],720)[:-1]);crown=[tuple(p) for p in q[:,:2]]
    from scipy.spatial import cKDTree
    tr=cKDTree(q[:,:2]);from matplotlib.path import Path
    def ribend(a):
        r=np.arange(50,140,.5);p=np.c_[489.3+r*np.cos(a),56.4+r*np.sin(a)];k=Path(crown).contains_points(p);return r[k].max()+5
    ribs=[[(489.3+r*math.cos(a),56.4+r*math.sin(a)) for r in(51,ribend(a))] for a in np.radians([2,62,121,182,239,301])]
    # end of the flange toward the tower: the outer foot of the tower
    PC={}
    def rows(a,b,offs,step,keep=None):
        """mesh rows beside the line where two of the surfaces meet"""
        import contourpy
        X,Y=np.meshgrid(np.arange(350,718,2.),np.arange(-404,162,2.));z(X,Y);D=PC[a]-PC[b]
        if keep:D=np.where(keep(X,Y),D,np.nan)
        o=[]
        for l in contourpy.contour_generator(X,Y,np.ma.masked_invalid(D)).lines(0):
            if len(l)>8 and np.hypot(*np.diff(l,axis=0).T).sum()>30:o+=along(l,offs,step)
        return o
    def z(X,Y):
        P=np.c_[X.ravel(),Y.ravel()];d,i=tr.query(P);ins=Path(crown).contains_points(P);d=np.where(ins,0,d).reshape(X.shape);near=q[i];s=near[:,2].reshape(X.shape);ex=np.where(ins,P[:,0],near[:,0]).reshape(X.shape);ey=np.where(ins,P[:,1],near[:,1]).reshape(X.shape)
        rho=9.;tw=T(ex,ey)-s*(np.sqrt(d*d+rho*rho)-rho);Wz=W(np.clip(X,650,716),np.clip(Y,-262,190))-9*smooth((-226-Y)/14);Rz=466+(Y+250)*.045;Fz=F(cx(X),cy(Y))-np.clip(425-X,0,99)*2.5+np.clip(X-(605 if L else 613),0,99)*2.2
        g=smax(smin(Fz,Wz,13),Rz,9);k=smooth((Y+112)/40)*smooth((478-X)/40);base=smax(g*(1-k)+Rz*k,Rz,3);PC['tw'],PC['base'],PC['Fz'],PC['Wz'],PC['Rz'],PC['s']=tw,base,Fz,Wz,np.broadcast_to(Rz,X.shape),s;Z=smax(base,tw,np.clip(6*s,12,60))
        for l in ribs:Z+=rib(X,Y,l,2.6,9,15)
        c=lambda a,b:np.hypot(X-a,Y-b);Z+=.8*(1-smooth((c(489.3,56.4)-47)/4))
        # edge of the lapped sheet beside the frame rail, seam at the foot of the tower
        Z-=1.4*(1-smooth((X-419)/3.2+.5))*smooth((-108-Y)/8)*smooth((Y+300)/8)
        for l,h,w in ([([(500,-109),(548,-110.5),(592,-107)],1.3,3.5),([(662,-242),(655,-205),(652,-160),(650,-110),(652,-70)],1.6,5)]):Z+=rib(X,Y,l,h,w,10)
        if not L:
            Z+=1.8*smooth(sdist(X,Y,lines(PADR))/4+.5);Z+=1.6*(1-smooth((c(453,-163)-29)/4));Z+=1.2*(1-smooth((c(632,-222)-17)/4))
        else:Z+=1.6*(1-smooth((c(568,-157)-8)/3));Z+=1.3*(1-smooth((c(447,-263)-12)/4))
        Z+=1.*(1-smooth((c(668,-192)-12)/4)) if L else 1.*(1-smooth((c(677,-206)-15)/4))
        return Z
    lines=lambda p:poly(lines_arcs(p));PADR=[(568,-104,4),(606,-104,6),(600,-78,6),(584,-68,8),(566,-76,8)]
    outer=lines_arcs([(365,-398,3),(403,-398,3),(404,-306,6),(409,-299,6),(500,-300,20),(562,-322,20),(638,-318,30),(682,-296,16),(698,-240,60),(709,-170,60),(711,-60,60),(711,156,4),(354,156,4),(358,-40,60)])
    B=[(489.3,56.4,43)] ;S=[(489.3,-1.4),(435.8,85.2),(538.4,87.1)]
    H=[circ(*B[0])]+[circ(x,y,5.2) for x,y in S]+[circ(546.5,23,2.8),circ(492.5,106.5,2.8),circ(694,9,6.2)]
    H+=[circ(382,-169.5,20)]+[circ(675,-17,2.8),circ(674.5,105,2.8),circ(668,-192,7)] if L else [circ(453,-163,23),circ(503,-133,10.5),circ(632,-222,12.5),circ(674,-174,2.6),circ(680,-92,2.6),circ(588,-89,3.4),circ(442,-266,7),circ(677,-206,8)]
    cr=[];
    n_=np.gradient(q[:,:2],axis=0);n_=np.c_[n_[:,1],-n_[:,0]]/np.linalg.norm(n_,axis=1)[:,None];sg=1 if Path(crown).contains_point(q[0,:2]-n_[0]*3) else -1;ix=np.arange(0,len(q),7)
    # rows round the tower: over the crown, evenly down the wall, and close together at its foot, all on the same spokes
    foot=[]
    for i in ix:
        d=np.arange(2,130,1.);p=q[i,:2]+n_[i]*sg*d[:,None];z(p[:,:1],p[:,1:]);w=(PC['tw']-PC['base'])[:,0];k=np.where(w<0)[0];foot.append(130. if not len(k) else d[0] if k[0]==0 else d[k[0]-1]+w[k[0]-1]/(w[k[0]-1]-w[k[0]]))
    from scipy.ndimage import gaussian_filter1d as G1
    foot=np.array(foot)
    for u in(-7,-3.5,-1,1,3,5.5,8.5):cr.append(q[ix,:2]+n_[ix]*sg*u)
    for f_ in(.32,.44,.56,.68,.8,.9):cr.append(np.array([q[i,:2]+n_[i]*sg*k*f_ for i,k in zip(ix,foot) if k*f_>10.5]))
    for u in(-3.2,-1.4,.4,2.4,5,9):cr.append(np.array([q[i,:2]+n_[i]*sg*(k+u) for i,k in zip(ix,foot) if k+u>10.5 and k<128]))
    off=lambda X,Y:np.hypot(X-505,(Y-45)*1.05)>112
    cr+=rows('Fz','Wz',(-7,-4,-1.4,1.4,4,7),8,off)+rows('Fz','Rz',(-5,-2,2,5),8,off)+rows('Wz','Rz',(-5,-2,2,5),8,off)
    for l in ribs:cr+=along(l,(-9.5,-6.8,-4.4,-2.1,0,2.1,4.4,6.8,9.5),5)
    cr+=along([(419,-296),(419,-114)],(-2,2),7)+along([(662,-242),(655,-205),(652,-160),(650,-110),(652,-70)],(-3,0,3),6)+along([(500,-109),(548,-110.5),(592,-107)],(-2,0,2),6)
    if not L:cr+=along(lines(PADR),(-2.2,2.2),6,True)
    return make('front-apron' if L else 'front-apron-right',z,(348,716,-404,160),outer,H,3.4 if 0 else 3.,cr,mirror=not L,cap=18000,even=True)
def left():return apron('L')
def right():return apron('R')
if __name__=='__main__':
    for n in sys.argv[1:] or ['front_panel']:globals()[n]()
