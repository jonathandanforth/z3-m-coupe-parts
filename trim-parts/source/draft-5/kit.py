"""Tire repair kit, its base plate and strap. Drawn square to the kit itself: x toward the middle of the car, y rearward, z up,
zero at the top front corner of the big label. place.py puts the whole set into the car."""
from lib import *
from place import KIT,KS
D=95.; Y0,Y1=-40.7,163.2; R_=D/2-.01; ZB=-173.6; YC=(Y0+Y1)/2
SRC='Photos of the owner\'s car, 30 December 2026 (0949 to 0951), four cameras solved together'
POS='From the same cameras and the right taillight; about 2 cm until the cargo cameras are final'
F='LiberationSans-Bold'
def stad(o,z0,z1,fl=0,ax=None):   # rounded oval, grown outward by o
    w=cq.Workplane('XY',origin=(-D/2,YC,z0)).slot2D(Y1-Y0+2*o,D+2*o,90).extrude(z1-z0)
    return w
def ring(o,i,z0,z1): return stad(o,z0,z1).cut(stad(i,z0-1,z1+1))
def P(name,title,color,mat,detail,bmw='71102228703',rep='cargo_tire_kit',sw='tire kit'):
    return part(name,title,'cargo',"one",color,mat,detail,rep,SRC,POS,'',sw,bmw)
def put(w): return cq.Workplane(cq.Compound.makeCompound([s.scale(KS).moved(KIT) for s in w.solids().vals()]))
def win(y0,y1,z0,z1,r=3): # window in front view, swept inward from the front
    return cq.Workplane('YZ',origin=(-60,0,0)).center((y0+y1)/2,(z0+z1)/2).rect(y1-y0,z1-z0).extrude(90).edges('|X').fillet(r)
RT=36.6; ST_=37.9; GX,GY=-54.,115.3; HO=(-50.,0,27.)   # lid: rim and slab height, gauge, hole
def slab(o,z0,z1): return cq.Workplane('XY',origin=(-54.5,61.5,z0)).slot2D(181.+2*o,82.+2*o,90).extrude(z1-z0)
SCR=[(-17.8,-13.8),(140.3,-13.8)]
@P('tire_kit_case','Tire repair kit, case','#1b1b1d','Plastic, fine grain','photo')
def case():
    b=stad(0,ZB,18).faces('<Z').edges().fillet(6)
    b=b.union(stad(.6,4.2,18).edges().chamfer(.4))                      # collar under the lid
    b=b.cut(stad(-2.6,ZB+2.6,19))                                        # hollow, 2.6 mm wall
    # two screw towers and the pockets that show their heads
    for y,sx in SCR:
        b=b.union(cyl((sx,y,-24),(0,0,1),4.6,37).intersect(stad(-.5,-30,14)))
        b=b.union(box(sx,sx+9,y-1.3,y+1.3,-24,11).intersect(stad(-.5,-30,14)))          # rib that ties the tower to the wall
        b=b.cut(box(sx-5,5,y-8,y+10,11.5,19).edges('|X and <Z').fillet(3.5)).cut(cyl((sx,y,-26),(0,0,1),1.5,42))
        b=b.union(box(sx-6.5,sx-5,y-13,y+13,9,18).intersect(stad(-.5,5,19)))
    b=b.cut(box(-2.5,4,48.5,75.4,14.2,19).edges('|X and <Z').chamfer(3))      # finger notch in the middle of the long side
    return put(b)
@P('tire_kit_lid','Tire repair kit, lid','#202022','Plastic, fine grain','photo')
def lid():
    b=stad(.9,18.4,28).faces('>Z').edges().fillet(3.5)                    # low body, open to view at the far side of the front end
    rim=stad(.9,18.4,RT).faces('>Z').edges().fillet(6.5).cut(stad(-9.5,27,45))
    rim=rim.intersect(xy([(-41.5,-20),(-48.5,-47),(30,-47),(30,190),(-51.,190),(-51.,140),(-20,140),(-20,-20)],10,45))   # raised rim: near side and both ends only
    b=b.union(rim)
    sl=slab(0,24,ST_).faces('>Z').edges().fillet(2.2)
    lug=xy([(-79.5,140),(-79.5,156.4),(-76.5,159.6),(-59.,159.6),(-56.8,157.4),(-56.8,140)],20,ST_-.6).faces('>Z').edges().chamfer(.8).intersect(stad(.9,10,45)); b=b.union(sl.union(lug))
    b=b.cut(stad(-1,17,21).cut(stad(-3,16,22)))                          # seat line on the case
    b=b.cut(stad(-3.4,16,25.4)).cut(slab(-2.6,20,ST_-2.6).intersect(stad(-3.4,10,45)))   # hollow
    b=b.cut(cyl((HO[0],HO[1]-46,HO[2]),(.35,1,0),4.2,14))                    # round hole in the front end of the rim
    b=b.cut(cyl((GX,GY,ST_-10.8),(0,0,1),22.6,16))                        # seat of the gauge
    for y in (-30,0,30): b=b.cut(box(-D-3,-D+2.2,YC+y*1.6-9,YC+y*1.6+9,17,22)) # clip windows, far side (not seen, estimated)
    return put(b)
