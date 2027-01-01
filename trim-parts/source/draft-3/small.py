"""Clips, rivets, caps, ignition key, speaker rings and accessories."""
from lib import *
import trimesh,numpy as np
G='m-coupe-master/gaps-2026-12-28/stl/'; AC='accessories'
def spots(n): return [c.bounds for c in trimesh.load(G+f'f_{n}.stl').split(only_watertight=False)]
# every fastener is drawn with z = 0 at the panel's outer face, head above, shank below
def rivet(rh=11,rs=3.9,L=15,rp=2.3,th=1.3): # split shank with teeth, pin pushed home
    b=cyl((0,0,0),(0,0,1),rh,th).faces('>Z').edges().fillet(th*.55)
    sh=cyl((0,0,-L),(0,0,1),rs-.6,L+.2)
    for i in range(int((L-4)/1.6)): sh=sh.union(cyl((0,0,-L+.8+i*1.6),(0,0,1),rs-.6,1.1,rs))
    sh=sh.cut(box(-.7,.7,-9,9,-L-1,-2.5)).cut(cyl((0,0,-L-1),(0,0,1),rp-.15,L+3))
    return b.cut(cyl((0,0,-1),(0,0,1),rp-.15,5)).union(sh).union(cyl((0,0,-L+1),(0,0,1),rp,L+th))
def flatrivet(): # 51498166702: flat head on a pin, over a collared sleeve with two split legs
    b=cyl((0,0,1.6),(0,0,1),8,1.7).faces('>Z').edges().fillet(.5).union(cyl((0,0,0),(0,0,1),5.6,1.7)).union(cyl((0,0,-10),(0,0,1),3.1,10.1)).union(cyl((0,0,-11.5),(0,0,1),2.3,1.52,3.1))
    return b.cut(box(-.7,.7,-9,9,-12,-1.6)).union(cyl((0,0,-9),(0,0,1),1.8,11))
def screwrivet(): # 51488353567: cross-head pin with a coarse thread in a split sleeve
    b=cyl((0,0,0),(0,0,1),7.5,1.4).faces('>Z').edges().fillet(.7).union(cyl((0,0,-9),(0,0,1),3.6,9.2)).union(cyl((0,0,-12),(0,0,1),2.4,3.1,3.6)).cut(box(-.6,.6,-9,9,-13,-3))
    h=cyl((0,0,1.4),(0,0,1),4.3,2.2).faces('>Z').edges().fillet(1.3).cut(box(-2.6,2.6,-.5,.5,2.4,5)).cut(box(-.5,.5,-2.6,2.6,2.4,5)).union(cyl((0,0,-8),(0,0,1),1.9,9.5))
    return b.union(h)
def rosette(): # 51411973500: white nylon clip with a foam washer; its head slides into a slotted pocket on the panel
    b=cyl((0,0,3.4),(0,0,1),7.6,1.2).union(cyl((0,0,-.2),(0,0,1),3.4,3.8)).union(cyl((0,0,1.2),(0,0,1),6.4,1.0)).union(cyl((0,0,-1.4),(0,0,1),8.6,1.4))
    lg=cq.Workplane('XZ').polyline([(0,-13.2),(1.4,-13.2),(4.7,-5.4),(3.6,-1.2),(0,-1.2)]).close().revolve(360,(0,0,0),(0,1,0)).cut(box(-1.7,1.7,-9,9,-9.6,-2.2))
    for a in range(4): b=b.cut(at(cyl((7.6,0,3),(0,0,1),1.5,3),(0,0,0),(0,0,1),(np.cos(a*1.5708+.4),np.sin(a*1.5708+.4),0)))
    return b.union(lg)
def rosette_foam(): return cyl((0,0,-2.5),(0,0,1),9.0,1.1).cut(cyl((0,0,-4),(0,0,1),4.9,3))
def nutclip(L=13.2): # 51471840960: square flange, rounded bullet
    b=box(-6,6,-6,6,-1.6,0).edges('|Z').fillet(1.2).union(cyl((0,0,0),(0,0,1),4,1.2,3.4)).union(cyl((0,0,-L+3.5),(0,0,1),3.6,L-5))
    b=b.union(cyl((0,0,-L),(0,0,1),2.2,3.52,3.6)).faces('<Z').edges().fillet(1.6).cut(cyl((0,0,-L+2),(0,0,1),1.5,L))
    return b
