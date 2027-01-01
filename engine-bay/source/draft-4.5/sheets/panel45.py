"""4.5: rear edge after the straight-down photo of a clean S52 car and the scan: flange under the radiator seal on the car's right, gap on its left, five notches for the rubber clips, step line under the three holes, condenser mounts at Y -452
4.4: front panel over the radiator, redrawn after three photos of 2026-12-29 (another S52 M Coupe); size and place still from the scan"""
import sys;sys.path.insert(0,"project/w/s2")
from press import *
from panel4 import curve
def front_panel():
    """4.4: front edge, raised bridge, shelf behind the hood lock and the uneven hole rows after three photos of 2026-12-29"""
    plat=[(0,-505),(150,-508),(175,-500),(190,-475),(290,-470),(335,-478),(346,-506),(352,-532),(378,-508),(385,-492),(420,-478),(500,-445),(535,-415),(560,-390),(620,-370),(640,-330),(655,-285),(620,-292),(560,-322),(500,-366),(460,-388),(400,-420),(340,-445),(300,-447),(0,-447)]
    A=Poly(mask(plat,[],[(136,-499,32),(404,-446,30),(495,-411,26),(268,-452,30),(262,-497,14),(320,-455,30),(596,-337,44),(410,-388,20)]),4,mR=~mask([(585,-390),(495,-420),(495,-350),(585,-330)]),extra=[(660,-240,668),(684,-250,667),(650,-232,668),(672,-230,669)],show='plateau')
    led=[(0,-572),(110,-572),(150,-554),(222,-556),(300,-548),(340,-532),(330,-520),(300,-503),(230,-507),(205,-514),(165,-538),(0,-538)]
    B=Poly(mask(led,[],[(262,-531,24),(308,-541,20)]),2,mR=~mask([(120,-600),(248,-600),(248,-490),(120,-490)]),show='ledge')
    # lines read from the photo of the whole bay: foot of the low deck around the lock ring, crease at the foot of the wall
    L2=curve([(-10,-537),(70,-537),(140,-536),(163,-534.5),(200,-534.5),(218,-533.5),(228,-531),(232.5,-524),(237,-511.3),(245.2,-504.3),(257,-499.5),(270.5,-498.5),(291,-507),(308.6,-517),(325.4,-527.5),(342.3,-537.2),(362,-550),(374,-560)],130)
    C1=curve([(-10,-533),(70,-533),(140,-533),(168,-531),(182.5,-526.2),(192,-522),(202.8,-515.5),(211.4,-509),(225.2,-500.2),(246,-493.6),(268.6,-490.5),(286,-491),(305,-494.5),(316,-499.5),(328.5,-508.9),(336.7,-514.9),(350,-523.6),(361,-531),(374,-541)],130)
    front=[(9,-553),(186,-553,10),(211,-574,12),(232,-577,20),(302,-577.5,16),(324,-566,40),(350,-546.5,60),(367,-531,40),(386,-502,12),(398,-490,14),(432,-489,18),(470,-473,90),(520,-447,90),(545,-428,8),(547,-413,10),(563,-392,20),(581,-384,16),(610,-386,20),(631,-370,28),(655,-336,24),(676,-318,12),(684,-298,24),(686,-262,30),(686,-244,16),(668,-229,15),(648,-237,14),(640,-257,8)]
    back=[(618,-279,40),(600,-288,40),(560,-308,40),(532,-325,16),(518,-340,8),(497,-350,30),(478,-364,12),(462,-371,24),(430,-375,30),(402,-391,14),(384,-402,6),(383,-412,5),(366,-416,10),(347,-420,10),(336,-435,10),(318,-442,20),(302,-441,6),(298,-425,5),(244,-425,5),(239,-440,5),(188,-440,5),(183,-431,4),(169,-431,4),(164,-438,5),(9,-438)]
    F_=[(p[0],p[1],p[2] if len(p)>2 else 0) for p in front];HB=back[:back.index((318,-442,20))]+[(318,-441,14),(296,-435,16),(271,-435,8)]
    nt=lambda x,y0:[(x+8.6,y0,1.2),(x+8.6,-438,4),(x-8.6,-438,4),(x-8.6,y0,1.2)]
    left=HB+[(266,-428,4)]+nt(254,-428)+[(241,-428,4),(236,-440.5,6),(172,-440.5,6),(167,-424,4)]+nt(153.5,-424)+nt(31.7,-424)+[(9,-424)]
    right=HB+[(265,-424,5)]+nt(249.5,-424)+nt(107.5,-424)+[(9,-424)]
    H_=[]
    for bk in(left,right):
        h=lines_arcs(F_+[(p[0],p[1],p[2] if len(p)>2 else 0) for p in bk]);h=[s for s in h if not(s[0]=='l' and abs(s[1][0]-9)<1e-6 and abs(s[2][0]-9)<1e-6)]
        i=next(k for k,s in enumerate(h) if np.hypot(*(s[1]-np.array((9,-553))))<1e-6);H_.append(h[i:]+h[:i])
    M=lambda p:np.array((-p[0],p[1]));a,b=H_[0][0][1],H_[0][-1][-1]
    outer=H_[0]+[('l',b,M(b))]+flip(H_[1])+[('l',M(a),a)]
    lipF=curve([(418,-481),(445,-475),(480,-459),(515,-441),(538,-422),(556,-404),(580,-386)],40);lipB=curve([(320,-441),(345,-440),(362,-436),(378,-429.5),(395,-421),(412,-411.5),(429,-400.5),(450,-387.5),(476,-371),(500,-357),(526,-339),(556,-322),(592,-308),(622,-291)],60)
    E=curve([(545,-376),(570,-377),(588,-377.5),(604,-376),(620,-365),(633,-346),(643,-328),(654,-314),(668,-306),(694,-303)],60);BR=[(604,-296),(628,-284),(645,-275),(692,-257)];SM=[(-5,-541),(22,-541),(27,-548),(60,-551.5),(110,-552),(160,-549.5),(196,-551),(225,-566)]
    sp=lambda d,r:.5*(d+np.sqrt(d*d+r*r))-.0
    smin=lambda a,b,r:.5*(a+b-np.sqrt((a-b)**2+r*r))
    def z(X,Y):
        x=abs(X);xc=np.where(x<100,x*x/200+50,x);inn=[(800,-700),(900,-100),(-10,-100)];d2=side(x,Y,L2,inn);d1=side(x,Y,C1,inn)
        Yc=np.where(x<272,np.minimum(Y,-444),Y);zA=A(xc,Yc)-.03*np.maximum(0,Y+444)*(x<272);t=smooth((x-188)/34);zB=B(xc,Y)*(1-t)+(640+.10*(Y+532.5))*t;zB=zB-9*smooth((-566-Y)/12)*t
        # the deck rises over a low ledge, then up the steep wall to the upper surface; every corner rounded
        lo=zB+(.74+.31*np.clip((290-x)/45,0,1))*sp(d2-1.,2.4)*smooth((x-168)/20)+(1.7-.5*np.clip((290-x)/45,0,1)*smooth((x-190)/20))*sp(d1-.6,2.6);zA=zA+2*np.maximum(0,-d1-2)*(1-smooth((x-345)/20));Z=smin(zA,lo,3.);k=np.clip((Z-zB)/np.maximum(zA-zB,1),0,1)
        # recess for the condenser's rubber mount, cut into the rear half of the upper surface
        nt=np.minimum(np.minimum(x-(246.5+(np.clip(-462-Y,0,20))*.25),297-(np.clip(-462-Y,0,20))*.55-x),Y+494);zn=692.6-.02*(Y+440)-.85*sp(-470.5-Y,3.);dn=sp(Z-zn,3.)*smooth(nt/6.5+.5);Z=Z-dn;far=smooth((x-345)/30)
        # rolled front edge of the wing, lower flange outside the S-shaped crease, rolled rear edge
        dl=side(x,Y,lipF,[(580,-300),(300,-300),(300,-470)]);Z-=5*(1-smooth(dl/9+.5))*smooth((x-405)/30)*smooth((556-x)/16)
        de=side(x,Y,E,[(694,-150),(400,-150),(400,-376)]);Z-=10.5*(1-smooth(de/13+.5))*smooth((x-566)/16)
        db=side(x,Y,lipB,[(700,-500),(320,-600)]);Z-=3*(1-smooth(db/6+.5))*smooth((x-350)/16)*smooth((640-x)/20)
        Z-=2.4*smooth((Y+447.5)/7+.5)*(1-smooth((x-222)/20));dr=side(x,Y,BR,[(692,-450),(604,-450)]);Z-=2.4*(1-smooth(dr/3.5+.5))*smooth((x-622)/8)
        # bridge over the lower sheet, left of the middle (car's left), only on one side
        br=sdist(X,Y,[(-31,-580),(-29,-549),(-22,-538.5),(52,-538.5),(59,-549),(61,-580)]);Z+=6.5*smooth(br/7+.5)*(1-k)
        yl=-454.-6.5*sum(np.exp(-((X-q)/9.)**2) for q in(0,154,-202));Z-=1.1*smooth((Y-yl)/2.4+.5)*smooth((X+232)/12)*smooth((222-X)/12)*(1-smooth((Y+444)/6+.5))
        c=lambda a,b:np.hypot(x-a,Y-b)
        Z+=3.2*(1-smooth((c(403.6,-447)-19.5)/6));Z-=7.5*(1-smooth((c(136,-501)-15)/9.5));
        for a,b in((0,-446),(154,-446),(-202,-447)):Z-=1.6*np.exp(-((X-a)**2+(Y-b)**2)/50.)
        for q,r,hh,w in((slot,0,3.5,8),(eye,0,4.5,9)):Z-=hh*np.clip(1+sdist(x,Y,poly(q))/w,0,1)**2
        return Z
    slot=lines_arcs([(485,-428,9),(505,-428,9),(505,-394,9),(485,-394,9)]);eye=track(599,-337,38,30,53,32)
    H=[circ(309.5,-541.5,14.3),circ(136,-501,9),slot,eye,circ(259,-531,13),circ(258.5,-488.6,3.2),circ(240.5,-556.8,3),circ(285.5,-556.8,3),circ(268,-452,12.6),track(373,-422.5,.86,-.5,9,3.4)]
    holes=[circ(0,-446,3.5),circ(154,-446,3.5),circ(-202,-447,3.5),circ(-186,-543,3.),circ(131,-545,3.4)]
    for q in H:holes+=[q,flip(q)]
    cr=[];o=(-10.5,-7,-3.5,0,3.5,7,10.5)
    for l,of in((C1,o),(lipF,(-4.5,-1.5,1.5,4.5)),(E,(-6.5,-2,2,6.5)),(lipB,(-3.6,-1.4,1.4,3.6)),(BR,(-1.7,1.7)),(L2,(-6,-3,-1,1,3.5,6)),([(0,-447.5),(225,-447.5)],(-3.5,3.5))):cr+=along(l,of,8)
    for x,y,rr in((403.6,-447,(19.5,21.5,23.5,25.5)),(136,-501,(12,16,20,24.5,30)),(259,-531,(18,24.5))):
        for r in rr:cr.append(np.array(ring2(x,y,r,26)))
    cr+=[np.c_[-np.asarray(q)[:,0],np.asarray(q)[:,1]] for q in cr];cr+=along([(-29,-552),(-29,-549),(-22,-538.5),(52,-538.5),(59,-549),(59,-552)],(-3.5,-1,1.5,4),6)
    for q in((246.5,-440),(246.5,-462),(251.5,-482)),((297,-440),(297,-462),(286,-482)):
        for m in(1,-1):cr+=along([(m*a,b) for a,b in q],(-4.5,-2,0,2,4.5),6)
    for m in(1,-1):cr+=along([(m*240,-470.5),(m*303,-470.5)],(-4,-1.5,1.5,4),7);cr+=along([(m*214,-568),(m*304,-568)],(-6,-2,2,6),9)
    cr+=along([(-226,-454),(-214,-454.5),(-208,-458),(-202,-460.5),(-196,-458),(-190,-454.5),(-14,-454),(-8,-457),(0,-460.5),(8,-457),(14,-454),(140,-454),(147,-457.5),(154,-460.5),(161,-457.5),(168,-454),(218,-454)],(-1.6,0,1.6),6)
    if 'DBG' in os.environ:
        xs=np.arange(-692,693,4.);ys=np.arange(-582,-220,4.);XX,YY=np.meshgrid(xs,ys);S,_=bsurf(xs,ys,z(XX,YY),.3)
        for t in (outer,):
            for q in range(len(t)):
                g=np.hypot(*(t[q][-1]-t[(q+1)%len(t)][1]))
                if g>1e-7:print('gap',q,g,t[q],t[(q+1)%len(t)])
        w=solid(S,outer,[],2.4);print('outer only',len(outer),len(w.faces().vals()),w.val().Volume());[print(i,h[0][1].round(1),len(w.faces().vals()),round(w.val().Volume())) for i,h in enumerate(holes) for w in [solid(S,outer,[h],2.4)]];return
    return make('front-panel',z,(-692,692,-582,-224),outer,holes,2.4,cr,cap=int(os.environ.get('CAPF','17000')))


if __name__=='__main__':
    import press
    press.OUT=os.environ.get('OUTF',press.OUT);front_panel()
