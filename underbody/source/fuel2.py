"""Fuel filter, valve unit, tank pipes and vapor canister, from BMW's parts drawings and photos."""
from lib import *
from steel import BP,strip,SM
F='Fuel system'; ZN='#a9adb0'; BL='#1b1c1e'
FP='shape from the BMW parts drawing and photos '+BP+'fuel_preparation_system/'
FS='shape from the BMW parts drawing '+BP+'fuel_supply/'
FX,FZ=291.,172.   # rear end triangulated in three photos from below: X 292, Y 1150, Z 174
def clampy(x,y,z,r,w=9):
    s=ring((x,y-w/2,z),(x,y+w/2,z),r+1.1,r); return fuse(s,box(x-7,y-w/2-1,z+r+.3,x+7,y+w/2+1,z+r+7.5,1.5),cyl((x-11,y,z+r+4),(x+9,y,z+r+4),3))
@part('fuel_filter','Fuel filter',F,False,'#c9ccce','aluminum','detailed',FP+'fuel_pipe_and_mounting_parts.html; 55 mm across; its rear end shows behind the left heat shield in three photos from below')
def ff():
    s=lathe([(0,-268),(4,-268),(4.9,-265),(4.9,-261),(4,-259),(4,-250),(9,-248),(24,-246),(27.5,-242),(27.5,-20),(26.4,-17),(26.4,-12),(27.5,-9),(24,-4),(9,-2),(4,0),(4,9),(4.9,11),(4.9,15),(4,18),(0,18)],(0,0,0),'y').translate(V(FX,1140,FZ))
    return s.cut(cyl((FX,1150,FZ),(FX,1170,FZ),2.6),cyl((FX,860,FZ),(FX,885,FZ),2.6))
@part('fuel_filter_band','Rubber band of the fuel filter',F,False,BL,'rubber','detailed',FP+'fuel_pipe_and_mounting_parts.html')
def ffb(): return ring((FX,946,FZ),(FX,1042,FZ),31,27.6).cut(*[ring((FX,y,FZ),(FX,y+2,FZ),40,30.3) for y in(960,1026)])
@part('fuel_filter_bracket','Bracket of the fuel filter',F,False,'#3a3d40','steel','detailed',FP+'fuel_pipe_and_mounting_parts.html; bolted up into its recess in the floor')
def ffk():
    s=fuse(ring((FX,970,FZ),(FX,1018,FZ),32.8,31.1),ring((FX,988,FZ),(FX,1000,FZ),34.2,31.5)).cut(box(FX-60,960,FZ-60,FX-6,1030,FZ-20))
    s=fuse(s,box(FX-24,966,FZ+31.5,FX+24,1022,FZ+33.6,.8),box(FX-8,984,FZ-35,FX-5.6,1006,FZ-28))
    return max(s.Solids(),key=lambda q:q.Volume()).cut(*[cyl((FX+a,y,FZ+25),(FX+a,y,FZ+40),4.4) for a,y in((-16,976),(16,1012))])
@part('fuel_valve_unit','Fuel changeover valve with pressure regulator',F,False,'#8d9194','aluminum and plastic','detailed',FP+'fuel_changeover_valve_and_pressure_regulator.html; place ahead of the filter estimated')
def fvu():
    x,y,z=214,512,250
    s=[box(x-19,y-34,z-8,x+19,y+26,z+12),box(x-17,y-70,z-6,x+17,y-33,z+26),cyl((x,y,z-52),(x,y,z-8),20),cyl((x,y,z-26),(x,y,z-22),22.5),cyl((x,y,z-58),(x,y,z-50),7),cyl((x,y,z+10),(x,y,z+17),13),cyl((x,y,z+16),(x,y,z+24),7)]
    s+=[box(x-32,y+4,z+2.3,x+32,y+20,z+5.3),box(x-9,y-86,z+4,x+9,y-68,z+18)]
    for q in(-9,9): s+=[cyl((x+q,y+20,z+2),(x+q,y+46,z+2),4),cyl((x+q,y+38,z+2),(x+q,y+42,z+2),4.9)]
    s+=[cyl((x-16,y-10,z+2),(x-44,y-10,z+2),4),cyl((x-37,y-10,z+2),(x-41,y-10,z+2),4.9)]
    return fuse(*s).cut(*[cyl((x+q,y+12,z-5),(x+q,y+12,z+10),3.3) for q in(-27,27)])
