"""Storage and cup holder insert of the center console, draft 13: storage box, two cup holders and coin dish are ONE molded piece in the owner's car.
Measured from five of the owner's photos at once (camera of each photo solved together with the caliper sizes of the lid and hinge rod, see ba3.py, unp.py, opn.py): about 1 to 1.5 mm.
Own axes: x to the rear, y to the passenger side, z up; the rim's top is z = -0.5. Not seen: underside, box walls below the carpet, driver's end of the coin dish's outside, the fastenings under the carpet."""
from ccad import *
from surfmesh import fmesh
TH=math.atan(.0393); IFP=Plane(origin=(-43.9,1590.8,500.2),x_dir=(.0045,math.cos(TH),math.sin(TH)),z_dir=(0,-math.sin(TH),math.cos(TH))); IF=IFP.location
UP=(Align.CENTER,Align.CENTER,Align.MIN)
cy=lambda r,z0,z1,x=0,y=0:Pos(x,y,z0)*Cylinder(r,z1-z0,align=UP)
co=lambda r0,r1,z0,z1,x=0,y=0:Pos(x,y,z0)*Cone(r0,r1,z1-z0,align=UP)
rodc=lambda r,x0,x1,y,z:Solid.make_cylinder(r,x1-x0,Plane(origin=(x0,y,z),z_dir=(1,0,0)))
XF,XR,XC,XD0,XD1=-114.,284.2,239.4,249.1,274.2; YP,YD,YE=42.1,-42.1,-136.            # front, rear, crease beside the handbrake, coin dish; passenger side, driver side, driver's end
CUPS=[(159.6,-1.3),(242.7,-1.3)]; RC,DC=35.5,32.; EAR=(276.3,11.5)
def rel(v): return IF.inverse()*v if False else v
def outline(g,z):           # outer plan at height z: g = inward offset; the side toward the handbrake leans out going down
    k=-z/40.; a,b,c=3.4*k,12.7*k,0.
    return [(XF+g,YP-g),(XF+g,YD-a+g),(XC-b+g,YD-a+g),(XC-b+g,YE+g),(XR-g,YE+g),(XR-g,YP-g)],[9-min(g,6),9-min(g,6),27.+g,5-min(g,4),5-min(g,4),5-min(g,4)]
def body(g,z0,z1): p,r=outline(g,z0); q,s=outline(g,z1); return taper(p,r,z0,q,s,z1)
DECKP=Path([(1426,476.6),(1865.3,472.8),(1963.8,472.8+math.tan(math.radians(32.18))*98.5)],[26])      # top of the console, as in console13.py
def below(g0,g1):        # everything lower than the console's top plus a gap (g0 at the front, g1 at the back), in the insert's axes
    P=[(y,DECKP.z(y)+g0+(g1-g0)*(y-1476)/400) for y in (1430,1600,1750,1848,1855,1860,1865,1870,1875,1880,1890,1905)]; return IF.inverse()*Solid.extrude(Face(Wire.make_polygon([Vector(-200,y,z) for y,z in P]+[Vector(-200,1905,300),Vector(-200,1430,300)],close=True)),Vector(400,0,0))
# the long tray of the console shell (same lines as in console13.py)
TRK=.0068; ROT=Location((0,1660,0),(0,0,-math.degrees(TRK)))*Location((0,-1660,0)); TX0,TX1,TY0,TY1=-74.1,-10.7,1477.,1849.
def drafted(x0,x1,y0,y1,z0,z1,r,d=.035,dr=.17):
    zt=475-z0; q=lambda z:(z-475)*d; a=q(z0); b=q(z1); e=lambda z:(z-475)*dr; return taper(rect(x0-a,x1+a,y0-a,y1+e(z0)),[r]*4,z0,rect(x0-b,x1+b,y0-b,y1+e(z1)),[r]*4,z1)
def tray(o):
    a=drafted(TX0-o,TX1+o,1497-o,TY1+o,421.5-o,500,6+o); b=taper(rect(TX0+1.9-o,TX1-1.9+o,1497-o,1598+o),[6+o]*4,417-o,rect(TX0+1.6-o,TX1-1.6+o,1497-o,1602+o),[6+o]*4,430); c=drafted(TX0-o,TX1+o,TY0-o,1580,431-o,500,6+o,dr=.0)
    return ROT*one(a+b+c)
def xcut(P,y0=-60,y1=60): return Solid.extrude(Face(Wire.make_polygon([Vector(x,y0,z) for x,z in P],close=True)),Vector(0,y1-y0,0))
def rbx(x0,x1,y0,y1,z0,z1,r): return rz(rect(x0,x1,y0,y1),r,z0,z1)
def above(P):     # everything above a chain of floor points (Y,Z) in the car
    return IF.inverse()*Solid.extrude(Face(Wire.make_polygon([Vector(-200,y,z) for y,z in P]+[Vector(-200,P[-1][0],700),Vector(-200,P[0][0],700)],close=True)),Vector(400,0,0))
