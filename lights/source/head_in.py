"""Left headlight: everything behind the lens, as solids."""
from lib import *
from hl_dims import *
which=sys.argv[1:]
def want(n): return not which or n in which
def bowl(c,W,yv,ears,f=22.,t=1.7):
    x0,z0,r=c; R=r+9; rr=np.linspace(0,R,14)
    def para(k,lip=0.):   # solid in front of a parabola, turned about the lamp's axis
        o=V(x0,yv+lip,z0); P=[o+V(a,-a*a/4/f*k,0) for a in rr]; e=cq.Edge.makeSpline(P,tangents=[V(1,0,0),V(1,-R/2/f*k,0)]); top=o+V(R,-330,0)
        w=cq.Wire.assembleEdges([e,cq.Edge.makeLine(P[-1],top),cq.Edge.makeLine(top,o+V(0,-330,0)),cq.Edge.makeLine(o+V(0,-330,0),o)]); q=cq.Solid.revolve(cq.Face.makeFromWires(w),360.,o,o+V(0,1,0)); return q if q.Volume()>0 else cq.Solid(q.wrapped.Reversed())
    Do=W.buffer(1.4,quad_segs=8).intersection(INB).simplify(.05); Di=sq(Do,1.6).simplify(.05)
    s=csheet(HL,Do,12.6,12.6,0.,290.).intersect(para(.985,t)).cut(csheet(HL,Di,0,0,-60.,300.).intersect(para(1.)))
    cav=para(1.)
    neck=rev([(11.2,-5),(16.,-1.),(16.,9.),(11.2,9.)],(x0,yv,z0)); s=s.fuse(neck.cut(cav)).cut(cyl(11.2,(x0,yv-14,z0),40))
    for a in (0,120,240): s=s.cut(bx(-2.8,2.8,yv-7.,yv+10,0,13.8).rotate(V(0,0,0),V(0,1,0),a).moved(cq.Location(V(x0,0,z0))))
    for x,z,y in ears:   # arms to the adjusters, each with a ball socket
        u=V(x-x0,0,z-z0); L=u.Length; u=u/L; a=min(L-6,50.); ya=yv-a*a/4/f+1.
        arm=cq.Workplane(cq.Plane(V(x0,0,z0),xDir=u,normal=V(0,0,1).cross(u) if 0 else u.cross(V(0,1,0)))).polyline([(a-3,ya-3.2),(L-5,y-3.),(L+3,y-1.),(L+3,y+5.),(L-5,y+5.),(a-3,ya+3.)]).close().extrude(3.2,both=True).val()
        s=s.fuse(arm,cyl(7.,(x,y-3.,z),9.)).cut(cq.Solid.makeSphere(4.2,V(x,y+1.5,z),V(0,1,0),-90,90,360),cyl(3.6,(x,y+1.5,z),24.))
        s=s.cut(csheet(HL,Di,0,0,-60.,300.).intersect(para(1.)))
    return s
if want('headlight_reflector_low'): save('headlight_reflector_low',bowl(LC,WL,YL,[(ADJ[k][0],ADJ[k][1],ADJ[k][2]) for k in 'ab']))
if want('headlight_reflector_high'): save('headlight_reflector_high',bowl(HC,WH,YH,[(ADJ['c'][0],ADJ['c'][1],ADJ['c'][2]),(*PIV,-590.)]))
if want('headlight_bezel'):
    P=sq(L0,5.9).simplify(.05); hol=[WH.buffer(1.6).simplify(.05),WL.buffer(1.6).simplify(.05),WT.buffer(.6).simplify(.05)]; p=P.difference(unary_union(hol))
    parts=[csheet(HL,p,9.4,11.2,n=(30,9))]
    for h in hol[:2]: parts.append(csheet(HL,h.buffer(1.5).difference(h).intersection(P).simplify(.04),9.6,9.8,0.,14.))
    parts.append(csheet(HL,hol[2].buffer(1.4).difference(hol[2]).intersection(P).simplify(.04),9.6,9.8,0.,16.)); save('headlight_bezel',one(parts))
if want('headlight_turn_reflector'):
    W=WT.buffer(-.4).intersection(INB).simplify(.05); h=Point(*TB).buffer(16.2,32); s=csheet(HL,W.difference(h),0.,0.,38.,39.6).fuse(csheet(HL,W.difference(W.buffer(-1.5)).simplify(.04),0.,0.,15.5,39.),csheet(HL,Point(*TB).buffer(17.8,32).difference(h),0.,0.,30.,46.)); save('headlight_turn_reflector',s)
