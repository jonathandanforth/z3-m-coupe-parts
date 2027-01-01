"""Draft 4, older parts redrawn: shapes that came out ragged or jagged from the scan, drawn again as the plain moldings and pressings they are."""
from p3_zg import *
from p3_r import YE,ZN
import os
def half(p,n,s=600):
    """solid half space behind the plane through p with outward normal n"""
    n=unit(np.array(n,float));a,b,_=frame(n,(1,0,0) if abs(n[0])<.9 else (0,1,0));return cq.Workplane(cq.Plane(origin=P3(p),xDir=P3(a),normal=P3(-n))).rect(s,s).extrude(s)
def hull(pl,off=0,s=700):
    r=None;c=np.mean([p for p,n in pl[:4]],0)
    for p,n in pl:
        n=unit(np.array(n,float));p=np.array(p,float);h=half(c-n*((c-p)@n)-n*off,n,s);r=h if r is None else r.intersect(h)
    return r
V3=lambda x,y,z:np.array((x,y,z),float)
def onpl(p,n,x,z):
    """point with this x and z on the plane"""
    n=np.array(n,float);p=np.array(p,float);return np.array((x,(n@p-n[0]*x-n[2]*z)/n[1],z))
# ---------------------------------------------------------------- air duct behind the left headlight
NA=np.array((-.40,.75,.53));PA=np.array((393.,-366.1,581.6));NB=np.array((-.2,.7,.68));PB=np.array((464.6,-348.9,599.1));DT=np.array((460.12,-301.5,554.6));DA=unit((-.0572,.8929,.4467))
@part('air-duct','Air duct and splash panel behind the left headlight',A2,'#4a4b4d','plastic','detailed',SN+', funnel tip by calipers',pr=True,note='Its front half is hidden behind the headlight and guessed.')
def _():
    top,bot,L,Rr,F=628,466,357,513,-404
    PL=[(PA,NA),(PB,NB),((359,-379,540),(-.92,.36,.1)),((440,-334,545),(-.10,1,.16)),((Rr,0,0),(1,0,0)),((0,0,top),(0,0,1)),((0,-360,bot),(0,.12,-1))]
    o=hull(PL).intersect(box(300,560,F,-200,450,700));i=hull(PL,2.6).intersect(box(300,560,F-9,-200,450,700))
    try:o=o.edges(cq.selectors.BoxSelector((300,F+3,450),(560,-200,700))).fillet(6)
    except Exception as e:print('outer fillet',str(e)[:60]);o=o.edges('|Y').fillet(4)
    try:i=i.edges(cq.selectors.BoxSelector((300,F-5,450),(560,-200,700))).fillet(3.5)
    except Exception as e:print('inner fillet',str(e)[:60])
    fun=rev(DT-DA*52,DA,[(0,-12),(49.5,-12),(47.6,1.4),(44.6,8),(42.2,16),(40.6,24),(38.7,48.6),(39.4,49.6),(39.4,51.2),(38.4,52),(0,52)]);bore=rev(DT-DA*52,DA,[(0,-40),(46.8,-40),(46.8,-12),(45,1),(42.1,8),(39.8,16),(38.2,24),(36.4,48),(36.4,60),(0,60)])
    sh=cut(fuse(o,fun.intersect(half((450,F+30,560),(0,-1,0)))),i,bore)
    ad=[];cu=[]
    # blind cover of the middle face: dished disc with a ring and six ribs
    n=unit(NB);c=PB.copy();fb=VF(c,n,(1,0,0));ad.append(rev(c,n,[(0,-1),(15,-1),(15,0),(13.6,1.6),(12.4,1.6),(11.8,.5),(4.2,.5),(3.6,2),(0,2.2)]))
    for a in range(6):ad.append(lb(8.6,1.4,1.6,(0,0,0)).translate((7.8,0,.8)).rotate((0,0,0),(0,0,1),a*60).val().transformShape(fb.pl.rG.multiply(cq.Matrix()) ) if 0 else fb.poly([(math.cos(math.radians(a*60))*r-math.sin(math.radians(a*60))*w,math.sin(math.radians(a*60))*r+math.cos(math.radians(a*60))*w) for r,w in((3.4,-.7),(12.4,-.7),(12.4,.7),(3.4,.7))],-.5,1.5))
    # inner face: raised rib with the latch window, long oval seat with the boot of the lamp cable, fold beside the middle face
    n=unit(NA);u=unit(onpl(PA,NA,378,593)-onpl(PA,NA,409,570));fa=VF(PA,n,u);loc=lambda q:tuple(fa.pl.toLocalCoords(cq.Vector(*map(float,q))).toTuple()[:2])
    ov=lambda l,w,z0,z1:cq.Workplane(cq.Plane(origin=P3(PA+n*z0),xDir=P3(u),normal=P3(n))).slot2D(l,w).extrude(z1-z0)
    ad.append(fil(cut(ov(47,29,-1,4.2),ov(37,19,-2,9)),1.2,None) if 0 else cut(ov(47,29,-1,4.2),ov(38,20,-2,9)));ad.append(ov(39,21,-1.5,-.4))
    ad.append(rev(PA+u*2,unit(n+u*.25),[(0,-2),(8,-2),(8,2),(6.2,4),(5.6,8),(4.6,13),(4.2,17),(0,17)]));cu.append(cyl(PA+u*2-n*8,unit(n+u*.25),60,2.5))
    a,b=loc(onpl(PA,NA,434,612)),loc(onpl(PA,NA,366,612));a,b=np.array(a),np.array(b);d=(b-a)/np.linalg.norm(b-a);m=np.array((-d[1],d[0]));Lr=np.linalg.norm(b-a)
    seg=lambda s,e,w0,w1:[tuple(a+d*s+m*w0),tuple(a+d*e+m*w0),tuple(a+d*e+m*w1),tuple(a+d*s+m*w1)]
    ad.append(fa.poly(seg(2,Lr-4,-1.3,1.3),-1,2.2));w=seg(Lr*.52,Lr*.52+17,-9.5,-1.3) if (a+m*-5)@np.array(loc(onpl(PA,NA,400,590)))>(a+m*5)@np.array(loc(onpl(PA,NA,400,590))) else seg(Lr*.52,Lr*.52+17,1.3,9.5)
    cu.append(fa.poly(w,-9,9,1));wc=np.mean(w,0);hk=[tuple(wc+(np.array(p)-wc)*1.0) for p in w]
    ad.append(fa.poly([tuple(a+d*(Lr*.52-3)-m*1.6),tuple(a+d*(Lr*.52+20)-m*1.6),tuple(a+d*(Lr*.52+20)+m*1.6),tuple(a+d*(Lr*.52-3)+m*1.6)],-1,4.4))
    # fold line: a small step along the edge between the two faces
    e0,e1=onpl(PA,NA,437,606),onpl(PA,NA,419,578);e0,e1=np.array(loc(e0)),np.array(loc(e1));dd=(e1-e0)/np.linalg.norm(e1-e0);mm=np.array((-dd[1],dd[0]));ad.append(fa.poly([tuple(e0+mm*-1.2),tuple(e1+mm*-1.2),tuple(e1+mm*1.2),tuple(e0+mm*1.2)],-1,1.7))
    # screw tab on the upper edge, with its Torx screw
    tb=box(434,464,-392,-388.6,618,652).edges('|Y and >Z').fillet(8);c=V3(449,-388.6,637);s=rev(c,(0,1,0),[(0,-1),(10.6,-1),(10.6,1.2),(9.4,1.8),(8.6,.9),(6.8,.9),(6.4,2.8),(4.6,4.4),(0,4.8)]);tx=cyl(c+V3(0,2.2,0),(0,1,0),4,1.9)
    for k in range(6):tx=fuse(tx,cyl(c+V3(2*math.cos(k*math.pi/3),2.2,2*math.sin(k*math.pi/3)),(0,1,0),4,.75))
    ad+=[tb,cut(s,tx)]+[box(x-1.2,x+1.2,-389,-378,617,630) for x in(437,461)]
    # outer panel with its shelf and grommet, joined to the side of the duct
    w=box(Rr-2.6,604,-316,-312.8,548,622).edges('|Y').fillet(1);w=w.intersect(cq.Workplane('XZ',origin=(0,-300,0)).polyline([(Rr-3,622),(604,622),(596,594),(562,568),(526,548),(Rr-3,548)]).close().extrude(40));ad.append(w)
    ad.append(box(Rr-2.6,602,-345,-312.8,618.8,622));ad.append(box(Rr-2.6,Rr,-350,-312.8,548,622))
    g=V3(537,-313,586);ad.append(rev(g,(0,1,0),[(9.5,-1),(17,-1),(17,3),(15.4,4.4),(12.4,4.4),(11.6,2.4),(9.5,2.4)]));cu.append(cyl(g-V3(0,9,0),(0,1,0),20,9.5))
    r=fuse(sh,*ad);return big(cut(r,bore.intersect(half((450,F+30,560),(0,-1,0))),*cu))
