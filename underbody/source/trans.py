"""Clutch, its hydraulics, and the shifter linkage under the floor, from BMW's parts drawings and photos."""
from lib import *
from drive2 import GX,GZ,D
from steel import BP,strip,SM
ZN='#a9adb0'; CD='shape from the BMW parts drawing '+BP+'clutch/clutch.html'
SD='shape from the BMW parts drawing and photos '+BP+'gearshift/gearshift_mechanical_transmission.html; ends set by the gearbox, the shift lever and the tunnel bracket'
HD='shape from the BMW parts drawing and photo '+BP+'clutch/clutch_control.html'
DY=39.   # clutch parts are drawn 39 mm further forward and moved back here onto the engine set's flywheel: friction face at Y 464.9
A=lambda s:s.translate(V(GX,DY,GZ))
def ann(y0,y1,ro,ri): return ring((0,y0,0),(0,y1,0),ro,ri)
def pol(r,a,y): a=math.radians(a); return (r*math.cos(a),y,r*math.sin(a))
@part('clutch_disc','Clutch disc, 240 mm',D,False,'#6b6660','friction lining and steel','detailed',CD+'; 240 mm from the parts list')
def cdisc():
    s=fuse(ann(426.1,429.6,120,79),ann(431,434.6,120,79),ann(429.5,431.1,119,60),ann(428.2,432.4,72,18),ann(421.5,441,24,14.6))
    c=[cyl(pol(r,a+q*7.5,420),pol(r,a+q*7.5,440),2.6) for a in range(0,360,30) for r,q in((90,0),(109,1))]
    w=[box(-15,420,43,15,440,56).rotate(V(0,0,0),V(0,1,0),k*60) for k in range(6)]
    s=s.cut(*c,*w)
    for k in range(6):
        z=49.5; t=[]
        for i in range(6): t.append(ring((-14.2+i*4.9,430.3,z),(-11.2+i*4.9,430.3,z),6.6,3.2))
        t.append(cyl((-15.5,430.3,z),(15.5,430.3,z),3.4)); s=s.fuse(*[x.rotate(V(0,0,0),V(0,1,0),k*60) for x in t])
    s=s.fuse(*[box(-1.9,421.5,12.4,1.9,441,16).rotate(V(0,0,0),V(0,1,0),k*36) for k in range(10)]); s=s.fuse(*[cyl(pol(66,a,427.4),pol(66,a,433.2),3) for a in range(0,360,30)])
    s=max(s.Solids(),key=lambda q:q.Volume()); return A(s)
@part('clutch_pressure_plate','Clutch pressure plate with diaphragm spring',D,False,'#8c8f92','steel and cast iron','detailed',CD)
def cpp():
    pr=ann(435,448,119.8,80)
    # six bolts on the engine set's 255 mm circle; the wall is dished around their heads and the rim is cut away between the pairs
    cov=lathe([(133.5,425.5),(133.5,428.6),(124.6,428.6),(121.6,455),(74,460.5),(72,458),(118.8,452.6),(121.4,425.5)],(0,0,0),'y')
    gap=[poly([(0,0)]+[(200*math.cos(u),200*math.sin(u)) for u in np.radians(np.linspace(a-19,a+19,6))],420,430,0,'XZ').cut(cyl((0,410,0),(0,440,0),124.5)) for a in(0,120,240)]
    cov=cov.cut(*gap,*[cyl(pol(127.5,30+60*k,428.6),pol(127.5,30+60*k,439),7.2) for k in range(6)])
    f=lathe([(104,452.8),(104,455.2),(66,461),(24,463.4),(24,460.6),(66,458)],(0,0,0),'y')
    f=f.cut(*[box(-.9,440,20,.9,470,62).rotate(V(0,0,0),V(0,1,0),k*20+10) for k in range(18)],*[cyl(pol(62,k*20+100,440),pol(62,k*20+100,470),4.4) for k in range(18)])
    s=fuse(pr,cov,f,*[cyl(pol(98,k*40,447),pol(98,k*40,456),5) for k in range(9)],*[cyl(pol(79,k*40,455),pol(79,k*40,464),5.5) for k in range(9)])
    s=s.cut(*[cyl(pol(127.5,30+60*k,420),pol(127.5,30+60*k,432),4.2) for k in range(6)])
    return A(max(s.Solids(),key=lambda q:q.Volume()))