if want('headlight_seal'): save('headlight_seal',csheet(HL,L0.buffer(2.,quad_segs=8).difference(L0.buffer(.7)).simplify(.05),0.,0.,2.6,13.,n=(34,9)))
if want('headlight_shield_low'):
    x,z=LC[:2]; y=YL-38; s=rev([(0,-10),(8,-10),(11.6,-7.6),(12.6,-3.),(12.6,13),(11.8,13),(11.8,-2.6),(11.,-6.9),(7.7,-9.2),(0,-9.2)],(x,y,z))
    st=cq.Workplane(cq.Plane(V(x,y+4,z),xDir=V(1,0,0),normal=V(0,1,0))).polyline([(-2,11.9),(2,11.9),(2.,12.5),(1.4,16)]).close().extrude(1) if 0 else None
    q_=-1 if RIGHT else 1; leg=tube([(x+q_*8,y+9,z-9.4),(x+q_*13,y+14,z-16),(x+q_*19,y+20.,z-25.)],1.5); foot=cyl(4.2,(x+q_*19,y+19.,z-25.),4.4); s=s.fuse(leg,foot); save('headlight_shield_low'+('_right' if RIGHT else ''),s)
# --- bulbs: HB4 (low) and HB3 (high); front of the car is minus y
for nm,c,yv,L in (('low',LC,YL,1.),('high',HC,YH,1.12)):
    x,z=c[:2]; y=yv+11.1
    if want(f'headlight_bulb_{nm}_base'):
        base=rev([(0,-14),(8.6,-14),(8.6,-9.2),(10.9,-9.2),(10.9,-5.),(8.35,-5.),(8.35,-2.),(15.8,-2),(15.8,1.2),(12.2,1.2),(12.2,9),(9.6,11.5),(9.6,20),(0,20)],(x,y,z))
        L_=[bx(-2.4,2.4,-7.6,-5.4,10,13.).rotate(V(0,0,0),V(0,1,0),a).moved(cq.Location(V(x,y,z))) for a in (0,120,240)]
        plug=bx(x-9.4,x+9.4,y+7,y+20,z-26,z-4).cut(bx(x-7.6,x+7.6,y+8.8,y+18.2,z-27,z-13)); rib=[bx(x+a-.8,x+a+.8,y+20,y+21.2,z-25,z-10) for a in(-6,0,6)]; pins=[bx(x+a-1.4,x+a+1.4,y+13.1,y+13.9,z-22,z-12) for a in(-3.4,3.4)]
        s=base.fuse(*L_,plug,*rib,*pins)
        if nm=='high': s=s.fuse(bx(x-1.5,x+1.5,y+6,y+8,z+11,z+15))
        save(f'headlight_bulb_{nm}_base',s)
    if want(f'headlight_bulb_{nm}_glass'): save(f'headlight_bulb_{nm}_glass',rev([(0,-14.2),(4.2,-14.2),(5.8,-16.),(5.8,-40*L),(5.1,-43*L),(3.,-44.8*L),(1.1,-45.6*L),(0,-46.6*L),(0,-45.2*L),(2.4,-43.8*L),(4.2,-42.4*L),(4.9,-40*L),(4.9,-17),(0,-17)],(x,y,z)))
    if want(f'headlight_bulb_{nm}_filament'):
        a=-33*L; co=[helix((x,y+a-3,z+1.),(0,1,0),.72,.62,6.2,.15)]; co+=[tube([(x-1.8,y-17.4,z-1.5),(x-2.6,y+a+6,z-2.6),(x-2.2,y+a+4,z-1.4),(x,y+a+3.3,z+1.6)],.24),tube([(x+1.8,y-17.4,z-1.5),(x+2.6,y+a,z-2.8),(x+1.6,y+a-4,z-1.),(x,y+a-3.1,z+1.6)],.24)]; save(f'headlight_bulb_{nm}_filament',co)
    if want(f'headlight_bulb_{nm}_ring'): save(f'headlight_bulb_{nm}_ring',cq.Solid.makeTorus(9.75,1.35,V(x,y-3.4,z),V(0,1,0)))