# ---------------------------------------------------------------- diagnostic socket behind the right strut tower
DS=np.array((-405.2,178.,0.));DW=1.6
def ring(P,z,r):
    return cq.Workplane('XY',origin=(0,0,z)).polyline([tuple(p) for p in P]).close()
def hopper(off=0,z0=640,zt=718):
    """tapered housing: small under the round socket, wider at the wires; offset inward for the inside"""
    T=[(-375,205),(-375,164),(-399,146),(-431,150),(-436,205)];M=[(-365,206),(-365,136),(-391,105),(-431,110),(-438,206)]
    def sh(P):
        q=cq.Workplane('XY').polyline(P).close().offset2D(-off,'intersection').vertices().vals() if off else None
        return [v.toTuple()[:2] for v in q] if q else P
    def w(P,z):return cq.Wire.makePolygon([V(x,y,z) for x,y in P],close=True)
    a,m=sh(T),sh(M);up=cq.Workplane(obj=cq.Solid.makeLoft([w(m,674),w(a,zt)],True));lo=cq.Workplane('XY',origin=(0,0,z0)).polyline(m).close().extrude(674-z0);return up,lo
@part('diagnostic-connector','Round diagnostic connector',A6,'#2f3033','plastic','detailed',SN,note='The round socket under a screw cap. Its lower half is hidden and guessed.',pr=True)
def _():
    a,b=hopper(0,644);o=fuse(a,b);o=fil(o,4,cq.selectors.BoxSelector((-450,90,650),(-350,215,716)));a,b=hopper(2.4,640,714);i=fuse(a,b);o=cut(o,i)
    c=DS;o=fuse(o,rev(c+V3(0,0,712),(0,0,1),[(24,0),(31,0),(35,4),(35,8),(31.4,9.4),(31.4,11),(30.4,11.6),(31.4,12.4),(30.4,14),(31.4,14.8),(30.4,16.4),(31.4,17.2),(30.4,18.6),(30.4,22),(28.2,22),(28.2,9),(26,9),(26,3),(24,3)]),
        rev(c+V3(0,0,714),(0,0,1),[(0,0),(26.4,0),(26.4,2.6),(25.4,2.6),(25.4,14),(23.8,14),(23.8,16.4),(0,16.4)]))
    cu=[cyl(c+V3(12*math.cos(t),12*math.sin(t),718),(0,0,1),20,1.6) for t in np.radians(np.arange(8)*45)]+[cyl(c+V3(19.4*math.cos(t),19.4*math.sin(t),718),(0,0,1),20,1.6) for t in np.radians(np.arange(12)*30+15)]
    cu.append(box(c[0]-2,c[0]+2,c[1]+21,c[1]+25,719,740))
    # stiffening ribs on the engine side, foot lugs, spigot for the ribbed wire hose
    ad=[box(-366,-362.6,y-1,y+1,648,672) for y in(152,172,192)]+[cut(box(-452,-436,y-9,y+9,646,650).edges('|Z and <X').fillet(6),cyl((-444,y,640),(0,0,1),20,3.2)) for y in(128,190)]
    return big(cut(fuse(o,*ad),*cu))
