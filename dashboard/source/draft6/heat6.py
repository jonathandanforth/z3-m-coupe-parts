"""Heater control: black panel (64118398898), pale base (64118398937), cable drums, bulb socket and bulb (61138353797), label. Sizes from the photo of a pulled-out panel, scaled by the 65.2 mm knob pitch.
Local frame: x to the car's right, y up the panel, z toward the cabin; z 0 = plane of the chrome rings' centers."""
from build123d import *
import build123d as bd,numpy as np,trimesh
from math import cos,sin,radians as rd
n=np.array([0,.948,.318]); n/=np.linalg.norm(n); PL=Plane(origin=(0,1129.5,633.3),x_dir=(-1,0,0),z_dir=tuple(n)); T=PL.location
box=lambda x0,x1,y0,y1,z0,z1: Pos((x0+x1)/2,(y0+y1)/2,(z0+z1)/2)*Box(x1-x0,y1-y0,z1-z0)
cyl=lambda r,x,y,a,b: Pos(x,y,(a+b)/2)*Cylinder(r,b-a)
cone=lambda r0,r1,x,y,a,b: Pos(x,y,(a+b)/2)*Cone(r0,r1,b-a)
K=(-65.2,0,65.2); F0=-9.6   # front of the panel's face
O={}
def put(k,s,c): s=s if isinstance(s,list) else s.solids(); s=[T*q for q in s]; O[k]=(s,c)
# --- panel: face with three raised dial surrounds, 35 mm deep top edge that disappears under the radio
p=box(-103.5,103.5,-31,31.6,F0-2.2,F0)+box(-103.5,103.5,29.6,31.6,F0-35,F0)+box(-103.5,103.5,-31,-29.2,F0-14,F0)+box(-103.5,-101.7,-31,31.6,F0-14,F0)+box(101.7,103.5,-31,31.6,F0-14,F0)
for k in K: p+=cone(29.9,28.3,k,0,F0,F0+2.6)
for k in K: p-=cyl(27.5,k,0,F0-3,F0+4)
p-=box(-48.6,-40.5,29,32,F0-12.2,F0-4.7)                                   # slot
p-=box(-103.6,-50,31.0,32,F0-35.1,F0-28); p-=box(-103.6,-50,31.35,32,F0-28,F0-23.5)      # stepped rear edge
p-=box(-39.5,-24.5,31.0,32,F0-28.5,F0-23.5); p-=box(-39.5,-24.5,31.3,32,F0-32.5,F0-28.5)
p-=box(-10,26,31.0,32,F0-26.5,F0-22.5); p-=box(26,33.5,28,32,F0-28,F0-22); p-=box(37,103.6,31.0,32,F0-35.1,F0-27.5)
for a,b in((-82,-70),(13,24)): p-=box(a,b,29,32,F0-35.1,F0-34)
p=p.solids()[0]; e=[q for q in p.edges().filter_by(Axis.X) if abs(q.center().Y-31.6)<.01 and abs(q.center().Z-F0)<.01]; p=p.fillet(.8,e) if e else p
PIN=[(s*32.6-(3 if s<0 else -3),y) for s in(1,-1) for y in(26.3,-21)]
for x,y in PIN: p=p-cyl(1.9,x,y,F0-.7,F0+1); p=p+Pos(x,y,F0-.7)*Sphere(.85)
put('heater_control_panel',p,'1d1e20')
# --- yellow label with the readable part of its print
lb=Pos(9.5,31.6,F0-12)*Rot(-90,0,0)*extrude(RectangleRounded(89,20,1.6),.12); 
def txt(s,h,x,z): return Pos(x,31.73,F0+z)*Rot(-90,0,0)*Rot(0,0,180)*extrude(Text(s,h,font_path='rc700.ttf',align=(Align.CENTER,Align.CENTER)),.06)
tt=[s for a in((('MADE IN GERMANY',6.4,15,-16.8),('64. 614. 41. 002  |  8 397 7',4.4,14,-9.0))) for s in txt(*a).solids()]
put('heater_control_label',lb,'f2e400'); put('heater_control_label_print',[s for s in tt],'191919')
# --- pale base behind it
b=box(-101,101,-28.8,29.2,-19.5,-17)+box(-101,101,27.2,29.2,-46.5,-17)+box(-101,101,-28.8,-27,-32,-17)+box(-101,-99,-28.8,29.2,-46.5,-17)+box(99,101,-28.8,29.2,-46.5,-17)
b+=box(-101,-50,29.2,31.0,-46.8,-45.0)+box(-24,8,29.2,31.0,-46.8,-45.0)+box(26,99,29.2,31.0,-46.8,-45.0)
for x in(-32.6,32.6): b+=box(x-.9,x+.9,-28.8,29.2,-44,-17)
b+=box(-101,34,-28.8,29.2,-46.5,-44.5)       # rear wall carries the two drums
for k in(-65.2,0): b+=cyl(7,k,0,-50,-17); b-=cyl(3.2,k,0,-55,-10)
for k in(-65.2,0):
    for a in range(45,360,90): b-=cyl(6,k+18*cos(rd(a)),18*sin(rd(a)),-47,-44)