def treeclip(): # 51138399231 as in the diagram: thick round head, ribbed shank; 14.7 mm disc, 14.3 mm tall
    b=cyl((0,0,0),(0,0,1),7.35,3.6).faces('>Z').edges().fillet(1.2).union(cyl((0,0,-8),(0,0,1),2.6,8.1)).union(cyl((0,0,-10.7),(0,0,1),1.2,2.72,2.6))
    for i in range(4): b=b.union(cyl((0,0,-7.6+i*1.9),(0,0,1),2.6,1.2,5.2-.0*i))
    return b
def edgeclip(L=10): # plain moulded slide-on clip, a guess
    return box(-6,6,-4.5,4.5,0,1.4).edges('|Z').fillet(1.5).union(box(-3,3,-3,3,-L+3,.2)).union(cq.Workplane('XZ',origin=(0,3,0)).polyline([(-3,-L+3.1),(-3.9,-L+4.6),(-3,-2),(3,-2),(3.9,-L+4.6),(3,-L+3.1),(1,-L),(-1,-L)]).close().extrude(6)).cut(box(-.8,.8,-9,9,-L-1,-2.5))
def dome(r=7,h=6,t=1): # 51161949793: grained dome, open below
    b=cyl((0,0,0),(0,0,1),r,h).faces('>Z').edges().fillet(h*.62); return b.cut(cyl((0,0,-1),(0,0,1),r-t,h-1.2))
PIC=' ; shape from photos of the BMW part on bmwpartsdeal.com, size'
@part('trim_undertray_rivets','Expanding rivets, engine undertray (6)','Clips and plugs','one','#17181a','nylon','detailed','f_rivets','51111944537'+PIC+' 15 mm long per the catalog, head estimated','master position','expanding-rivets','','51111944537')
def r1(): return many([at(rivet(),((b[0][0]+b[1][0])/2,(b[0][1]+b[1][1])/2,b[0][2]+1.4),(0,0,-1)) for b in spots('rivets') if b[0][1]<0])
@part('trim_tail_trim_rivets','Expanding rivets, tail trim (2)','Clips and plugs','one','#17181a','nylon','detailed','f_rivets','51498166702'+PIC+' estimated','master position; the diagram shows one in the middle of the panel, so the count is open','expanding-rivets','','51498166702')
def r2(): return many([at(flatrivet(),tuple((b[0]+b[1])/2),(0,-.7,.7)) for b in spots('rivets') if b[0][1]>0])
def cov(): 
    o=[]
    for x in(-420,-300,-60,40,140,300,450): o.append(at(screwrivet(),(x,2163.0,826.5),(0,1,0)))
    return o