@part('tower-bracket-right','Slotted bracket behind the right strut tower',A1,YE,'sheet steel','detailed',SN,note='Its foot is hidden.')
def _():
    a,b=np.array((-455.,125,741.)),np.array((-400.,105,713.));u=unit(b-a);v=unit(np.array((.30,.95,.12)));n=np.cross(u,v);n=n if n[2]>0 else -n;v=np.cross(n,u);c=(a+b)/2;f=VF(c,n,u);s=1 if f.v[1]>0 else -1;L=31
    b=f.poly([(-L,-12*s),(L,-12*s),(L,12*s),(-L,12*s)][::s],-2,0,4);b=fuse(b,f.poly([(-L+1,10*s),(L-30,10*s),(L-30,12*s),(-L+1,12*s)][::s],-15,-.6))
    for x,w in((-19,8),(1,11),(19,6)):b=cut(b,f.poly([(x-w/2,-6.5),(x+w/2,-6.5),(x+w/2,5),(x-w/2,5)],-9,3,1.2))
    return big(b)
# ---------------------------------------------------------------- adjustable strut tops, read from the sharp scan of the right one; they lie in the plane of the tower's top
TC=np.array((489.3,56.4,766.));TN=unit(np.array((-.295,.166,1.)));FT=VF(TC,TN,(1,0,.295));A0=4.7;PURE=lambda z0,z1,r:FT.cyl(0,0,z0,z1,r)
AN='#66769b';BD='#39363a'
def slot(a,b0,b1,w,z0,z1):
    L=abs(b1-b0)+w;c=FT.P(a,(b0+b1)/2,z0);return cq.Workplane(cq.Plane(origin=P3(c),xDir=P3(FT.v),normal=P3(FT.n))).slot2D(L,w).extrude(z1-z0)
