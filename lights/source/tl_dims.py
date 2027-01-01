from lib import *
from h2 import fair,loop,inset
# opening in the painted body, traced from eight photo views (four cars' sides averaged left/right), mm, x and z of the left lamp
OPEN=fair(rnd(Polygon([(381.3,569.5),(382,599),(383.4,613),(385.2,632),(387,648),(389,659),(392,672),(396,680.5),(402,689),(410,696),(419,700),(430,701.3),(460,702.6),(480,703.8),(490,708),(497,715),(501,725),(503,745),(504.2,761.2),(530,761.4),(560,761.4),(590,760.9),(608,760),(626,758),(643,752.3),(659,743),(673,729),(684,714),(693,698),(701,680.5),(709,660),(717,638),(721.3,625),(725,611),(727.4,597),(727.6,585),(723,575.5),(713,570.2),(699,568.4),(654,568),(590,567.2),(525,567),(450,568.2)]),.6),3.)
SEAL=5.4                                                                                                                  # width of the black seal seen all round
L0=fair(rnd(sq(OPEN,SEAL).intersection(sbox(300,574.2,800,800)),1.2),2.); RIM=14.
FR=sq(L0,7.4); GR=sq(L0,6.2).difference(sq(L0,7.0))                                                                       # pattern field, and the fine groove inside the smooth rim
TW=rnd(Polygon([(512.2,696),(517,747),(560,747),(580,746),(597,744.4),(612,741.8),(625,738.6),(636,734.4),(646,728.8),(655,721),(663,711.2),(670.5,700),(677,688.8),(640,693.4),(600,696)]).intersection(sq(L0,6.2)),1.6)   # clear turn signal window
ST=[(427,684.8,682.5),(415,678.3,675.9),(411,671.6,669.1),(409,664.3,662),(407.5,657.3,655),(405.5,649.8,647.6)]            # reversing light stripes: inner end, height there, height at the outer end
STR=[rnd(Polygon([(x,a-1.6),(502.6,b-1.6),(502.6,b+1.6),(x,a+1.6)]),.5).intersection(sq(L0,7.8)) for x,a,b in ST]
SB=unary_union(STR).convex_hull.buffer(1.6).intersection(sq(L0,3.))
X1,X2,Z1=504.2,600.8,643.2
LI=rnd(sbox(396,581.5,X1-1.4,Z1-1.4).intersection(FR),1.); BR=rnd(sbox(X1+1.2,581.5,X2-1.1,692).intersection(FR).difference(TW.buffer(2.2)),.8)
TA=rnd(Polygon([(X2+1.1,581),(674.4,581),(667.2,684),(640,689.5),(X2+1.1,691.8)]).intersection(FR).difference(TW.buffer(2.2)),.8)
RA=Polygon([(668.8,679),(675.8,579),(760,570),(760,679)]).intersection(sq(L0,7.4))
RX=[rnd(g.intersection(RA),.8) for g in (Polygon([(675,677),(682.4,635),(760,635),(760,677)]),Polygon([(684.6,613),(689.5,579),(760,570),(760,613)]))]                # two blocks of fine corner cubes
HX=rnd(RA.difference(unary_union(RX).buffer(.9)),.6)                                                                      # coarser honeycomb between and beside them
BARS=unary_union([LineString([(X1,577),(X1,746)]).buffer(.8),LineString([(X2,577),(X2,694)]).buffer(.7),LineString([(392,Z1),(X1,Z1)]).buffer(.7),LineString([(X1,694.2),(600,694.2),(640,691.4),(668,686.6)]).buffer(.8),LineString([(668.2,686),(675.2,579)]).buffer(.6)]).intersection(sq(L0,3.)).difference(TW.buffer(1.9))
D=38.                                                                                                                     # depth of the housing, square to the lens
# body panel behind the lamp (measured on a photo by the master car thread, about 1 cm): the lamp's flat back stands GAP in front of it
GAP=6.5; SN=np.array([.452,1.,-.035]); NL=np.linalg.norm(SN); SN=SN/NL
SHEET=lambda x,z:3007.8-.452*(x-520)+.035*(z-640)
CREASE=584.
def BACK(x,z,off=0.):   # flat back of the housing, off mm further out of the car; below the crease it follows the shelf
    return SHEET(x,z)+(GAP+off)*NL+2.4*np.maximum(0.,CREASE+5.-np.asarray(z,float))
TB=[(444,661,'r','reverse'),(460,616,'r','fog'),(541,629,'r','brake'),(562,716,'r','turn'),(611,625,'s','tail_inner'),(631,625,'s','tail_outer')]   # middles of the holes in the panel; the two 5 W bulbs share the wide one
TS=((402,640),(500,597),(652,600),(697,664),(629,727),(512,738))
def ax(x,z,d):   # local z points into the car, square to the panel; z=0 is the housing's back, z=GAP the panel
    q=np.array([x,SHEET(x,z),z])+SN*(GAP-(d-D)); X=np.cross([0,0,1.],-SN); X/=np.linalg.norm(X); return cq.Location(cq.Plane(V(*q),xDir=V(*X),normal=V(*-SN)))
def put(s,x,z,d): return s.moved(ax(x,z,d))
def lz(prof): return rev(prof,(0,0,0),(0,0,1))