@part('trim_cover_rivets','Screw rivets, amplifier and subwoofer covers (7)','Cargo area','one','#17181a','nylon','detailed','','51488353567'+PIC+' estimated; 7 a car per the diagram; places from R51 1198 and 1819','top edge of the covers','expanding-rivets','stock trunk pieces','51488353567')
def r3(): return many(cov())
CR=[(82,1),(-104,1),(-300,1),(157,1),(297,1)]
@part('trim_cover_clips','Clips, amplifier and subwoofer covers (5)','Cargo area','one','#e8e6df','nylon','detailed','','51411973500'+PIC+' estimated; 5 a car per the diagram','in the five shelf brackets','trim-clips','stock trunk pieces','51411973500')
def r4(): return many([at(rosette(),(x,2387.3,624),(0,1,0)) for x,_ in CR])
@part('trim_cover_clip_washers','Foam washers of the cover clips (5)','Cargo area','one','#1b1b1c','foam','detailed','','51411973500; shown lightly squeezed','under the clips','trim-clips','stock trunk pieces','51411973500')
def r4b(): return many([at(rosette_foam(),(x,2387.3,624),(0,1,0)) for x,_ in CR])
@part('trim_tailgate_panel_clips','Clips, tailgate lower panel (4)','Tailgate','one','#e8e6df','nylon','detailed','f_gate_clips','51411973500'+PIC+' estimated','master position','trim-clips','','51411973500')
def r5(): return many([at(rosette(),((b[0][0]+b[1][0])/2,b[0][1]+5,(b[0][2]+b[1][2])/2),(0,-1,0)) for b in spots('gate_clips')])
@part('trim_tailgate_clip_washers','Foam washers of the tailgate clips (4)','Tailgate','one','#1b1b1c','foam','detailed','','51411973500; shown lightly squeezed','under the clips','trim-clips','','51411973500')
def r5b(): return many([at(rosette_foam(),((b[0][0]+b[1][0])/2,b[0][1]+5,(b[0][2]+b[1][2])/2),(0,-1,0)) for b in spots('gate_clips')])
@part('trim_pillar_clips','Clips, B-pillar trim (2 a side)','Cabin details','left with a mirrored right','#efe6d6','nylon','detailed','f_pillar_clips','51471840960'+PIC+' 13.2 mm long per the catalog','master position','trim-clips','','51471840960')
def r6(): return many([at(nutclip(),(b[0][0]+1.4,(b[0][1]+b[1][1])/2,(b[0][2]+b[1][2])/2),(-1,0,0)) for b in spots('pillar_clips')])
@part('trim_sill_clips','Clips, inner sill strip (4 a side)','Cabin details','left with a mirrored right','#efe6d6','nylon','approximate','f_sill_clips','51478236385 is 14.1 mm long per the catalog; its shape is not shown, drawn like the pillar clip','master position','trim-clips','','51478236385')
def r7(): return many([at(nutclip(14.1),((b[0][0]+b[1][0])/2,(b[0][1]+b[1][1])/2,b[1][2]-1.4),(0,0,1)) for b in spots('sill_clips')])
@part('trim_roof_moulding_clips','Clips, roof edge moulding (4 a side)','Outside details','left with a mirrored right','#1c1d1f','nylon','approximate','f_roof_clips','51138412636, no picture found; drawn as a usual slide-on clip','master position','trim-clips','','51138412636')
def r8(): return many([at(edgeclip(8.6),((b[0][0]+b[1][0])/2,(b[0][1]+b[1][1])/2,b[1][2]-1.5),(0,0,1)) for b in spots('roof_clips')])
@part('trim_gill_clips','Clips, side fender grille (3 a side)','Outside details','left with a mirrored right','#1c1d1f','nylon','approximate','f_gill_clips','51132495559, no picture found; drawn as a usual push-in clip','master position','trim-clips','','51132495559')
def r9(): return many([at(edgeclip(10),(b[1][0]-1.5,(b[0][1]+b[1][1])/2,(b[0][2]+b[1][2])/2),(1,0,0)) for b in spots('gill_clips')])
@part('trim_water_channel_clips','Clips, water channel covers (1 a side)','Outside details','left with a mirrored right','#17181a','rubber','detailed','f_channel_clips','51138399231: ribbed plug in parts diagram 00079243; 14.7 mm disc and 14.3 mm height from the owner\'s own model. The diagram shows one clip and one nut a side, not two clips','upper master position','trim-clips','','51138399231')
def r10(): b=sorted(spots('channel_clips'),key=lambda b:b[0][2])[-1]; return at(treeclip(),((b[0][0]+b[1][0])/2,b[1][1]-3.6,(b[0][2]+b[1][2])/2),(0,1,0))
@part('trim_water_channel_nuts','Nut, water channel covers (1 a side)','Outside details','left with a mirrored right','#c9ccd0','steel','detailed','f_channel_clips','M6 flange nut 07129905542, diagram item 22, standard size','lower master position','','','07129905542')
def r11(): 
    b=sorted(spots('channel_clips'),key=lambda b:b[0][2])[0]; n=cyl((0,0,0),(0,0,1),8.5,1.6).union(cq.Workplane('XY',origin=(0,0,1.4)).polygon(6,11.55).extrude(6.4).faces('>Z').edges().chamfer(.5)).cut(cyl((0,0,-1),(0,0,1),3,12))
    return at(n,((b[0][0]+b[1][0])/2,b[1][1]-10.2,(b[0][2]+b[1][2])/2),(0,1,0))
@part('trim_tailgate_screw_caps','Screw caps, tailgate (2)','Tailgate','one','#17181a','ABS','detailed','f_gate_screw_caps','51161949793'+PIC+' 14 mm estimated','master position','trim-screw-cap','','51161949793')
def r12(): return many([at(dome(),((b[0][0]+b[1][0])/2,b[1][1]-.2,(b[0][2]+b[1][2])/2),(0,-1,0)) for b in spots('gate_screw_caps')])
@part('trim_console_screw_caps','Screw caps, console (2)','Cabin details','one','#17181a','ABS','detailed','f_console_caps','51161949793'+PIC+' 14 mm estimated','master position','trim-screw-cap','','51161949793')
def r13():
    l=[]
    for b in spots('console_caps'):
        s=1 if b[0][0]>0 else -1; l.append(at(dome(),(s*124.2,(b[0][1]+b[1][1])/2,(b[0][2]+b[1][2])/2),(s,0,0)))
    return many(l)