STUD=[(0,-57.8),(-53.5,28.8),(49.1,30.7)]
@part('camber-plate','Base plate of the adjustable strut top',A1,BD,'aluminum','detailed',SN,side='left',note='Fitted to this car, not stock. The part under the tower sheet is hidden and guessed. Right side mirrored.')
def _():
    b=PURE(-17,-9.4,42.4);b=fuse(b,cut(PURE(-17,-3.6,42.4),PURE(-9.6,0,40.6)))
    from scipy.spatial import ConvexHull
    q=np.array([(x+10.5*math.cos(t),y+10.5*math.sin(t)) for x,y in STUD for t in np.linspace(0,2*math.pi,49)[:-1]]+[(47*math.cos(t),47*math.sin(t)) for t in np.linspace(0,2*math.pi,97)[:-1]]);fl=FT.poly([tuple(p) for p in q[ConvexHull(q).vertices]],-10.4,-4.4)
    fl=cut(fl,PURE(-12,0,42.2),*[FT.cyl(x,y,-12,0,4.2) for x,y in STUD]);b=fuse(b,fl)
    cu=[slot(A0+s*26.8,-27,24,8.6,-20,0) for s in(1,-1)]+[slot(A0+s*26.8,-23,8,14.4,-13.4,-9) for s in(1,-1)]+[slot(A0,-9,19,33,-20,0)]
    cu+=[slot(A0+s*k,-60,60,.9,-10.4,0) for s in(1,-1) for k in(33.2,35.6,38,40.4)]
    return big(cut(b,*cu))
def slider(R=0):
    disc=PURE(-9.4,-3.4,40.2);t=FT.poly([(A0-21,-60),(A0+21,-60),(A0+21,60),(A0-21,60)],-9.4,-3.4);e=FT.poly([(A0-33.5,8.4),(A0+33.5,8.4),(A0+33.5,60),(A0-33.5,60)],-9.4,-3.4,0);b=fuse(t.intersect(disc),e.intersect(disc))
    try:b=b.edges(cq.selectors.ParallelDirSelector(cq.Vector(*P3(TN)),.02)).fillet(1.6)
    except Exception as x:print('slider corners stay sharp')
    b=cut(b,slot(A0,-5.6,18.2,31,-12,0));b=cut(b,*[FT.cyl(A0+s*26.8,4.7,-12,0,7.3) for s in(1,-1)],*[slot(A0+s*23.2,22.6,25.4,8.4,-12,0) for s in(1,-1)])
    return big(cut(b,*letters(-4.1,0,R)))