@part('fuel_valve_cover','Cover under the fuel changeover valve',F,False,'#3a3d40','steel','detailed',FP+'fuel_changeover_valve_and_pressure_regulator.html')
def fvc():
    s=strip([(249,262),(249,206),(232,186),(180,186),(168,206),(168,238)],1.5,446,566)
    s=fuse(s,box(168,490,236.5,176,506,238,.6) if 0 else box(152,470,236.6,168.7,486,238.1),box(152,530,236.6,168.7,546,238.1),*[box(190+i*14,460,184,194+i*14,552,186,.8,'|Y') for i in range(3)])
    return s.cut(*[cyl((158,y,230),(158,y,245),3) for y in(478,538)],*[cyl((240,y,250),(260,y,250),3.2) for y in(462,550)])
@part('fuel_filter_hoses','Fuel hoses at the filter with clamps',F,False,BL,'rubber','approximate',FP+'fuel_pipe_and_mounting_parts.html; bends fitted between filter, valve unit and floor lines')
def ffh():
    a=tube([(FX,562,FZ),(FX,566,FZ),(FX,582,FZ)],7,5,4.05) if 0 else ring((FX+4.6,549,FZ+12),(FX+4.6,550,FZ+12),1,.5)
    h=[tube([(223,540,252),(223,560,252),(240,640,206),(FX-6,800,176),(FX,868,FZ),(FX,890,FZ)],7,30,4.05),tube([(205,540,252),(205,560,252),(214,640,190),(258,790,176),(316,880,171),(326,900,171)],6.5,24,4.05),tube([(FX,1146,FZ),(FX,1166,FZ),(FX-1,1182,184),(FX-2,1202,171),(285,1218,171)],7,12,4.05)]
    return group(*h,clampy(FX,1150,FZ,7.05),clampy(FX,884,FZ,7.05),clampy(223,548,252,7.05),clampy(205,548,252,7.05))
many('fuel_filter_hoses',7)
@part('fuel_tank_pipes','Pipe set at the front of the tank',F,False,'#2b2d30','plastic','approximate',FS+'fuel_tank_mounting_parts.html; run fitted between bulkhead and tank, the ends over the tank are hidden')
def ftp():
    q=[]; from drive2 import YF; y=lambda z:max(1848.6,YF(z)-9)      # behind the wall, between it and the tank; up over the tunnel only where the wall is still square
    for x,z,e in((246,372,-330),(261,381,-374)):
        d=(z-372)/9*9; q.append(fuse(tube([(x,1809,170),(x,1822,172),(x,1840,190),(x,y(225),225),(x,y(262),262),(x,y(292+d),292+d),(x-18,y(300+d),300+d),(136-d,y(300+d),300+d),(118-d,y(318+d),318+d),(118-d,y(z-14),z-14),(104-d,y(z),z),(-104+d,y(z),z),(-118+d,y(z-14),z-14),(-118+d,y(318+d),318+d),(-136+d,y(300+d),300+d),(e,y(300+d),300+d)],2.7,6),cyl((e-11,y(300+d),300+d),(e+1,y(300+d),300+d),3.7)))
    return group(*q)
many('fuel_tank_pipes',2)
@part('fuel_tank_pads','Foam pads on the tank',F,False,'#2a2b2d','foam','detailed','100 x 25 mm pads from the BMW parts list '+BP+'fuel_supply/fuel_tank_mounting_parts.html, pressed together between the tank and the sloped wall behind the seats, as in the part photo; places estimated')
def ftd():
    from drive2 import onface,YF
    return group(*[onface(box(-50,-12.5,.3,50,12.5,11,1,'|Z'),(x,YF(z),z)) for x,z in((-480,300),(-480,505),(-165,505),(-60,500),(80,500),(250,505),(390,300),(390,505))])