# ---- key: 1990s BMW key, pentagon head, blade into the lock (lock at X 237 to 275, Y 1131 to 1185, axis from photo thread's cylinder)
KEYO=(256,0,0)
def keyframe(w): return w  # filled in below
KS="photo of the BMW key and parts diagram 00036281 item 14 (key with light, battery cover 51218201225); head about 36 mm, blade standard"
def headsolid(e=0,h=10.4):
    return (cq.Workplane('XY',origin=(0,0,-h/2)).moveTo(-9+e,-15).threePointArc((-15.5+e,-11),(-17+e,-3)).lineTo(-14.5+e,11).threePointArc((-11,17.5-e),(-4,19.5-e)).lineTo(4,19.5-e).threePointArc((11,17.5-e),(14.5-e,11)).lineTo(17-e,-3).threePointArc((15.5-e,-11),(9-e,-15)).close().extrude(h))
def kp(w): return at(w,KC,KN,KX)
_c=trimesh.load('project/w/nb3/steering-and-pedals__Ignition_lock_cylinder.stl'); 
_I,_v=np.linalg.eigh(_c.moment_inertia); _i=int(np.argmax([abs(_I[k]-np.delete(_I,k).mean())/_I[k] for k in range(3)])); AXV=_v[:,_i]
print('inertia',_I,_c.bounds)
if AXV[1]<0: AXV=-AXV   # points at the driver
CEN=_c.vertices.mean(0); FACE=float((_c.vertices@AXV).max()-CEN@AXV)
KC=tuple(CEN+AXV*(FACE+17.5)) # local +y is the way out of the lock, so the blade (-y) goes in
_n=np.array((0,0,1.))-AXV*AXV[2]; _n/=np.linalg.norm(_n); KN=tuple(_n); KX=tuple(np.cross(AXV,_n))
@part('trim_ignition_key','Ignition key','Cabin details','one','#17181a','plastic','detailed','f_key',KS,'in the ignition lock','key-battery-cover','','51218201225')
def key():
    k=headsolid().edges('>Z or <Z').fillet(2.4).cut(cq.Workplane('XY',origin=(0,14.6,-9)).slot2D(9,4).extrude(20)).cut(cyl((0,-1,4.2),(0,0,1),7.7,3)).cut(cyl((0,-1,-9),(0,0,1),5.7,4.8))
    k=k.cut(box(-6,6,-17.3,-12.4,-1.2,1.2)); return at(k,KC,KN,KX)
@part('trim_ignition_key_blade','Ignition key, blade','Cabin details','one','#c6c9cd','steel','detailed','f_key',KS+'; the cut is left plain on purpose','in the ignition lock','key-battery-cover','','')
def blade():
    b=box(-4.1,4.1,-17.4-41,-13,-1.2,1.2).union(box(-6,6,-17.2,-12.5,-1.2,1.2)).edges('|Z and <Y').fillet(2.4)
    b=b.cut(box(-1.2,1.2,-55,-18,.5,2)).cut(box(-1.2,1.2,-55,-18,-2,-.5)); return at(b,KC,KN,KX)
@part('trim_key_battery_cover','Key, battery cover','Cabin details','one','#26282b','plastic','detailed','f_key_cover',KS,'in the head of the key','key-battery-cover','','51218201225')
def kcov(): c=cyl((0,-1,4.3),(0,0,1),7.5,1.1).faces('>Z').edges().chamfer(.3).cut(box(-3.4,3.4,-1.6,-.4,4.9,6)); return at(c,KC,KN,KX)
SR='sizes measured from the owner\'s own model file (parts repo, speaker-adapter)'
def ring(ro,ri,cr):
    b=cyl((0,0,0),(0,0,1),ro,5).edges().chamfer(.4).cut(cyl((0,0,-1),(0,0,1),ri,9))
    for x,y in((52,51),(-52,51),(51,-51),(-51,-51)): b=b.cut(cyl((x,y,-1),(0,0,1),3.25,9))
    for x,y in((cr[0],0),(-cr[0],0),(0,cr[1]),(0,-cr[1])): b=b.cut(cyl((x,y,-1),(0,0,1),2.5,9))
    return b