b-=cyl(17.2,65.2,0,-20,-16)
BX,BY=-32.6,17.
b-=cyl(4.0,BX,BY-3,-50,-10); b-=box(BX-5,BX+5,BY-9,BY+3,-50,-20)
b=sorted(b.solids(),key=lambda s:-s.volume)[0]; put('heater_control_base',[b],'e9e5d6')
# --- cable drums: open cups, 62 mm across, seen white behind the panel
D=[]
for k,L in((-65.2,(116,64)),(0,(90,))):
    d=cyl(31,k,0,-61.5,-50.2)-cyl(28.4,k,0,-59.3,-50)+cyl(6,k,0,-61.5,-50.2)+cyl(2.9,k,0,-52,-12.6)
    d-=Pos(k,0,-55.8)*(Torus(31.6,1.5))
    for a in range(0,360,60): d+=Pos(k,0,0)*Rot(0,0,a)*box(5,29,-.8,.8,-59.5,-54.5)
    for a in L: x,y=k+25*cos(rd(a)),25*sin(rd(a)); d+=cyl(2.2,x,y,-67,-61); d+=cyl(3.2,x,y,-68,-66.8)
    D.append(sorted(d.solids(),key=lambda s:-s.volume)[0])
put('heater_control_drums',D,'f0efe8')
# --- bulb socket and wedge bulb
z0=-18.5; by=BY-3
s=cyl(3.5,BX,by,z0-10.5,z0)-cyl(2.75,BX,by,z0-8,z0+1)+cyl(3.9,BX,by,z0-11.6,z0-10.3)+box(BX-3.8,BX+3.8,by-2.9,by+2.9,z0-24,z0-11.5)+box(BX-3.1,BX+3.1,by-2.2,by+3.6,z0-21.5,z0-13)+box(BX-3.1,BX+3.1,by-2.3,by+2.3,z0-29,z0-24)
s-=box(BX-1.6,BX+1.6,by+2.4,by+4.2,z0-8.6,z0-1.6); s-=box(BX-3.2,BX-2.6,by-1,by+1,z0-29.1,z0-22); 
for q in(-1.2,1.2): s-=cyl(.8,BX+q*1.2,by,z0-30,z0-25)
put('heater_control_bulb_socket',[sorted(s.solids(),key=lambda t:-t.volume)[0]],'202124')
g=cyl(2.5,BX,by,z0-4.8,z0+4.6)+Pos(BX,by,z0+4.6)*Sphere(2.5)+box(BX-2.5,BX+2.5,by-.9,by+.9,z0-7.4,z0-4.6); g=g-(cyl(2.1,BX,by,z0-3.6,z0+4.6)+Pos(BX,by,z0+4.6)*Sphere(2.1)); put('heater_control_bulb',[sorted(g.solids(),key=lambda t:-t.volume)[0]],'dfe6e8')
W=[cyl(.14,BX+q,by,z0-3.7,z0+4.4) for q in(-1,1)]+[Pos(BX,by,z0+1)*Sphere(.75)]+[Pos(BX,by,z0+4.4)*Rot(0,90,0)*Cylinder(.14,2.2)]; w=W[0]
for q in W[1:]: w=w+q
w=w+Pos(BX,by,z0+1)*Rot(0,90,0)*Cylinder(.14,2.1); put('heater_control_filament',w.solids(),'b98a4a')
if __name__=='__main__':
    import json
    for k,(s,c) in O.items():
        C=Compound(s); export_step(C,f'h6/{k}.step'); export_stl(C,f'h6/{k}.stl',tolerance=.03,angular_tolerance=.2); m=trimesh.load(f'h6/{k}.stl'); print(k,len(s),all(q.is_valid for q in s),m.is_watertight,m.bounds.round(0).tolist()); m.apply_translation([0,26,-4]); m.export(f'n6/{k}.stl')
    json.dump({k:c for k,(s,c) in O.items()},open('h6/col.json','w'))
