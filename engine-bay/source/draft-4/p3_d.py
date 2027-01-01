"""Draft 3, intake manifold and the engine stand-ins under it."""
from sc import *
from preg import *
from ef import *
from p3_a import ebox,sec,ep,top,COIL
Mc='#4b4c50'
CR=dict(zip(COIL,(-4,5,13,15,17,19)))                       # crest of each runner at v 230
def crest(u,v):
    s=np.interp(v,[95,110,125,140,160,185,210,235,260,285,310],[-46,-26,-15,-9,-5,-1,1,-1,-6,-12,-17]);b=np.interp(u,[-304,-213,-122,-31,60,151],[19,17,15,13,5,-4]);k=np.interp(u,[-304,60,151],[1,1,.55]);return b+s*(k if v>150 else 1)
def shell(sh,a,b,u0):
    """tube with an oval section that follows a path in the v-w plane"""
    ws=[];n=len(sh)
    for i,(v,w) in enumerate(sh):
        t=np.array(sh[min(i+1,n-1)],float)-np.array(sh[max(i-1,0)],float);t/=np.linalg.norm(t);N=L*t[0]+U*t[1];q=cq.Workplane(cq.Plane(origin=tuple(EP(u0,v,w)),xDir=tuple(F),normal=tuple(N))).ellipse(np.interp(i/(n-1),*a),np.interp(i/(n-1),*b)).val();ws.append(q)
    return cq.Workplane(obj=cq.Solid.makeLoft(ws,False))
# the head leans 30 degrees, so its intake face does too: flange square to the bores
def FQ(q,h):return 134+.8660254*q-.5*h,-416.7+.5*q+.8660254*h
def path(u,d):return [FQ(119.6,303),FQ(131,305)]+[(v+d,crest(u,v)-h) for v,d,h in((118,2,28),(134,3,26),(155,0,25),(180,0,24.5),(210,0,24.5),(240,0,24.5),(270,0,24.5),(300,0,26),(322,0,30))]
def wpl(u):return float(np.interp(u,[-320,-280,-200,-100,0,60,140,175],[-6,1,4,2,-1,-5,-12,-17]))
SEC=[(296,-14),(305,-3),(318,0),(329,-2.5),(338,-12),(343,-28),(347,-46),(351,-62),(353.5,-76),(351,-91),(342,-106),(326,-116),(306,-116),(292,-104),(288,-60)]
def plen(o,u0,u1,dv=0):
    """plenum chamber, section carried from rear to front"""
    S=np.array(SEC);c=S.mean(0);ws=[]
    from OCP.BRepOffsetAPI import BRepOffsetAPI_ThruSections as T
    q=S+o*(S-c)/np.linalg.norm(S-c,axis=1)[:,None];t=T(True,False,1e-4);us=np.linspace(u0,u1,max(2,int((u1-u0)/55)+1))
    for u in us:
        z=wpl(u);k=np.interp(u,[-320,60,175],[7,7,-1]);p=[V(*map(float,EP(u,v+k*(v>315)+dv,w+z*(1 if w>-60 else .3)))) for v,w in q];t.AddWire(cq.Wire.assembleEdges([cq.Edge.makeSpline(p,periodic=True)]).wrapped)
    t.Build();return cq.Workplane(obj=cq.Shape.cast(t.Shape()))
def endcap(b,u,r):
    """round the front end of the chamber in plan"""
    t=top(-260).polyline([(u-60,240),(u-60,420),(u+30,420),(u+30,240)]).close().extrude(400);p=[(u-62,430),(u-62,364)]+[(u-r*1.15+r*1.15*math.sin(a),361-r+r*math.cos(a)) for a in np.linspace(0,math.pi/2,14)]+[(u,240),(u-62,240)]
    k=top(-261).polyline([tuple(map(float,q)) for q in p[1:]]).close().extrude(402);return b.intersect(fuse(k,ebox(-500,u-61.9,200,460,-261,141)))