@P('tire_kit_lid_screws','Tire repair kit, two lid screws','#b08a3a','Steel, yellow zinc','photo')
def screws():
    l=[]
    for y,sx in SCR:
        h=cyl((sx,y,11.6),(0,0,1),3.4,3.2).faces('>Z').edges().fillet(1.6)
        h=h.cut(box(sx-.45,sx+.45,y-2.4,y+2.4,13.4,16)).cut(box(sx-2.4,sx+2.4,y-.45,y+.45,13.4,16))
        l.append(h.union(cyl((sx,y,-6),(0,0,1),1.4,18)))
    return put(many(l))
@P('tire_kit_gauge','Tire repair kit, pressure gauge body','#2a2a2c','Plastic','photo')
def gauge():
    c=(GX,GY,ST_-10.6); b=cyl(c,(0,0,1),22.4,12.4).faces('>Z').edges().fillet(1.6)
    return put(b.cut(cyl((c[0],c[1],ST_-1.1),(0,0,1),20.2,5)))
@P('tire_kit_gauge_face','Tire repair kit, gauge face','#e9e6da','Painted metal','photo')
def gface(): return put(cyl((GX,GY,ST_-1.1),(0,0,1),20.1,.5))
def dial(col):
    c=V(GX,GY,ST_-.6); l=[]
    for i in range(0,25):
        a=math.radians(225-i*11.25); big=i%4==0; r0,r1=(14.6,18.2) if big else (16.3,18.2); w=.5 if big else .28
        red=i>=17 or i<2
        if red!=col: continue
        b=box(r0,r1,-w/2,w/2,0,.12).rotate((0,0,0),(0,0,1),math.degrees(a)+90); l.append(b.translate(c.toTuple()))
    if col:
        for a0,a1 in ((225,202),(34,-45)):
            n=14; o=[(13.9*math.cos(math.radians(a0+(a1-a0)*i/n)),13.9*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]; q=[(12.1*math.cos(math.radians(a0+(a1-a0)*i/n)),12.1*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n,-1,-1)]
            l.append(xy(o+q,0,.12).rotate((0,0,0),(0,0,1),90).translate(c.toTuple()))
    else:
        l.append(xy([(-1.1,-6),(1.1,-6),(.9,0),(.25,15.5),(-.25,15.5),(-.9,0)],.7,1.3).rotate((0,0,0),(0,0,1),160).translate(c.toTuple()).union(cyl((c.x,c.y,c.z),(0,0,1),2.6,1.7)))
    return put(many(l))
P('tire_kit_gauge_marks_black','Tire repair kit, gauge scale and needle','#151515','Print and sheet metal','photo; the scale is simplified')(lambda:dial(False))
P('tire_kit_gauge_marks_red','Tire repair kit, red part of the gauge scale','#c8392f','Print','photo; the scale is simplified')(lambda:dial(True))
@P('tire_kit_gauge_glass','Tire repair kit, gauge glass','#dfe7ea','Clear plastic','photo')
def gglass(): return put(cyl((GX,GY,ST_+.7),(0,0,1),20.15,.9).faces('>Z').edges().fillet(.6))
# ---- stickers: thin skins on the case, print as a second skin
LB=(0,120.2,-151.,0)
def skin(o0,o1,w): return stad(o1,-178,4).cut(stad(o0,-179,5)).intersect(w)
@P('tire_kit_label','Tire repair kit, instruction label','#eceae4','Sticker','photo')
def label(): return put(skin(0,.18,win(*LB)))
@P('tire_kit_label_end','Tire repair kit, label on the rear end','#eceae4','Sticker','photo: edge and height seen, text not readable')
def label2():
    w=box(-D+20,-13,YC,Y1+5,-149.5,0).edges('|Y').fillet(3); return put(skin(0,.18,w))
@P('tire_kit_label_small','Tire repair kit, name label','#e6e2cf','Sticker','photo')
def label3(): return put(skin(0,.18,win(-44.,-19.4,-24.4,3)))
# the printed artwork of the labels is left out of this copy
def zskin(w,z0=ST_,z1=ST_+.18): return w.intersect(box(-200,200,-200,400,z0,z1))
CT=(-50.8,10.3); SK=4.3                                                  # middle of the ring; the sticker sits 4.3 degrees out of line in the photo
def stk(o,z0,z1): # bullet shaped sticker on the lid: round at the front end, square with cut corners at the gauge end
    r=34.4-o; c=CT; e=c[1]+69.5-o
    a=cq.Workplane('XY',origin=(c[0],c[1],z0)).circle(r).extrude(z1-z0)
    return a.union(xy([(c[0]-r,c[1]),(c[0]+r,c[1]),(c[0]+r,e-3),(c[0]+r-3,e),(c[0]-r+3,e),(c[0]-r,e-3)],z0,z1))
def skew(w): return w.rotate((CT[0],CT[1],0),(CT[0],CT[1],1),SK)
@P('tire_kit_sticker_50','Tire repair kit, speed sticker on the lid','#e9dfc0','Sticker','photo')
def st50(): return put(skew(stk(0,ST_,ST_+.18)))
# ---- base plate
@P('tire_kit_base','Tire repair kit, base plate','#0e0e10','Plastic, glossy','photo; the cup under the plate is estimated','','trim_tire_kit_holder_cup')
def base():
    zt=-150.3; E=[(75.2,163.5),(63.5,177.5),(51.,188.),(31.,197.3),(2.,201.),(-36.,199.6),(-77.,194.5),(-101.,185.)]   # outline read in four photos, 2 mm
    w=cq.Workplane('XY',origin=(0,0,zt-3)).moveTo(-87,-87).lineTo(76.2,-87.).lineTo(76.2,148.).spline(E,includeCurrent=True).lineTo(-112,100).lineTo(-104,-41).close().extrude(3)
    w=w.edges('|Z').edges(cq.selectors.BoxSelector((70,-90,-999),(80,-80,999))).fillet(4); pl=w.faces('>Z').edges().chamfer(.8)
    lip=box(73.8,76.1,-82,149,zt-4.2,zt-1); pl=pl.union(lip)   # turned-down front edge
    for y in (-75.,22.,101.5,152.): x=76.2-(.5 if y>150 else 0); pl=pl.union(box(x-4,x-.4,y-1.6,y+1.6,zt-5.8,zt-1))   # four small molded feet under the front edge
    pl=pl.rotate((0,58,zt),(1,58,zt),2.2)                                 # the plate follows the floor, which rises toward the rear; the case stands upright in its cup
    cup=stad(5.2,ZB-3.2,zt-2).faces('<Z').edges().chamfer(2.5).cut(stad(2.6,ZB-.4,zt+5))
    pl=pl.cut(stad(2.6,ZB-.4,zt+5)).union(cup).cut(stad(2.6,ZB-.4,zt+5))
    for y in (-70,150): pl=pl.cut(box(-90,-83,y-2,y+26,zt-4,zt+1))    # strap slots, estimated
    return put(pl)
# ---- strap and buckle
ST=(-70.3,-50.5)
@P('tire_kit_strap','Tire repair kit, strap','#1a1a1a','Woven nylon with hook and loop','photo','','trim_tire_kit_holder_strap')
def strap():
    b=ring(1.9,.25,*ST)
    b=b.cut(win(-19.5,-6.8,ST[0]-5,ST[1]+5,1))       # gap bridged by the buckle
    t=ring(3.5,2.0,*ST).intersect(box(-40,30,Y0-20,-19.4,ST[0]-1,ST[1]+1)) # free end, lying double in front
    t=t.union(ring(3.6,.25,*ST).intersect(box(-40,30,-22.,-19.4,-90,-40)))
    u=ring(3.5,2.0,*ST).intersect(box(-20,30,-6.9,12,ST[0]-1,ST[1]+1)).union(ring(3.6,.25,*ST).intersect(box(-20,30,-6.9,-4.3,-90,-40)))
    b=b.union(t).union(u)
    # weave: fine cross ribs on the outside
    return put(b)
@P('tire_kit_strap_buckle','Tire repair kit, buckle of the strap','#111113','Plastic','photo','','trim_tire_kit_holder_strap')
def buckle():
    zc=sum(ST)/2+.3; r=D/2; f=cq.Workplane('YZ',origin=(r+.9,0,0)).center(0,zc).rect(18.8,28.4).extrude(4.4).edges('|X').fillet(4.5)
    f=f.cut(cq.Workplane('YZ',origin=(0,0,0)).center(0,zc).rect(11.4,21.).extrude(99).edges('|X').fillet(1.8)).edges('>X').fillet(1.4)
    f=f.rotate((0,0,0),(0,0,1),-26.).translate((-D/2,Y0+D/2,0))   # lies flat on the rounded front end, 27 degrees round from the long side
    return put(f)
if __name__=='__main__': save(set(sys.argv[1:]) if len(sys.argv)>1 else None)