def walls(t,z1=0.,z0=-95.):    # four flat walls, slightly open toward the top; t = wall thickness outside the measured inside
    k=lambda z:-(z+.5)/71.5; q=lambda z:rect(-108.1-t+.8*k(z),111.7+t-8.7*k(z),-31.9-t+2.9*k(z),30.3+t-3.9*k(z)); return taper(q(z0),[5+t]*4,z0,q(z1),[5+t]*4,z1)
FL_I=[(1440,433.5),(1504.2,433.5),(1504.2,424.2),(1760,424.2)]; FL_O=[(1440,431.5),(1502.6,431.5),(1502.6,422.),(1760,422.)]
DCUP=lambda x:500.2+x*math.sin(TH)-476.9       # cup depth below the rim: the bottom lies just above the console
def storage():
    w=walls(1.4,-1.2); u=one(w&above([(1440,431.5),(1760,431.5)])); d=one(w&above([(1440,422.),(1760,422.)])); d=one(d&one(IF.inverse()*rz(rect(-90,0,1502.6,1760),[7,7,0,0],400,440)))
    return one(u+d),one(walls(0.,2.)&above(FL_I))
def post(x0,x1):       # hinge post on the passenger side: profile in y,z
    q=[(27.8,-3.5),(42.1,-3.5),(41.6,13.),(33.4,16.2),(27.8,11.)]; w=rwire(q,[0,0,3.2,5.,1.],lambda y,z:(x0,y,z)); b=Solid.extrude(Face(w),Vector(x1-x0,0,0)); return one(b&xcut([(-112.6,-5),(-112.6,1.),(-106.2,14.),(-104,17),(-90,17),(-90,-5)])) if x0<0 else b
