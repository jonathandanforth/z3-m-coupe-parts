"""The two window switches (BMW 61 31 8 368 941), draft 13. Sizes: calipers on the owner's switch (shifter trim thread): cap 18.5 x 35.95 x 6, 3.73 gap to the lip, body 34.8 x 18.84, lips 36.9, base 24.63 below the cap's edge. Clips and dishes from photos.
Own frame: x across, y along (toward the dash), z up, zero on the trim's surface."""
from switch13 import *
from trim13 import sw,OW,OL
Z=.6                                     # cap edge above the trim
def wsw():
    base=one(rr(17.,32.4,1.,Z-10.3,Z-5.5)+rr(18.84,34.8,1.,Z-24.63+1.5,Z-11.2)+rr(19.,35.1,1.,Z-10.92,Z-9.73)+rr(10.6,36.9,.4,Z-10.92,Z-9.73))
    for s in(-1,1):                     # catches on the long sides, ramps up to half a millimetre
        for y in(-16.,16.): base=one(base+Pos(0,y-.5,0)*Solid.extrude(Face(Wire.make_polygon([Vector(s*a,0,b) for a,b in((9.2,Z-10.9),(9.92,Z-10.9),(9.42,Z-17.3),(9.2,Z-17.3))],close=True)),Vector(0,1,0)))
        base=one(base-[Pos(s*9.5,y,Z-16.)*Box(.8,.7,9.) for y in(-4.,4.)])
    base=fil(base,[e for e in base.edges().filter_by(Axis.Z) if e.length>8 and abs(abs(e.center().Y)-17.4)<1.5 and e.center().Z<Z-12],.5)
    foot=one(rr(18.2,34.,1.,Z-24.63,Z-23.)+[Pos(s*6.8,t*17.2,Z-22.6)*Box(3.2,.9,3.4) for s in(-1,1) for t in(-1,1)]); well=rr(4.5,13.13,.5,Z-26,Z-13.9,4.4,0); foot=one(foot-well); base=one(base-well-foot)
    pins=[Pos(4.4,y,Z-21.)*Box(.8,.8,10.) for y in (-4.35,-1.45,1.45,4.35)]
    cap=rr(18.5,35.95,1.2,Z-6.,Z); cap=one(cap-rr(16.6,33.,.8,Z-7,Z-1.8)); cap=fil(cap,[e for e in cap.edges() if abs(e.center().Z-Z)<.01],.8)
    for s in(-1,1):                     # finger dishes: one long shallow hollow per half, deepest near the middle of each half
        R_=46.; c=one(cap-Pos(0,s*9.2,Z-1.05+R_)*Rot(0,90,0)*Cylinder(R_,40)&one(cap-Pos(0,0,0)*bb(-20,20,*sorted((s*1.2,s*17.)),Z-3,Z+9)+cap)) if 0 else one(cap-(Pos(0,s*9.2,Z-1.05+40.)*Rot(0,90,0)*Cylinder(40.,15.5)&bb(-7.7,7.7,*sorted((s*.6,s*17.2)),Z-3,Z+9))); cap=c
    M=[]
    for s in(-1,1):                     # the window sign, in the bottom of each dish
        o=[(-3.3,-1.7),(3.3,-1.7),(3.3,.5),(1.2,2.1),(-1.7,2.1),(-3.3,.5)]; q=rz([(x,y+s*9.2) for x,y in o],0,Z-2.5,Z+1)-rz([(x,y+s*9.2) for x,y in((-2.65,-1.05),(2.65,-1.05),(2.65,.25),(.95,1.45),(-1.45,1.45),(-2.65,.25))],0,Z-3,Z+2)
        up=Pos(0,s*9.2,Z-1.05+40.)*Rot(0,90,0)*Cylinder(40.,30); M+=solids((one(q)-up)&one(cap))
    cap2=one(cap-M); M=[m for m in M]
    return dict(window_switch_bodies=[base],window_switch_feet=[foot],window_switch_caps=[cap2],window_switch_symbols=[one(m&bb(-9,9,-20,20,Z-1.25,Z+1)) for m in M],window_switch_pins=pins)
if __name__=='__main__':
    O='work/w/c13/out/'; W=wsw()
    for n,L in W.items():
        L=[(CAR*sw(s))*q for s in(1,-1) for q in L]; c=Compound(L); export_step(c,O+n+'.step'); fmesh(c,.04,.2).export(O+n+'.stl'); print(n,len(L),all(q.is_valid for q in L),round(c.volume/1e3,3),flush=True)