RIB=[(u,0) for u in range(-4,151,15)]
@part('intake-manifold','Intake manifold',A2,Mc,'plastic','detailed',SN,note='Top, front and outer side from the scan. The underside and the part behind the throttle are guessed. Longer than the P1S bed, so it prints in pieces.')
def _():
    a=((0,.12,.4,1),(24,25,25,26.5));bb=((0,.3,1),(21,24.5,25));o=[]
    for u in COIL:o.append(shell(path(u,0),a,bb,u))
    b=endcap(plen(0,-322,174),174,46)
    # webs between the runners, each with its slot at the plenum and the square gap at the head
    for u0,u1 in zip(COIL[1:],COIL[:-1]):
        m=(u0+u1)/2;q=[(v,(crest(u0,v)+crest(u1,v))/2-8) for v in(164,180,200,220,240,260,285,312)];f=[(v,w) for v,w in q]+[(v,w-6) for v,w in q[::-1]];w=sec(f,u0+6,u1-6)
        w=cut(w,top(-80).center(m,290).rect(30,13).extrude(160) if 0 else fil(top(-80).center(m,289).rect(29,14).extrude(160),6.5,'|Z'));w=cut(w,fil(top(-80).center(m,159).rect(37,18).extrude(160),4,'|Z'));o.append(w)
    fl=sec([FQ(*p) for p in((119.6,270),(131,270),(132.6,273),(132.6,331),(131,334),(119.6,334))],-329,177);o.append(fl)
    for u in COIL:
        g=np.array(EP(u,105,-24.6));k=unit(np.array(EP(0,96,-82))-np.array(EP(0,105,-26)));o.append(cyl(g+k*36,k,20,10.8))                              # seats of the injectors
    b=fuse(b,*o)
    # ribs on the outer side, leaning forward at the foot as in the scan
    rb=[]
    big_=plen(3.6,-322,174)
    for u in list(range(-6,150,15))+list(range(-300,-205,15)):
        s=cq.Workplane(cq.Plane(origin=tuple(EP(u,400,-60)),xDir=tuple(F),normal=tuple(L))).polyline([(-1.9,40),(1.9,40),(6.5,-38),(2.5,-38)]).close().extrude(-68);rb.append(s.intersect(big_))
    b=fuse(b,*rb)
    # seam line around the chamber and the lip above the ribs
    b=fuse(b,plen(2.2,-318,126).intersect(sec([(330,-22),(420,-34),(420,-28),(330,-15)],-322,126)))
    # hollow: runners and chamber
    h=[shell(path(u,0),((0,.12,.4,1),(20,21,21,22)),((0,.3,1),(17,20.5,21)),u) for u in COIL];b=cut(b,endcap(plen(-4,-318,170),170,42),*h,*[cyl(EP(u,*FQ(112,303)),L*.8660254+U*.5,14,18) for u in COIL],*[cyl(np.array(EP(u,105,-24.6)),unit(np.array(EP(0,96,-82))-np.array(EP(0,105,-26))),58,7.4) for u in COIL]);return big(b)
@part('manifold-nuts','Nuts of the intake manifold',A2,'#c9c7bd','plated steel','approximate','hidden in the scan; usual places on the flange',note='Ten pieces in one file.')
def _():
    Q=L*.8660254+U*.5;o=[]
    for a,b in zip(COIL[1:],COIL[:-1]):
        for h in(282,325):p=np.array(EP((a+b)/2,*FQ(132.7,h)));o.append(fuse(hexb(p,Q,11,7.5,fl=17,flh=1.8),cyl(p-Q*22,Q,34,3.3)))
    return compound(o)
@part('cylinder-head','Cylinder head',A4,'#6c6f74','cast aluminum','approximate','hidden in the scan; outline from the valve cover above it')
def _():
    b=sec([(56,-37),(84,-52),(84,-152),(-108,-152),(-108,-108),(-44,-62)],-317,196);return cut(b,*[cyl(EP(u,85,-82),-L,30,18) for u in COIL])
