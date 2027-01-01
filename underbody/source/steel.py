"""Rear floor steel and brackets from BMW's parts drawings: rear side members, side floor panels, inner side panels, muffler brackets, shock tower brace, shift arm bracket."""
from lib import *
from body import SM
from shapely.geometry import LineString
B='Underbody'; ST_='#b5a44c'
BP='https://www.bmwpartsdeal.com/parts-list/1999-bmw-z3_m-coupe_e36/'
FD='shape from the BMW parts drawing '+BP+'bodywork/floor_panel_trunk_wheel_housing_rear.html'
FIT='; size and place fitted between the parts around it'
def strip(p,t,a,b,plane='XZ',r=0):
    """bent sheet: a polyline of thickness t, run from a to b square to the plane"""
    g=LineString(p).buffer(t/2,cap_style=2,join_style=2); return poly(list(g.exterior.coords)[:-1],a,b,0,plane)
def spots(P,z0,z1,r=2.6): return [cyl((x,y,z0),(x,y,z1),r) for x,y in P]
@part('rear_side_member','Rear side member',B,True,ST_,SM,'detailed',FD+FIT+'; bumper bolts 844 mm apart as in the body alignment sheet')
def rsm():
    x0,x1=446,536; lo=lambda d:[(2135-d*0,392+d),(2222,392+d)]+[(2222+44*math.sin(a),428.4+d*.8-36.4*math.cos(a)) for a in np.linspace(.25,math.pi/2,7)]+[(2604,428.4+d*.8)]+[(2604+92*math.sin(a),334+d+94.4*math.cos(a)) for a in np.linspace(.2,math.pi/2,8)]+[(3060,334+d)]
    o=poly(lo(0)+[(3060,433.7),(2135,433.7)],x0,x1,0,'YZ'); i=poly([(2100,393.6)]+lo(1.6)[1:-1]+[(3070,335.6),(3070,450),(2100,450)],x0+1.6,x1-1.6,0,'YZ')
    s=o.cut(i)
    s=fuse(s,box(428,2135,432.1,x0+1,3022,433.7),box(x1-1,2135,432.1,552,2398,433.7),box(x1-1,2398,432.1,545,3022,433.7))
    # stiffening beads, gusset behind the arch, end plate for the bumper carrier
    s=fuse(s,box(484,2720,331.6,498,2990,335,1.4,'|Z'),poly([(2690,335),(2760,335),(2690,395)],x1-1.7,x1+.0,0,'YZ'),strip([(x0+1,337),(x0+1,420)],1.6,2700,2760),
        poly([(400,352),(420,318),(556,318),(566,345),(566,433.6),(400,433.6)],3060,3063,0,'XZ').cut(poly([(462,350),(520,350),(520,418),(462,418)],3050,3070,8,'XZ')),strip([(3060,319.5),(3050,319.5)],1.6,430,546,'YZ'))
    s=s.cut(box(390,3050,397.5,440.6,3070,440),cyl((531.3,2488.3,300),(531.3,2488.3,470),36.5),box(494.5,2428,300,600,2552,470),*[cyl((x,3050,z),(x,3070,z),5.5) for x,z in((422,372),(552,372),(422,410),(552,410))],*[cyl((491,y,320),(491,y,345),7) for y in(2712,3010)])
    s=fuse(s,box(493,2424,428.6,494.6,2556,433.7),*spots([(437,y) for y in range(2160,3020,60)],431.2,432.4))
    return max(s.Solids(),key=lambda q:q.Volume())
@part('trunk_side_panel','Side floor panel behind the wheel',B,True,ST_,SM,'detailed',FD+FIT)
def tsp():
    t=1.5; y0,y1=2832,3056
    prof=[(547,430),(566,430),(566,414),(588,414),(588,433),(604,433),(613,352),(690,352),(694,368)]   # channel on the rail, ribbed wall, cup floor
    s=strip(prof,t,y0,y1)
    r=[]
    for y in range(2862,3040,30): r.append(poly([(600.5,431),(604.5,431),(613,354),(608,354)],y-5,y+5,0,'XZ'))           # upright ribs
    for y in range(2850,3050,28): r+=[cyl((556,y,430.5),(556,y,431.6),2.6),cyl((596,y,433.5),(596,y,434.6),2.6)]
    r+=[ring((652,2930,351),(652,2930,356),30,22),box(630,2880,351.6,686,2882,360),box(630,2980,351.6,686,2982,360)]
    r+=[box(566,2905,413,588,2925,417,1.5,'|Z'),cyl((577,2870,413),(577,2870,424),6)]
    tail=poly([(547,356),(664,356),(682,440),(674,520),(560,560),(547,540)],y1-1,y1+.6,0,'XZ')
    tail=tail.cut(cyl((622,3040,478),(622,3070,478),30),cyl((572,3040,520),(572,3070,520),7),cyl((664,3040,440),(664,3070,440),5))
    r+=[tail,ring((622,3050,478),(622,3056.5,478),34,30),strip([(660,372),(673,440),(666,508)],6,3052,3056.4),strip([(562,556),(674,517)],1.5,3044,3056.4)]
    s=fuse(s,*r).cut(cyl((652,2930,340),(652,2930,360),21.9),cyl((0,0,0),(1,0,0),.1))
    return s.cut(cyl((500,2459,316),(800,2459,316),376)) if 0 else s