@part('clutch_bolts','Pressure plate bolts',D,False,ZN,'zinc plated steel','detailed',CD+'; six M8 bolts')
def cbo(): return group(*[A(fuse(*bolt(pol(127.5,30+60*k,428.65),(0,1,0),10,6,12))) for k in range(6)])
many('clutch_bolts',6)
@part('clutch_release_bearing','Clutch release bearing',D,False,'#7d8184','steel and plastic','detailed',CD)
def crb():
    s=lathe([(17.8,468),(30,466.4),(36.5,468),(36.5,482),(30,483.5),(28,484),(28,506),(17.8,506)],(0,0,0),'y')
    s=fuse(s,box(-8,484,27,8,487,34),box(-8,484,-34,8,487,-27)); s=s.cut(ann(465,467.6,26,22)); return A(s)
@part('clutch_fork','Clutch release fork',D,False,'#55585b','forged steel','detailed',CD)
def cfk():
    o=[(-100,0),(-96,9),(-60,24),(-34,39),(0,42),(34,39),(64,24),(110,8),(116,0)]; o=o+[(x,-z) for x,z in o[-2:0:-1]]
    b=poly(o,491,498,6,'XZ'); s=fuse(b,poly([(x*1.0 if abs(x)>90 else x,z) for x,z in o],490,492,6,'XZ').cut(poly([(x*.9,z*.8) for x,z in o],480,500,5,'XZ')),cyl((-88,491,0),(-88,503.4,0),10),cyl((106,489,0),(106,497,0),8))
    h=cq.Solid.extrudeLinear(Wire.makeEllipse(33,29.4,V(0,480,0),V(0,1,0),V(1,0,0)),[],V(0,40,0))
    s=s.cut(h,cq.Solid.makeSphere(7.2,V(-88,505,0),V(0,0,1),-90,90,360),cq.Solid.makeSphere(5,V(106,499.4,0),V(0,0,1),-90,90,360)); return A(max(s.Solids(),key=lambda q:q.Volume()))
@part('clutch_ball_pin','Ball pin of the release fork',D,False,'#b98a3c','brass','detailed',CD)
def cbp(): return A(fuse(lathe([(0,498.2),(4,499.2),(6.2,502),(6.9,505),(6.2,508.5),(7.5,511),(11,513.5),(11,516),(9.6,516),(9.6,517.4),(11,517.4),(11,522),(6,522),(6,540.2),(0,540.2)],(0,0,0),'y').translate(V(-88,0,0))))
@part('clutch_fork_clip','Spring clip on the release fork',D,False,ZN,'spring wire','detailed',CD)
def cfc():
    p=[(-88+9*math.cos(a),509.5,9*math.sin(a)) for a in np.linspace(.5,2*math.pi-.5,14)]; r=1.1
    q=[p[0],(-72,506,4),(-70,500.5,7),(-60,500.5,17)]; w=[tube(p,r,3),tube(q,r,3),tube([(-88+9*math.cos(-.5),509.5,9*math.sin(-.5)),(-72,506,-4),(-70,500.5,-7),(-60,500.5,-17)],r,3)]
    return A(max(fuse(*w,cq.Solid.makeSphere(r*1.05,V(*p[0]),V(0,0,1),-90,90,360),cq.Solid.makeSphere(r*1.05,V(*p[-1]),V(0,0,1),-90,90,360)).Solids(),key=lambda x:x.Volume()))
@part('gearbox_input_shaft','Gearbox input shaft and guide tube',D,False,ZN,'steel','approximate','sized from the clutch disc hub and release bearing that slide on it')
def gis():
    s=lathe([(0,371),(7.4,371),(7.4,381),(9,383),(11,416),(12.3,418),(12.3,470),(13,472),(13,480),(17.4,480),(17.4,532),(34,532),(34,540.2),(0,540.2)],(0,0,0),'y')
    return A(s.fuse(*[box(-1.8,419,11,1.8,470,14.4).rotate(V(0,0,0),V(0,1,0),k*36+18) for k in range(10)]))