mir=lambda w:w.mirror('YZ')
@part('camber-slider','Sliding plate of the strut top, left',A1,AN,'anodized aluminum','detailed',SN,note='Fitted to this car, not stock.')
def _():return slider()
@part('camber-slider-right','Sliding plate of the strut top, right',A1,AN,'anodized aluminum','detailed',SN,note='Fitted to this car, not stock. Mirror image of the left one, with its lettering the right way round.')
def _():return mir(slider(1))
NUM=(('+0.6',-14.2,-28.6),('CL',-4.6,-30.6),('-1.0',5.2,-30.4),('-2.0',14.8,-28))
def letters(z0,z1,R=0):
    o=[]
    for s,a,b in NUM:
        w=cq.Workplane(cq.Plane(origin=P3(FT.P(A0+a,b,z0)),xDir=P3(FT.v),normal=P3(FT.n))).text(s,5,z1-z0,font='DejaVu Sans Condensed',kind='bold',halign='center',valign='center',combine=False);w=w.mirror(cq.Workplane(cq.Plane(origin=P3(FT.P(A0+a,b,z0)),xDir=P3(FT.v),normal=P3(FT.u))).plane.zDir,P3(FT.P(A0+a,b,z0))) if R else w;o+=[cq.Workplane(obj=q) for q in w.solids().vals()]
    return o+[slot(A0+a,-23.2,-21.4,.8,z0,z1) for a in np.linspace(-14.2,14.8,7)]
@part('camber-lettering','Filled lettering of the strut top, left',A1,'#e6e7e8','paint','detailed',SN+' and a photo of the left one',pr=True,note='Fitted to this car, not stock. Loose letters that drop into the plate; the numbers are read from the photo.')
def _():return compound([big(q) for q in letters(-4.0,-3.3)])
@part('camber-lettering-right','Filled lettering of the strut top, right',A1,'#e6e7e8','paint','detailed',SN+' and a photo of the left one',pr=True,note='Fitted to this car, not stock. Loose letters that drop into the plate.')
def _():return mir(compound([big(q) for q in letters(-4.0,-3.3,1)]))
@part('camber-screws','Socket screws of the strut top (4)',A1,'#c9a55a','zinc plated steel','detailed',SN,side='left',note='Fitted to this car, not stock. The front pair sits deeper and is partly hidden.')
def _():
    o=[]
    for a in(-26.8,26.8):
        for b,z in((4.7,-13.3),(-19.5,-13.3)):
            p=FT.P(A0+a,b,z);w=rev(p,TN,[(0,-11),(3.4,-11),(3.9,-10.4),(3.9,0),(6.3,0),(6.7,.4),(6.7,3.6),(5.6,5),(3.6,5.6),(0,5.6)]);o.append(big(cut(w,hexa(FT.P(A0+a,b,z+2.4),TN,5,9))))
    return compound(o)
@part('strut-collar','Rolled edge of the strut tower opening',A1,YE,'sheet steel','detailed',SN,side='left',note='Welded to the tower in the car; separate here so the tower stays one clean sheet.')
def _():return rev(TC,TN,[(42.9,-3.2),(41.7,-3.2),(41.7,-.2),(42.5,1.),(44,1.4),(46.2,1.2),(46.2,.3),(43.6,.3),(42.9,-.6)])
def shaft(n):
    """the shock shaft stands upright; its parts keep their shape and move 2 mm forward with the slot"""
    return cq.importers.importStep(os.path.dirname(os.path.abspath(__file__))+f'/base/{n}.step').translate((0,-2.,0))
NC='Fitted to this car, not stock.'
@part('strut-bearing','Bearing and stepped sleeve on the shock shaft',A1,'#9a9da0','steel','detailed',SN,side='left',note=NC)
def _():return shaft('strut-bearing')
@part('strut-shaft','Shock shaft',A1,'#4a4c4f','steel','detailed',SN,side='left',note=NC+' With the adjuster pin on top.')
def _():return shaft('strut-shaft')
@part('strut-shaft-nut','Lock nut on the shock shaft',A1,ZN,'zinc plated steel','detailed',SN,side='left',note=NC)
def _():return shaft('strut-shaft-nut')