@part('rear_side_panel_inner','Inner side panel behind the wheel housing',B,True,ST_,SM,'detailed',FD+FIT)
def rsi():
    c=(2459,316); arc=[(c[0]+349*math.sin(a),c[1]+349*math.cos(a)) for a in np.radians(np.linspace(8,88,18))]
    P=[(2480,665),(2480,742),(2520,786),(2900,790),(2952,742),(2962,620),(2930,520),(2905,436),(2850,436)]+arc[::-1]
    x=602; s=poly(P,x,x+1.5,0,'YZ')
    w=[poly([(2590,690),(2690,690),(2670,752),(2600,752)],x-5,x+5,12,'YZ'),poly([(2772,560),(2880,560),(2890,680),(2800,680)],x-5,x+5,14,'YZ'),cyl((x-5,2740,725),(x+5,2740,725),9),cyl((x-5,2850,720),(x+5,2850,720),16)]
    g=[strip([(2481,743),(2520,785.5),(2900,789.5),(2951.5,742)],1.5,x,x+16,'YZ'),strip([(2951.5,742),(2961.2,620),(2929.5,520),(2904.5,436)],1.5,x,x+12,'YZ')]
    inn=LineString([(c[0]+372*math.sin(a),c[1]+372*math.cos(a)) for a in np.radians(np.linspace(14,72,24))]).buffer(5,cap_style=1); g.append(poly(list(inn.exterior.coords)[::3],x-3.5,x+.5,0,'YZ'))
    for q in([(2590,690),(2690,690),(2670,752),(2600,752)],[(2772,560),(2880,560),(2890,680),(2800,680)]):
        a=np.array(q,float); m=a.mean(0); o=m+(a-m)*1.14; g.append(poly(o,x-3,x+.5,14,'YZ').cut(poly(q,x-6,x+5,12,'YZ')))
    s=fuse(s,*g).cut(*w); return max(s.Solids(),key=lambda q:q.Volume())
@part('shock_tower_brace_rear','Reinforcement over the rear damper mount',B,True,ST_,SM,'approximate',FD+'; outline simplified, and set over the damper mount it carries')
def stb():
    s=box(468,2380,711,598,2500,712.8); s=tryfil(s,14,lambda w:w.edges('|Z'))
    s=fuse(s,box(596.4,2384,640,598,2496,712.8),poly([(520,712),(598,712),(598,650)],2394,2395.8,0,'XZ'),poly([(520,712),(598,712),(598,650)],2484.2,2486,0,'XZ'),ring((502,2433,711),(502,2433,717),27,23.5))
    return s.cut(cyl((502,2433,700),(502,2433,720),23.5),cyl((560,2420,700),(560,2420,720),5.5),cyl((560,2460,700),(560,2460,720),5.5),*[cyl((590,y,670),(602,y,670),4.5) for y in(2415,2465)])
@part('muffler_bracket_inner','Muffler bracket on the floor, inner',B,True,ST_,SM,'detailed',FD+FIT)
def mbi():
    s=[strip([(116,417),(116,406),(148,406),(148,413)],1.6,2696,2824)]
    for y in(2700,2788): s.append(box(147.2,y,405.4,148.8,y+30,433.7))        # upright tabs up to the floor
    s+=[box(115.2,2716,405.4,116.8,2736,433.7),box(147.5,2700,432.1,151.6,2730,433.7),box(147.5,2788,432.1,151.6,2818,433.7)]
    s.append(poly([(129,2745),(135,2745),(135,2775),(129,2775)],405.6,409.2,2.8))
    return fuse(*s).cut(*[cyl((132,y,400),(132,y,412),4.4) for y in(2726,2794)])
@part('muffler_bracket_outer','Muffler bracket on the floor, outer',B,True,ST_,SM,'detailed',FD+FIT)
def mbo():
    s=[strip([(2998,418),(2998,412),(3021,412),(3021,418)],1.6,304,398,'YZ')]
    for x in(304,384): s+=[strip([(x,412.4),(x-4,424),(x-4,432.9),(x+14,432.9)] if x<350 else [(398,412.4),(402,424),(402,432.9),(384,432.9)],1.6,2999,3020)]
    s+=[cyl((x,3009.5,411.5),(x,3009.5,394),4) for x in(322,380)]
    return fuse(*s)
