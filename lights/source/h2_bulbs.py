"""bulbs, plugs, turn signal holder, cables"""
from h2 import *
for nm,c,yv,L in (('low',LC,YLV,1.15),('high',HC,YHV,1.15)):
    x,z=c; y=yv+19.
    q_=28. if nm=='high' else 0.   # the high beam's socket stands well out of its cap, as in the photos
    base=rev([(0,-14),(8.6,-14),(8.6,-9.2),(10.9,-9.2),(10.9,-5.),(8.35,-5.),(8.35,-2.),(15.8,-2),(15.8,1.2),(12.2,1.2),(12.2,9),(9.6,11.5),(9.6,20+q_),(0,20+q_)],(x,y,z))
    L_=[bx(-2.4,2.4,-8.6,-6.,10,12.2).rotate(V(0,0,0),V(0,1,0),a).moved(cq.Location(V(x,y,z))) for a in (0,120,240)]
    y+=q_; plug=bx(x-9.4,x+9.4,y+7,y+20,z-26,z-4).cut(bx(x-7.6,x+7.6,y+8.8,y+18.2,z-27,z-13)); rib=[bx(x+a-.8,x+a+.8,y+20,y+21.2,z-25,z-10) for a in(-6,0,6)]; pins=[bx(x+a-1.4,x+a+1.4,y+13.1,y+13.9,z-22,z-12) for a in(-3.4,3.4)]
    s=base.fuse(*L_,plug,*rib,*pins)
    if nm=='high': s=s.fuse(bx(x-1.5,x+1.5,y-22,y-20,z+11,z+15))
    save(f'headlight_bulb_{nm}_base',s)
    y-=q_; save(f'headlight_bulb_{nm}_glass',rev([(0,-14.2),(4.2,-14.2),(5.8,-16.),(5.8,-40*L),(5.1,-43*L),(3.,-44.8*L),(1.1,-45.6*L),(0,-46.6*L),(0,-45.2*L),(2.4,-43.8*L),(4.2,-42.4*L),(4.9,-40*L),(4.9,-17),(0,-17)],(x,y,z)))
    a=-33*L; k=None
    for q in [helix((x,y+a-3,z+1.),(0,1,0),.72,.62,6.2,.15),tube([(x-1.8,y-17.4,z-1.5),(x-2.6,y+a+6,z-2.6),(x-2.2,y+a+4,z-1.4),(x,y+a+3.3,z+1.6)],.24),tube([(x+1.8,y-17.4,z-1.5),(x+2.6,y+a,z-2.8),(x+1.6,y+a-4,z-1.),(x,y+a-3.1,z+1.6)],.24)]:
        v,f=q.tessellate(.01,.25); m=trimesh.Trimesh([p.toTuple() for p in v],f); m.merge_vertices(digits_vertex=4); m.update_faces(m.nondegenerate_faces()); k=M(m) if k is None else k+M(m)
    save(f'headlight_bulb_{nm}_filament',None,k.simplify(.003))
    save(f'headlight_bulb_{nm}_ring',cq.Solid.makeTorus(9.75,1.35,V(x,y-3.6,z),V(0,1,0)))
    y+=q_
    # cable plug pushed up into the bulb's socket, blue lock round it
    p=bx(x-7.3,x+7.3,y+9.1,y+17.9,z-37,z-13.6).fuse(bx(x-8.8,x+8.8,y+7.6,y+19.4,z-37,z-27.6)); p=cq.Workplane(obj=p).edges('|Z').fillet(.8).val().cut(bx(x-5.6,x+5.6,y+12.2,y+14.8,z-24,z-10),*[cyl(1.2,(x+q*3.4,y+13.5,z-40),8,(0,0,1)) for q in (-1,1)]); save(f'headlight_plug_{nm}',p)
    lk=bx(x-11.2,x+11.2,y+5.6,y+7.4,z-35,z-29).fuse(bx(x-11.2,x-9.4,y+5.6,y+19.,z-35,z-24),bx(x+9.4,x+11.2,y+5.6,y+19.,z-35,z-24),bx(x-4,x+4,y+3.6,y+7.4,z-34,z-30)).cut(bx(x-9.6,x+9.6,y+6.8,y+21,z-26.2,z-10)); save(f'headlight_plug_lock_{nm}',lk)