# slave cylinder: axis from the fork's tip out through the bell's side
P0=np.array([GX+106,502.+DY,GZ]); DV=np.array([.42,.9075,0.]); DV/=np.linalg.norm(DV); at=lambda d,z=0,s=0:tuple(P0+DV*d+np.array([DV[1]*s,-DV[0]*s,z]))
def pl(d): return cq.Plane(at(d),(0,0,1),tuple(DV))
@part('clutch_slave_cylinder','Clutch slave cylinder with bleeder',D,False,'#4a4c4e','cast aluminum','detailed',HD)
def csl():
    s=[cyl(at(56),at(72),15.8),cyl(at(56),at(60),18),cyl(at(71),at(104),17.6),cyl(at(104),at(138),16,9)]
    s.append(W(pl(72)).placeSketch(cq.Sketch().polygon([(-32,8),(-7,17.6),(7,17.6),(32,8),(32,-8),(7,-17.6),(-7,-17.6),(-32,-8),(-32,8)]).push([(-28,0),(28,0)]).circle(9).reset().push([(0,0)]).circle(19).reset().clean()).extrude(8).val())
    s+=[cyl(at(116,0,-2),at(116,0,27),8.5),cyl(at(128,6),at(140,17),5),cyl(at(140,17),at(146,22.5),3.2),cyl(at(146,22.5),at(150,26.2),4)]
    s.append(cyl(at(1.5),at(58),3.6)); s.append(cq.Solid.makeSphere(4.4,V(*at(1.8)),V(0,0,1),-90,90,360))
    s=fuse(*s).cut(cyl(at(76,0,20),at(76,0,10),0.1),*[cyl(at(66,q*28),at(90,q*28),4.4) for q in(1,-1)],cyl(at(116,0,14),at(116,0,40),4)); return s
@part('clutch_slave_bolts','Slave cylinder nuts and studs',D,False,ZN,'zinc plated steel','detailed',HD)
def csb(): return group(*[fuse(*bolt(at(80.1,q*28),tuple(DV),13,7,20)) for q in(1,-1)])
many('clutch_slave_bolts',2)
CE=at(116,0,31)
@part('clutch_hose','Clutch hydraulic hose with fittings',D,False,'#17181a','rubber and steel','approximate',HD+'; run between its two ends estimated')
def chh():
    from line import L
    a=np.array(L(CE)); d=np.array(L(at(0,0,1)))-np.array(L(at(0))); b=a+d*18; P=[tuple(a-d*4),tuple(a+d*12),(181,608,306),(150,578,352),(178,541,392),(238,530,398),(238,505,398)]
    return fuse(tube(P,6.2,[14,24,22,20,14]),cyl(tuple(a-d*17),tuple(a+d*2),3.9),W(cq.Plane(tuple(a-d*3.8),(0,0,1),tuple(d))).polygon(6,17).extrude(9).val(),W('XZ',origin=(238,505,398)).polygon(6,17).extrude(9).val(),cyl((238,498,398),(238,494,398),4.6))
@part('clutch_pipe','Clutch hydraulic pipe with bracket',D,False,'#6d7074','coated steel tube','approximate',HD+'; run up to the pedals estimated')
def chp():
    s=[tube([(238,495,398),(238,472,398),(230,446,430),(236,440,520),(262,500,585),(262,556,585)],3,16),W('XZ',origin=(238,493.8,398)).polygon(6,14).extrude(11).val(),W('XZ',origin=(262,556,585)).polygon(6,14).extrude(9).val()]
    return fuse(*s)
# shifter linkage
@part('shift_arm','Shifting arm',D,False,'#9a9da0','cast aluminum','detailed',SD)
def sha():
    from line import L
    p=L((-3,826,446)); s=[cyl((p[0]-9,p[1],p[2]),(p[0]+9,p[1],p[2]),9.6)]
    s.append(rail([(p[0],p[1]+4,p[2]),(p[0],p[1]+26,p[2]-1.4),(-6,950,411),(-11,1180,389),(-14,1284,378)],20,12,60,2.5)); s.append(rail([(p[0],p[1]+26,p[2]-1.4),(-6,950,411),(-11,1180,389),(-12.5,1256,382)],7,17,60,1.5))
    s+=[cyl((-14,1303,366),(-14,1303,390),31),tube([(-14,1326,379),(-9,1342,385),(0,1356,388),(0,1410,388)],8,18)]
    s=fuse(*s).cut(cyl((-14,1303,360),(-14,1303,395),25.4),cyl((-26,p[1],p[2]),(20,p[1],p[2]),6.6)); return max(s.Solids(),key=lambda q:q.Volume())