@part('shift_arm_bracket','Tunnel bracket for the shifting arm',B,False,ST_,SM,'detailed',FD+FIT)
def sab():
    # arched cross bracket under the tunnel roof, two feet on the tunnel sides, opening for the arm's rubber bush
    import tunnel
    y0,y1=1364,1410; T=lambda g:tunnel.body(g,1356,1418,260.)
    s=T(9.1).cut(T(24)).intersect(box(-300,y0,302,300,y1,600)); s=s.cut(T(11.1).intersect(box(-300,y0+1.8,200,300,y1-1.8,600)).cut(box(-24,y0,366,24,y1,600)))
    s=fuse(s,box(-24,y0,365.5,24,y1,tunnel.rise([(0.,1387.,402.)])[0]+400,4,'|Y')).cut(box(-20,y0-1,402,20,y1-2,tunnel.rise([(0.,1387.,402.)])[0]+397.5),cyl((0,y0-5,384),(0,y1+5,384),15.4))
    return max(s.Solids(),key=lambda q:q.Volume())
# ---- small welded brackets of the rear floor: shapes from the parts drawing, places not given anywhere
NP='; its exact place is not given in any drawing, so it is set where its shape and neighbors fit'
@part('carrier_mount_support_rear','Support shell at the rear axle carrier mount',B,True,ST_,SM,'approximate',FD+NP)
def cms():
    s=ring((612,2009,344),(612,2009,432.8),40,38.3).cut(box(630,1950,330,700,2070,450)); s=fuse(s,box(571,1986,428.8,573.6,2032,432.8) if 0 else box(596,1960,430.8,628,1970.4,432.8,.6),box(596,2047.6,430.8,628,2058,432.8,.6),box(574,1990,352,580,2028,356) if 0 else box(571.2,1996,356,574.2,2022,420,1))
    return max(s.cut(cyl((560,2009,390),(590,2009,390),9)).Solids(),key=lambda q:q.Volume())
@part('sway_bar_support_rear','Support plate at the rear sway bar bracket',B,True,ST_,SM,'approximate',FD+NP)
def sbs():
    s=fuse(box(379,2578,427.2,404,2618,428.8),box(379,2578,427.2,404,2579.7,433.8),box(379,2616.3,427.2,404,2618,433.8),box(402.4,2578,427.2,404,2618,431)); return s.cut(cyl((390,2598,420),(390,2598,435),7))
@part('brake_pipe_bracket_rear','Welded bracket for the rear brake pipe',B,True,ST_,SM,'approximate',FD+NP)
def bpk():
    s=fuse(box(420,2470,397,445.8,2498,398.8),box(444,2470,397,445.8,2498,420),poly([(420,397),(445.8,397),(445.8,418)],2470,2471.7,0,'XZ'),poly([(420,397),(445.8,397),(445.8,418)],2496.3,2498,0,'XZ')); return s.cut(cyl((431,2484,390),(431,2484,400),4.5))
@part('fender_bracket_rear','Stepped bracket strip on the inner side panel',B,True,ST_,SM,'approximate',FD+NP)
def fbr():
    p=[(2600,791.2)]; 
    for i in range(3): p+=[(2614+i*22,791.2),(2618+i*22,796.2),(2622+i*22,791.2)] if i<3 else []
    s=strip(p+[(2680,791.2)],1.4,602,618,'YZ'); return s.cut(cyl((610,2606,785),(610,2606,800),3),cyl((610,2673,785),(610,2673,800),3))
@part('wheel_house_molded_part','Molded filler at the wheel housing',B,True,'#1b1c1e','plastic','approximate',FD+NP)
def whm(): return poly([(2596,470),(2608,470),(2610,488),(2632,498),(2632,510),(2604,502),(2596,492)],590,597.8,1.5,'YZ')
@part('incline_bracket_rear','Bracket for the inclination sensor',B,False,ST_,SM,'approximate',FD+NP)
def inb():
    s=fuse(box(380,2420,379,428,2421.6,433.8),box(380,2420,379,381.6,2430,433.8),box(426.4,2420,379,428,2430,433.8),box(376,2420,379,440,2448,380.6,2,'|Z'),box(380,2404,432.2,428,2421,433.8)); return s.cut(cyl((404,2436,370),(404,2436,390),5),cyl((404,2410,390),(404,2430,390),6))
@part('unit_support_bracket_rear','Bent support strip on the floor',B,False,ST_,SM,'approximate',FD+NP)
def usb():
    s=strip([(-70,425),(-38,425),(-32,431),(32,431),(38,425),(70,425)],1.8,2150,2172); return s.cut(*[cyl((x,2161,415),(x,2161,440),4.5) for x in(-55,0,55)])
@part('latch_bracket_support','Support plate for the center latching bracket',B,False,ST_,SM,'approximate',FD+NP)
def lbs():
    s=fuse(box(-60,3166,452,60,3167.6,498),box(-60,3166,496.4,60,3174,498),box(58.4,3166,452,60,3184,484),cyl((61,3184,452),(61,3184,484),3)); return s.cut(box(-20,3160,470,-10,3170,480),box(4,3160,470,14,3170,480))