@part('trim_speaker_ring_door','Speaker adapter ring, 5.25 inch','Cabin details','left with a mirrored right','#2b2d30','PETG or ASA','detailed','f_speaker_ring_door',SR,'behind the door panel, place approximate','speaker-adapter','','')
def sr1(): return at(ring(77.5,60,(67.25,67.85)),(692,1010,560),(1,0,0),(0,1,0))
@part('trim_speaker_ring_rear','Speaker adapter ring, 6.5 inch','Cabin details','left with a mirrored right','#2b2d30','PETG or ASA','detailed','f_speaker_ring_rear',SR,'on top of the rear speaker ring in the headliner','speaker-adapter','','')
def sr2():
    n=np.array([.0887,.0445,.99506]); c=np.array([288,2325,1212.]); c=c+n*(1341.4-c@n); return at(ring(80,67.5,(76.45,76.45)),tuple(c),tuple(n),(1,0,0))
# ---- accessories
@part('trim_hands_free_housing','Hands-free frame in the headliner','Accessories','one',BK if False else '#2b2d30','ABS','detailed','f_hands_free','parts diagram 00110111 item 16: oval frame with a hump, a cable box and a window; size estimated','behind the dome light, a guess','hands-free-housing',AC,'51448401000')
def hf():
    b=cq.Workplane('XY').box(88,54,3,centered=(True,True,False)).edges('|Z').fillet(17).faces('<Z').edges().fillet(1.4)
    b=b.union(cq.Workplane('XY',origin=(12,0,2.6)).rect(40,40).workplane(offset=11).rect(26,28).loft().cut(cq.Workplane('XY',origin=(12,0,2.6)).rect(36,36).workplane(offset=9).rect(22,24).loft()))
    b=b.cut(box(-34,-12,-15,15,-1,5)).union(box(-36,-10,-17,17,2.8,8).cut(box(-34,-12,-15,15,0,9)))
    return b.cut(box(4,30,-9,9,-1,5)).translate((0,1405,1215.6))
@part('trim_microphone_cover','Microphone cover','Accessories','one','#1e2022','ABS','detailed','f_hands_free','parts diagram 00110111 item 17; size estimated','in the hands-free frame','hands-free-housing',AC,'51448160840')
def mic():
    b=box(4.3,29.7,-8.7,8.7,-1.2,2.6).edges('|Z').fillet(3).faces('<Z').edges().fillet(.8)
    for i in range(6): b=b.cut(box(7+i*3.6,8.6+i*3.6,-6,6,-2,3))
    return b.translate((0,1405,1215.6))
@part('trim_roof_blank_cover','Blank cover of the hands-free frame','Accessories','one','#2b2d30','ABS','detailed','f_roof_blank','parts diagram 00110111 item 19: small cap with two legs; size estimated','in the window of the hands-free frame','roof-blank-cover',AC,'51168398101')
def rb():
    b=box(-33.7,-12.3,-14.7,14.7,-1.2,1.4).edges('|Z').fillet(2.5).faces('<Z').edges().fillet(.8)
    for y in(-12,12): b=b.union(box(-28,-18,y-1,y+1,1,7.4)).union(box(-28,-18,y-1.5,y+1.5,5.6,7))
    return b.translate((0,1405,1215.6))
@part('trim_child_seat_cap','Child seat anchor cap','Accessories','one','#2b2d30','ABS','detailed','f_child_seat_cap','parts diagram 00110111 item 25: curved shell with two hooks over the anchor plate at the rear edge of the headliner, Canada only. The old place on the shelf was wrong','rear edge of the headliner, side a guess','child-seat-anchor-cap',AC,'51448412060')
def cap():
    b=(cq.Workplane('XY').moveTo(-24,-13).lineTo(24,-13).lineTo(20,8).threePointArc((0,15),(-20,8)).close().extrude(-13).faces('<Z').edges().fillet(5))
    i=(cq.Workplane('XY',origin=(0,0,.1)).moveTo(-22,-11).lineTo(22,-11).lineTo(18.3,6.7).threePointArc((0,13),(-18.3,6.7)).close().extrude(-11.1).faces('<Z').edges().fillet(3.4)); b=b.cut(i)
    for x in(-10,10): b=b.union(box(x-3,x+3,-12.6,-10.4,-6,5)).union(box(x-3,x+3,-12.6,-8.8,3.4,5))
    return b.translate((-200,2597,1187.6))