@part('shift_arm_front_bush','Front bushing of the shifting arm',D,False,'#1b1c1e','rubber','detailed',SD)
def sfb(): return ring((-14,826,446),(8,826,446),6.5,4.2).fuse(ring((-14,826,446),(-12.1,826,446),9,4.2),ring((6.1,826,446),(8,826,446),9,4.2))
@part('shift_arm_pin','Bearing pin of the shifting arm, with its clip',D,False,ZN,'zinc plated steel','detailed',SD)
def sap(): return fuse(cyl((-28,826,446),(20,826,446),4),cyl((-28.5,826,446),(-26.6,826,446),8),box(-28.4,826,440,-26.8,850,452,2,'|X'),box(-28.4,846,440,-20,848,452),box(-28.4,858-10,443,-22,850,449))
@part('shift_arm_rear_bush','Rear bushing of the shifting arm',D,False,'#1b1c1e','rubber','detailed',SD)
def srb():
    s=fuse(cyl((0,1361,388),(0,1413,388),15.2),cyl((0,1359,388),(0,1363.8,388),15.2),cyl((0,1410.2,388),(0,1414,388),17.6)); return s.cut(cyl((0,1356,388),(0,1410.5,388),8.1),*[cyl((11.6*math.cos(a),1401,388+11.6*math.sin(a)),(11.6*math.cos(a),1421,388+11.6*math.sin(a)),2) for a in np.radians(range(0,360,60))])
@part('shift_lever_bearing','Ball bearing shell of the shift lever',D,False,'#e8e8e2','nylon','detailed',SD)
def slb():
    s=fuse(ring((-14,1303,367),(-14,1303,389),25.2,17),ring((-14,1303,388),(-14,1303,392),25.2,17),ring((-14,1303,390.05),(-14,1303,392),29,17)); s=s.cut(cq.Solid.makeSphere(20.3,V(-14,1303,378),V(0,0,1),-90,90,360))
    return s.cut(*[box(-15.2,1266,360,-12.8,1303-14,383).rotate(V(-14,1303,0),V(-14,1303,1),k*90+45) for k in range(4)])
@part('shift_lever_foot','Ball and foot of the shift lever',D,False,ZN,'steel','detailed',SD)
def slf():
    s=fuse(cq.Solid.makeSphere(20,V(-14,1303,378),V(0,0,1),-90,90,360),cyl((-14,1303,392),(-14,1303,395),12.9)).cut(box(-60,1226,389.2,60,1426,420)).cut(box(-50,1266,340,20,1336,361.9))
    s=fuse(s,cyl((-20,1303,366),(-38,1303,353),6),cyl((-46,1303,352),(-34,1303,352),9)); return s.cut(cyl((-60,1303,352),(-30,1303,352),4.7),cyl((-14,1303,391.8),(-14,1303,402),10.5) if 0 else cyl((0,0,0),(1,0,0),.1))
@part('shift_selector_rod','Selector rod between shift lever and gearbox',D,False,ZN,'steel','detailed',SD)
def ssr():
    from line import L
    a=L((0,914,419)); return tube([(-13,a[1],a[2]),(-30,a[1],a[2]),(-30,960,a[2]-4),(-56,1060,352),(-56,1303,352),(-30,1303,352)],4.6,9)
@part('shift_rod_joint','Selector rod joint with ring and pin',D,False,'#8a8468','steel','detailed',SD)
def srj():
    s=fuse(cyl((GX,884.2,419),(GX,898,419),11.6),cyl((GX,866,419),(GX,898,419),11.05) if 0 else cyl((GX,898,419),(GX,926,419),10.5),ring((GX,896,419),(GX,898.4,419),13,10)); s=fuse(s,cyl((-9.9+GX-3,914,419),(GX+11.5,914,419),7.4))
    return s.cut(cyl((-30,914,419),(20,914,419),4.75))
@part('shift_rod_washers','Washers and clips of the selector rod',D,False,'#d9c64a','plastic and spring steel','detailed',SD)
def srw():
    from line import L
    a=L((0,914,419))[1:]; return group(ring((-23,*a),(-21,*a),8,4.8),ring((-50.5,1303,352),(-47.2,1303,352),8.5,4.8),ring((-33.5,1303,352),(-32,1303,352),7.5,4.65).cut(box(-40,1299,340,-30,1307,352)))
many('shift_rod_washers',3)