x,z=TB; yb=YTB
s=rev([(8.2,-9),(17.6,-9),(17.6,17.),(22.2,17.),(23.2,18.),(23.2,22.),(20.6,23.6),(15.6,23.6),(15.6,28.),(13.6,30.),(0,30.),(0,3.2),(8.2,3.2)],(x,yb,z)); Z_=[bx(-1.6,1.6,23.,31.,13.,20.6).rotate(V(0,0,0),V(0,1,0),a).moved(cq.Location(V(x,yb,z))) for a in (30,210)]+[cyl(5.2,(x-10.,yb+22,z+11.),9.)]; C_=[rev([(9.8,-10),(15.8,-10),(15.8,14),(9.8,14)],(x,yb,z)),rev([(6.4,28.2),(7.6,28.2),(7.6,31),(6.4,31)],(x,yb,z))]+[cyl(1.35,(x+q*3.,yb+22,z+r_),12) for q,r_ in ((-1,-1.6),(1,-1.6),(0,2.6))]
save('headlight_turn_socket',s.cut(C_[0]).fuse(*Z_).cut(*C_[1:]),((mm(s)-mm(C_[0]))+mm(Z_))-mm(C_[1:]))
save('headlight_turn_socket_seal',cq.Solid.makeTorus(18.5,1.05,V(x,yb+15.8,z),V(0,1,0)).intersect(cyl(30,(x,yb+14.8,z),2.1)).cut(cyl(17.7,(x,yb+10,z),12)))
save('headlight_turn_bulb_base',rev([(0,0),(3,0),(3,1.4),(7.5,1.4),(7.5,-14.5),(6.9,-14.5),(6.9,-1.),(0,-1.)],(x,yb,z)).fuse(cyl(1.6,(x-3.4,yb,z),2.),cyl(1.6,(x+3.4,yb,z),2.),cyl(1.,(x-9.4,yb-7,z),18.8,(1,0,0)).cut(cyl(6.9,(x,yb-13,z),12.5))))
pr=[(0,-9.),(6.4,-9),(6.6,-15.),(8.4,-20),(11.6,-26),(12.6,-32),(11.4,-38),(8,-42.4),(4,-44.2),(0,-44.6),(0,-43.7),(3.7,-43.3),(7.4,-41.6),(10.6,-37.6),(11.7,-32),(10.8,-26.4),(7.6,-20.6),(5.8,-15.4),(5.6,-11),(0,-11)]; save('headlight_turn_bulb_glass',rev(pr,(x,yb,z)))
save('headlight_turn_bulb_filament',[helix((x-3.6,yb-31,z+q),(1,0,0),.6,.7,7.2,.13) for q in (0,3.2)]+[tube([(x+k*2.2,yb-11.3,z+q*.6),(x+k*3.,yb-22,z+q),(x+k*3.7,yb-30.9,z+q+.55)],.28) for q in (0,3.2) for k in (-1,1)])
hx,hy,hz=HC[0],YHV+60.5,HC[1]-41; lx,ly,lz=LC[0],YLV+32.5,LC[1]-41
W=[tube([(hx+q*3.4,hy,hz+5),(hx+q*3.4+1,hy+2,hz-3),(hx+q*2+14,hy+14,hz-6+q),(hx+42,hy+52,hz+12+q*1.6),(430+q,-380,568),(452+q,-376,574+q*2),(486,-372,562+q*2),(lx+q*2-12,ly+12,lz-5),(lx+q*3.4-1,ly+2,lz-4),(lx+q*3.4,ly,lz+5)],1.05) for q in (-1,1)]
save('headlight_wires',W)
T_=[(x-1,yb+31.4,z+1),(x-3,yb+39,z+3),(x-16,yb+45,z+5),(x-44,yb+46,z+4),(x-78,yb+40,z+9),(x-102,yb+26,z+8),(x-112,yb+20,z-6)]; save('headlight_cable',[tube(T_,3.)])
px,py,pz=T_[-1]; ax=V(-8,-3,-20).normalized(); pl=cq.Plane(V(px,py,pz)+ax*.5,xDir=V(0,0,1).cross(ax).normalized(),normal=ax)
b=cq.Workplane(pl).circle(5.6).extrude(9).faces('>Z').workplane().rect(15,12).extrude(13).faces('>Z').workplane().rect(17.5,14).extrude(4).faces('>Z').workplane().rect(14,11).extrude(11)
for i in range(3): b=b.union(cq.Workplane(pl.origin and cq.Plane(pl.origin+ax*(1.2+2.6*i),xDir=pl.xDir,normal=pl.zDir)).circle(6.8).extrude(1.3))
b=b.cut(cq.Workplane(cq.Plane(pl.origin+ax*28,xDir=pl.xDir,normal=pl.zDir)).rect(11.4,8.4).extrude(20)).union(cq.Workplane(cq.Plane(pl.origin+ax*20,xDir=pl.xDir,normal=pl.zDir)).center(0,7).rect(5,2.4).extrude(15)); save('headlight_plug',b.val() if len(b.vals())==1 else b.combine().val())