RK="parts diagram 00029419: aluminum bar with a rubber strip in its groove, folded steel feet; sizes estimated, feet set on the car model's roof edge"
RY={1500:(452,1222.5,1230.5),2250:(434,1235.6,1245)}
BZ=lambda y:RY[y][2]+66
def barsec(y,x0,x1,h=1): return (cq.Workplane('YZ',origin=(x0,0,0)).moveTo(y-16,BZ(y)).lineTo(y+16,BZ(y)).lineTo(y+17,BZ(y)+8).lineTo(y+13,BZ(y)+26).threePointArc((y,BZ(y)+29),(y-13,BZ(y)+26)).lineTo(y-17,BZ(y)+8).close().extrude(x1-x0))
@part('trim_roof_rack_bars','Roof rack, two bars','Accessories','one','#b4b8bd','aluminum','approximate','f_roof_rack',RK,'on the roof edge at Y 1500 and 2250, a guess','',AC,'82719405963')
def bars():
    l=[]
    for y in RY:
        x=RY[y][0]+14; b=barsec(y,-x,x); i=box(-x-1,x+1,y-13,y+13,BZ(y)+2.4,BZ(y)+12).union(box(-x-1,x+1,y-9.6,y+9.6,BZ(y)+14.4,BZ(y)+22)); b=b.cut(i).cut(box(-x-1,x+1,y-5.2,y+5.2,BZ(y)+21,BZ(y)+40)).cut(box(-x-1,x+1,y-4,y+4,BZ(y)-1,BZ(y)+3)); l.append(b)
    return many(l)
@part('trim_roof_rack_strips','Roof rack, rubber strips','Accessories','one','#17181a','rubber','approximate','',RK,'in the groove of the bars','',AC,'82129413122')
def strips(): return many([box(-RY[y][0]-10,RY[y][0]+10,y-4.9,y+4.9,BZ(y)+22.6,BZ(y)+30.4).edges('|X and >Z').fillet(1.5) for y in RY])
@part('trim_roof_rack_feet','Roof rack, four feet with pads','Accessories','one','#8b9096','steel','approximate','f_roof_rack',RK,'on the roof edge','',AC,'82719405963')
def feet():
    l=[]
    for y,(x,z,_) in RY.items():
        for s in(1,-1):
            f=cq.Workplane('XY',origin=(s*(x-6),y,z+3)).rect(26,64).workplane(offset=BZ(y)-z-3.2).center(-s*2,0).rect(30,30).loft()
            g=cq.Workplane('XY',origin=(s*(x-6)+s*2.4,y,z+2)).rect(26,58).workplane(offset=BZ(y)-z-5).center(-s*2,0).rect(30,24).loft()
            f=f.cut(g).union(box(min(s*(x-22),s*(x+7)),max(s*(x-22),s*(x+7)),y-34,y+34,z+.6,z+4).edges('|Z').fillet(4)); l.append(f)
    return many(l)
@part('trim_roof_rack_end_caps','Roof rack end caps (4)','Accessories','one','#1b1c1e','ABS','detailed','f_rack_caps','parts diagram 00029419 item 3: D-shaped cap with two plug legs; size from the bar, estimated','on the ends of the bars','bolt-cap-roof-rack',AC,'82719402947')
def rcaps():
    l=[]
    for y in RY:
        x=RY[y][0]+14
        for s in(1,-1):
            a,b=sorted((s*(x+.2),s*(x+9))); c=barsec(y,a,b).faces('>X' if s>0 else '<X').edges().fillet(3.5)
            for z0,z1,w in((2.7,11.7,12.6),(14.7,21.7,9.2)):
                a,b=sorted((s*(x-14),s*(x+1))); c=c.union(box(a,b,y-w,y+w,BZ(y)+z0,BZ(y)+z1).cut(box(min(s*(x-15),s*(x-.8)),max(s*(x-15),s*(x-.8)),y-w+1.8,y+w-1.8,BZ(y)+z0+1.8,BZ(y)+z1-1.8)))
            l.append(c)
    return many(l)
if __name__=='__main__':
    import sys; print('lock axis',AXV.round(3),'key at',np.round(KC,1)); save(sys.argv[1:])
