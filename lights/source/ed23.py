import re
def sub(f,L):
    s=open(f).read()
    for a,b in L:
        n=s.count(a); assert n>=1,(f,a[:60]); s=s.replace(a,b)
    open(f,'w').write(s)
sub('work/w/h2.py',[
('fl=YB(x,lo)-F(x,lo); fl=np.where(x>620,np.minimum(fl,np.interp(x,[620,660,722],[60,55,50])),fl);','fl=FB(np.clip(x,272,722))-F(x,lo); fl=np.where(x>684,np.interp(x,[684,722],[float(FB(684.)-F(684.,512.)),50.]),fl);'),
('def DEPTH(x,z):','FB=PC([272,290,306,318,327,340,370,402,425,445,458,470,490,520,555,580,600,627,650,684,722],[-640,-596,-552,-530,-527,-531,-539,-545,-544,-525,-509,-498,-489,-493,-499,-499,-477,-449,-431,-426,-405])   # rear edge of the cover along the floor: two zigzags, from two photos of removed lamps\ndef DEPTH(x,z):'),
('YTB=-352.','YTB=-374.'),
("'outer':(605.5,587.,-429.,-346.),'lower':(449.,536.,-498.,-404.)","'outer':(599.,591.,-429.,-353.),'lower':(451.,531.5,-498.,-411.)"),
('CLIP=[(431,1),(629,1),(359,0),(502,0),(645,0)]','CLIP=[(431,1),(629,1),(352,0),(498.5,0),(667,0)]\nCATCH={378.:-488.,526.:-447.}                                  # catches along the floor: x and depth\nZHB=-463.                                                   # rear rim of the high beam bowl')])
sub('work/w/h2_house.py',[
("for x_ in (394.,500.): y=float(YRF(x_)); Q.append(bxm(x_-9,x_+9,y-25,y-1,505.6,510.5)-bxm(x_-6.4,x_+6.4,y-22,y-11,500,520))",
 "for x_,y in CATCH.items(): Q.append(bxm(x_-15,x_+15,y-27,y+3,505.6,510.5)); Q.append(bxm(x_-15,x_+15,y-27,y+3,503.9,507)-bxm(x_-13,x_+13,y-25,y+1,503,505.6)); Q.append(bxm(x_-9.4,x_+9.4,y-23.4,y-8.6,503.9,507))"),
("[bxm(x_-5,x_+5,float(YRF(x_))-20.5,float(YRF(x_))-12.5,500,516) for x_ in (394.,500.)]","[bxm(x_-7.4,x_+7.4,y-21.4,y-10.6,500,516) for x_,y in CATCH.items()]"),
("for x_,z_,s in ((394.,603.5,1),(576.,601.,1),(394.,520.4,-1),(500.,520.4,-1)): y=float(YRF(x_)); G+=[bxm(x_-6,x_+6,y-20,y+8,","for x_,z_,s in ((394.,603.5,1),(576.,601.,1),(378.,520.4,-1),(526.,520.4,-1)): y=float(YRF(x_)) if s>0 else CATCH[x_]; G+=[bxm(x_-6,x_+6,y-20,float(YRF(x_))+8,"),
("t1=Polygon([(284,-549),(300,-535),(326,-523),(329,-490),(322,-484),(282,-508),(276,-517)]).difference(boxhole(300,-513,10.5,10.5))","t1=Polygon([(272,-560),(292,-556),(318,-530),(329,-506),(324,-490),(306,-498),(276,-524),(268,-535)]).difference(boxhole(290,-535,10.5,10.5))"),
("t2=Polygon([(588,-436),(624,-428),(622,-394),(614,-388),(598,-392),(592,-400)]); e2=np.asarray(boxhole(606,-405,11,12)","t2=Polygon([(603,-424),(639,-416),(637,-382),(629,-376),(613,-380),(607,-388)]); e2=np.asarray(boxhole(621,-394,11,12)"),
("Q.append(bxm(596,614,-440,-428,507,515))","Q.append(bxm(611,629,-436,-416,507,515))"),
("for a,b in SCREW: y=float(YW(a)); Q.append(cyy((a,b),6.2,5.2,y+1.,y+7.5)-cyy((a,b),3.4,3.4,y+3.,y+20))","for a,b in SCREW: y=float(YW(a)); e=BOSS(a); Q.append(cyy((a,b),6.6,5.2,y+1.,y+7.5+e)-cyy((a,b),3.4,3.4,y+3.+e,y+20+e))"),
("y=float(YW(x))+3.2; k=turnp([(0,-14)","y=float(YW(x))+3.2+BOSS(x); k=turnp([(0,-14)"),
("HOLE=[(HC","BOSS=lambda x:13. if x<650 else 0.                         # the boss nearest the low beam stands taller\nHOLE=[(HC"),
("cone(x,z,HC,46.,-472.,1.7)","cone(x,z,HC,46.,ZHB,1.7)"),
("zip(HOLE,(-472.,-410.))","zip(HOLE,(ZHB,-410.))"),
("('high',HOLE[0],-472.,30.4,YHV+17.),('low',HOLE[1],-410.,30.4,YLV+17.)","('high',HOLE[0],ZHB,30.4,ZHB+472.),('low',HOLE[1],-410.,30.4,0.)"),
("d=yh-3.-(y+9.4);","d=yh;"),("d*0-4.4","-4.4"),("(hr+.6,-3.2),(hr-2.2,-3.2),(hr-2.2,-5.2),(hr+2,-5.2)","(hr+.6,-3.2-d),(hr-2.2,-3.2-d),(hr-2.2,-5.2-d),(hr+2,-5.2-d)"),
("cyy((x+6,z+31),10.5,9.4,-466,-436)); Q.append(turnp([(0,0),(3.4,0),(2.4,1.8),(0,1.8)],(x+6,-436.2,z+31),40))","cyy((454.,562.),14.2,13.2,-470,-430)); Q.append(turnp([(0,0),(3.4,0),(2.4,1.8),(0,1.8)],(454.,-430.2,562.),40))"),
("z+24.6)); Q.append(turnz([(0,0),(10.4,0),(10.4,11.5),(9.4,13),(0,13)],(x,ye-22,z+21.)))","z+18.6)); Q.append(turnz([(0,0),(10.4,0),(10.4,11.5),(9.4,13),(0,13)],(x,ye-22,z+15.)))"),
("c=(x,ye-22,z+34.2)","c=(x,ye-22,z+28.2)"),
("],(480.,-431.,606.))","],(480.,-431.,600.5))"),("c=(480.,-431.,622.7)","c=(480.,-431.,617.2)"),
("for x_ in (352,364,376,478,490,502)","for x_ in (366,379,392,517.6,532.8)"),
("Q.append(((cyy(TB,30.5,23.6,yb-2.2,yb+16)+cyy(TB,23.6,21.8,yb+15.9,YTB+17))-(cyy(TB,28.,21.2,yb,yb+16.01)+cyy(TB,21.2,19.2,yb+16,YTB+18)))+(cyy(TB,30.5,30.5,yb-2.2,yb+.1)-prism(sq(B,2.2),-900,-150)))",
 "ye=YTB+17; hd=lambda o:[(0,-470),(40.-o,-470),(40.-o,yb-4)]+[(24.5-o+(15.5)*math.cos(t)**1.5,yb-4+22*math.sin(t)) for t in np.linspace(.1,math.pi/2,16)]+[(21.9-o,ye+(1 if o else 0)),(0,ye+(1 if o else 0))]; dm=[turnp(hd(o),(TB[0],0,TB[1]),160)^prism(sq(B.intersection(sbox(626,0,900,900)),o),-900,-150) for o in (0.,2.3)]; full=dm[1]-vol(B,-900.,lambda x,z:wall(x,z)-.1,2,2); Q.append(dm[0]-vol(B,-900.,wall,2,2)-dm[1])"),
("H=[cyy(TB,21.2,21.2,yb-40,yb+40),prism(disc(TB,27.5).intersection(sq(B,2.3)),yb-8,yb+4)","H=[dm[1],cyy(TB,19.2,19.2,yb+10,-300)"),
])