many('fuel_tank_pads',8)
@part('fuel_filler_cap','Fuel filler cap with seal',F,False,BL,'plastic','detailed',FS+'fuel_tank_mounting_parts.html; set on the end of the filler pipe')
def ffc():
    p=np.array((-752,2068,640.)); d=np.array((-36.,-6,70)); d/=np.linalg.norm(d); g=lambda t:tuple(p+d*t); w=W(cq.Plane(g(6),(0,1,0),tuple(d))).rect(46,11).extrude(13).edges('|(%f,%f,%f)'%tuple(d)).fillet(4).val()
    kn=[cyl(tuple(np.array(g(.6))+a),tuple(np.array(g(6))+a),2.2) for a in [math.cos(t)*np.cross(d,(0,1,0))*28+math.sin(t)*np.array((0,28,0)) for t in np.linspace(0,2*math.pi,24,endpoint=False)]]
    return fuse(cyl(g(.3),g(6.4),28.5),cyl(g(6),g(8),28,24),w,*kn)
# vapor canister behind the right rear wheel
CN=FP.replace('photos','photo')+'activated_carbon_filter.html' if 0 else 'shape from the BMW parts drawing and photo '+BP+'fuel_supply/activated_charcoal_filter_mounting_parts.html; behind the right rear wheel, exact place estimated'
@part('vapor_canister','Activated charcoal canister with shut-off valve',F,False,'#26292c','plastic','detailed',CN)
def vca():
    a=poly([(2838,226),(2838,340),(2862,344),(3000,318),(3034,300),(3034,262),(3004,238),(2866,222)],-690,-574,0,'YZ'); a=tryfil(a,9,lambda w:w.edges('|X')); a=tryfil(a,5,lambda w:w.faces('<X or >X').edges())
    s=[a,poly([(2834,223),(2846,223),(2846,343),(2834,343)],-693,-571,4,'YZ')]
    for z0,z1 in((252,250),(280,277),(308,302)): s+=[box(-574.8,2856,z0-2,-571.8,2996,z0+2)]
    s+=[box(-634,2850,338,-628,2990,347).intersect(box(-700,2800,300,-500,2990,344.5)),box(-650,2900,339,-614,2920,346,2)]
    s+=[cyl((-588,3030,300),(-588,3052,300),7),cyl((-588,3044,300),(-588,3048,300),8.4),cyl((-610,3026,300),(-610,3052,300),7),cyl((-610,3044,300),(-610,3048,300),8.4)]
    s+=[cyl((-598,3016,270),(-598,3052,270),15),cyl((-598,3050,270),(-598,3058,270),11),box(-611,3034,252,-585,3048,262,2),box(-614,2960,231,-580,3030,234,4,'|Z'),box(-603,2990,228,-593,3022,262),box(-574,2905,318,-556,2935,321,2,'|Z')]
    s=fuse(*s).cut(poly([(-720,2700),(-720,3100),(-627,3100),(-627,3050),(-684,2894),(-694,2700)],200,360),poly([(-720,200),(-720,268),(-686,268),(-634,214),(-634,200)],2800,3100,0,'XZ')); return max(s.Solids(),key=lambda q:q.Volume()).cut(cyl((-588,3040,300),(-588,3060,300),4.6),cyl((-610,3040,300),(-610,3060,300),4.6),cyl((-564,2920,310),(-564,2920,330),3.4))
@part('vapor_canister_strap','Clamping strap of the canister',F,False,'#3a3d40','steel','detailed',CN)
def vcs():
    y0,y1=2938,2962; s=strip([(-712,349.7),(-669.5,349.7),(-669.5,249.6),(-641,220.5),(-570.4,220.5),(-565.5,226),(-565.5,349.7),(-551,349.7)],1.6,y0,y1); return s.cut(cyl((-558,2950,340),(-558,2950,360),3.4),cyl((-705,2950,340),(-705,2950,360),3.4))
@part('vapor_canister_pads','Foam strips under the canister strap',F,False,'#2a2b2d','foam','detailed',CN)
def vcp(): return group(box(-680,2939,221.4,-590,2961,223.4) if 0 else box(-668.6,2939,262,-666.2,2944,325),box(-571.6,2939,250,-566.5,2961,320))
many('vapor_canister_pads',2)
@part('vapor_canister_pipe','Vent pipe of the canister',F,False,'#2b2d30','plastic','approximate',CN+'; run to the filler neck estimated')
def vcv():
    s=tube([(-588,3049,300),(-588,3062,300),(-556,3064,300) if 0 else (-570,3064,302),(-556.5,3040,306),(-556.5,2830,340),(-572,2780,400),(-576,2700,520),(-578,2560,606),(-578,2140,606),(-590,2110,640),(-600,2090,700)],4.4,14); return s