def latch(x0,x1,y0=-38.9,y1=-35.1): return rbx(x0,x1,y0,y1,-20,5,.5)
def insert():
    O=body(0,-40.,-.5); O=fil(O,[e for e in O.edges() if abs(e.center().Z+.5)<.01],2.6); say('outside',O.is_valid,round(O.volume/1e3,1))
    S=one(O-body(2.5,-45.,-3.)); S=one(S-below(3.8,2.4)); say('skirt',S.is_valid,round(S.volume/1e3,1))                              # top plate and skirt 2.5 mm
    st=one(body(1.4,-40.,-3.5)-body(2.9,-45.,-3.)); st=one(st-below(.15,.15)); st=one(st-[bx(XF-5,XF+12,YP-6.5,YP+5,-60,0),bx(XF-5,XF+12,YD-8,YD+5,-60,0)]); S=one(S+st); say('lower edge',S.is_valid,round(S.volume/1e3,1))
    o,i=storage(); i=fil(i,[e for e in i.edges() if e.center().Z<-60 and e.length>20],2.5); say('box',o.is_valid,i.is_valid,round(o.volume/1e3),round(i.volume/1e3))
    S=one(S+o); S=one(S+[IF.inverse()*bx(-43.4,-31.8,y-7.,y+7.,417.3,423.5) for y in(1511-.9,1577.6-2.6)]); say('with box',S.is_valid,round(S.volume/1e3,1))
    # cup holders: the bottom ends above the top of the console
    for x,y in CUPS: S=one(S+co(RC-DCUP(x)*.07+2.,RC+2.,-DCUP(x)-2.2,-2.,x,y))
    # coin dish
    D=taper([(XD0+.4,-62.5),(XD0+.4,-123.2),(270.,-123.2),(270.,-62.5)],[6,6,6,6],-20.5,[(XD0,-50.8),(XD0,-123.7),(XD1,-123.7),(XD1,-50.8)],[7]*4,-.5); DO=taper([(XD0-1.8,-60.),(XD0-1.8,-125.4),(272.2,-125.4),(272.2,-60.)],[8]*4,-22.7,[(XD0-2.2,-48.3),(XD0-2.2,-126),(XD1+2.2,-126),(XD1+2.2,-48.3)],[9]*4,-1.5); S=one(S+DO)
    DU=taper([(XD0+.4,-62.5),(XD0+.4,-123.2),(270.,-123.2),(270.,-62.5)],[6]*4,-20.5,[(XD0-.02,-50.3),(XD0-.02,-123.75),(XD1+.2,-123.75),(XD1+.2,-50.3)],[7]*4,.5)
    say('cups and dish',S.is_valid,round(S.volume/1e3,1))
    CU=[one(co(RC-DCUP(x)*.07,RC+.05,-DCUP(x),.3,x,y)) for x,y in CUPS]; CU=[fil(c,[e for e in c.edges() if e.center().Z<-20],1.2) for c in CU]
    S=one(S-CU-[i,DU]); say('hollow',S.is_valid,round(S.volume/1e3,1))
    rims=[e for e in S.edges() if abs(e.center().Z+.5)<.02 and (any(abs(math.hypot(e.center().X-x,e.center().Y-y)-RC)<1 and e.length>100 for x,y in CUPS) or (XD0-2<e.center().X<XD1+2 and -127<e.center().Y<-48) or (-109<e.center().X<113 and -33<e.center().Y<31.5))]; 
    for k in range(3):
        g=[[e for e in rims if abs(math.hypot(e.center().X-CUPS[j][0],e.center().Y-CUPS[j][1])-RC)<1 and e.length>100] for j in(0,1)]+[[e for e in rims if e.center().X>XD0-2],[e for e in rims if e.center().X<114]]
    for n_,g_ in enumerate(g):
        ok=0
        for r_ in(1.8,1.2,.7):
            try:
                es=[e for e in S.edges() if any((e.center()-h.center()).length<.02 and abs(e.length-h.length)<.05 for h in g_)]; t=S.fillet(r_,es)
                if t.is_valid: S=one(t); ok=r_; break
            except Exception: pass
        say('rim',n_,len(g_),ok)
    # posts with the pilasters that run down the wall behind them
    S=one(S+[post(-112.6,-96.7),post(93.8,112.9)]); pil=[]
    for x0,x1,xi in((-112.,-96.7,-107.),(93.8,112.,110.)):
        q=Solid.extrude(Face(Wire.make_polygon([Vector(x0,31.5,-3),Vector(x0,27.8,-3),Vector(x0,23.6,-90),Vector(x0,31.5,-90)],close=True)),Vector(x1-x0,0,0)); pil.append(one(q))
    S=one(S+[one(p&o) for p in pil]); say('posts',S.is_valid,round(S.volume/1e3,1))
    S=one(S+one(cy(9.6,-45.,-21.,256.5,-86.8)-below(.15,.15)))
    # hinge ears of the cup lid
    for s in(-1,1):
        y0,y1=sorted((s*30.3,s*42.1)); e=Solid.extrude(Face(Wire([Edge.make_line(Vector(EAR[0]-6.5,y0,-2.5),Vector(EAR[0]-6.5,y0,EAR[1])),Edge.make_three_point_arc(Vector(EAR[0]-6.5,y0,EAR[1]),Vector(EAR[0],y0,EAR[1]+6.5),Vector(EAR[0]+6.5,y0,EAR[1])),Edge.make_line(Vector(EAR[0]+6.5,y0,EAR[1]),Vector(EAR[0]+6.5,y0,-2.5)),Edge.make_line(Vector(EAR[0]+6.5,y0,-2.5),Vector(EAR[0]-6.5,y0,-2.5))])),Vector(0,y1-y0,0)); S=one(S+e)
    # small upright tab beside the front bumper of the cup lid
    S=one(S+bx(119.1,121.7,-39.3,-35.3,-1.5,7.1))
    H=[latch(-10.3,4.7),latch(192.9,208.1),cy(7.75,-33.,-10,256.5,-86.8),cy(3.6,-50,-30,256.5,-86.8),rodc(1.6,-130,130,34.5,9.5)&bx(-108,109,20,50,-5,30),Solid.make_cylinder(1.6,120,Plane(origin=(EAR[0],-60,EAR[1]),z_dir=(0,1,0)))]
    H+=[cy(2.6,-22,4,x,-36.5) for x in(-77.8,88.)]+[cy(2.6,-22,4,127.4,-37.)]
    # two screws through the floor into the square tabs of the console's tray (place from the tray, heads under the carpet)
    for X,Y in((-39,1511),(-39,1577.6)): H.append(IF.inverse()*cyl((X,Y,405),(0,0,1),2.6,40))
    H.append(IF.inverse()*cyl((-42.9,1626.5,405),(0,0,1),7.2,23.5))       # round opening over the head of the strap's screw, hidden below the fleece: assumed, the head stands 3 mm above the insert's underside
    S=one(S-H); S=one(S-IF.inverse()*import_step('work/w/c13/out/console_shell.step').solids()[0]); say('holes',S.is_valid,round(S.volume/1e3,1),len(S.faces())); return S
P=[]
def out(n,parts):
    L=[]
    for q in parts:
        q=IF*q; L+=[t for t in(q.solids() if not isinstance(q,Solid) else [q])]
    c=L[0] if len(L)==1 else Compound(children=L); export_step(c,f'work/w/c13/out/{n}.step'); fmesh(c,.04,.2).export(f'work/w/c13/out/{n}.stl'); say(n,all(t.is_valid for t in L),len(L),'solids',round(sum(t.volume for t in L)/1e3,2),'cm3')
if __name__=='__main__':
    import sys
    w=sys.argv[1:] or ['insert']
    if 'insert' in w: out('console_insert',[insert()])
