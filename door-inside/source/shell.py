import sys;sys.path[:0]=['work/w/src','work/w']
import numpy as np,trimesh,shapely,manifold3d as mf
from shapely.geometry import Polygon,LineString,Point,box
from shapely import affinity
from scipy.interpolate import RegularGridInterpolator
from scipy.ndimage import gaussian_filter,distance_transform_edt
from geo import P,pt,L as LEAN
TH=1.0; FACE=691.; REC=709.
def rnd(p,r): return p.buffer(-r).buffer(2*r).buffer(-r)
def ch(p,n=3):   # rounds corners by cutting them, three times
    a=np.array(p.exterior.coords)[:-1]
    for _ in range(n): b=np.roll(a,-1,0); a=np.stack([.8*a+.2*b,.2*a+.8*b],1).reshape(-1,2)
    return Polygon(a).buffer(0)
def sm(t): t=np.clip(t,0,1); return t*t*(3-2*t)
def sd(p,Y,Z):
    q=shapely.points(Y,Z); d=shapely.distance(p.boundary,q); return np.where(shapely.contains_xy(p,Y,Z),d,-d)   # + inside
skin=trimesh.load('work/w/m/Door_left.stl')
# outline of the outer skin, seen from the side
G=1.0; y=np.arange(806,1962,G); z=np.arange(290,790,G); Y,Z=np.meshgrid(y,z,indexing='ij')
from trimesh.ray.ray_triangle import RayMeshIntersector
def firsthit(yy,zz):   # inner face of the skin, rays outward
    O=np.c_[np.full(yy.size,560.),yy.ravel()+.013,zz.ravel()+.017]; loc,ri,_=skin.ray.intersects_location(O,np.tile([1.,0,0],(len(O),1)),multiple_hits=False)
    x=np.full(len(O),np.nan); x[ri]=loc[:,0]; return x.reshape(yy.shape)
cy=np.arange(812,1960,8.);cz=np.arange(296,800,8.); A,B=np.meshgrid(cy,cz,indexing='ij'); xs=firsthit(A,B); bad=np.isnan(xs)
i=distance_transform_edt(bad,return_distances=False,return_indices=True); xs=gaussian_filter(xs[tuple(i)],1.)
Xs=RegularGridInterpolator((cy,cz),xs,bounds_error=False,fill_value=None)(np.stack([np.clip(Y,cy[0],cy[-1]),np.clip(Z,cz[0],cz[-1])],-1))
def outline():
    a=[];b=[]
    for q in np.r_[np.linspace(300.2,797,90)]:
        s=skin.section([0,0,1],[0,0,q]).vertices; a.append((s[:,1].min(),q)); b.append((s[:,1].max(),q))
    return Polygon(a+b[::-1]).buffer(0)
OUT=outline(); IN=OUT.buffer(-1.6)
R=ch(rnd(Polygon([(894,800),(892,440),(898,408),(914,380),(943,354),(985,340),(1030,334),(1745,334),(1784,341),(1803,362),(1812,390),(1818,430),(1824,455),(1840,476),(1862,494),(1881,515),(1887,545),(1890,575),(1894,620),(1898,700),(1900,800)]),7),2)
RB=ch(rnd(Polygon([(889,801),(887,425),(890,385),(901,352),(924,330),(965,322),(1745,322),(1794,326),(1823,342),(1836,364),(1842,400),(1846,430),(1853,454),(1871,478),(1900,505),(1920,540),(1927,600),(1932,700),(1934,801)]),7),2)
HI=box(1500,482,2100,900); R=rnd(rnd(R,36).union(R.intersection(HI)),7); RB=rnd(rnd(RB,36).union(RB.intersection(HI)),7)
GRV=LineString([(914,640),(914,440),(922,405),(945,383),(985,371),(1640,366),(1700,384),(1736,411),(1764,439),(1783,462)])   # shallow channel around the face
RC=ch(rnd(Polygon(P([(948,690),(990,738),(1760,741),(1786,700),(1778,600),(1760,545),(1735,492),(1690,453),(1620,441),(1310,437),(1285,420),(1200,413),(985,406),(955,425),(945,470)])),10))
ro=lambda L,r=6,X=REC: rnd(Polygon(P(L,X)),r)
rc=lambda L,r=6,X=REC: ch(rnd(Polygon(P(L,X)),r))
HND=(-17.,0.)   # the handle hangs loose in the black door's photo; place from the two yellow doors and a close-up, agreed with the interior
holes=dict(
 speaker=ro([(1051,664),(1046,682),(1036,688),(980,688),(969,682),(966,670),(966,622),(988,621),(988,576),(1013,576),(1021,586),(1027,600),(1037,630),(1048,650)],4),
 lower_front=rc([(1098,468),(1071,473),(1060,482),(1050,487),(990,487),(980,480),(978,455),(985,440),(996,431),(1060,431),(1066,440),(1092,440),(1098,447)],4),
 round=Point(*pt(1007,533)).buffer(7), slot=LineString(P([(1076,561),(1060,580)])).buffer(9), oval=LineString(P([(1104,606),(1096,606)])).buffer(10), stud=Point(*pt(1103,520)).buffer(10),
 upper_tri=rc([(1196,682),(1191,694),(1180,696),(1150,692),(1145,676),(1154,660),(1165,650),(1186,647)],5), loom=rc([(1119,657),(1108,665),(1086,661),(1074,650),(1095,647)],3),
 pull_clip=box(*pt(1272,674),*pt(1287,690)), six=Polygon(P([(1300,612),(1294,623),(1284,623),(1276,612),(1282,599),(1293,597)])), 
 hslot=box(1412,604,1467,630).buffer(-3).buffer(3), hsq1=box(1382.5,639.5,1395.5,652.5), hsq2=Polygon([(1455,648),(1463,656),(1455,664),(1447,656)]), hclip=box(1484,680,1498,706), a=Point(*pt(1344,608)).buffer(3), b=Point(*pt(1156,526)).buffer(3), weldnut=Point(*pt(1176,747)).buffer(3.2),
 rear_slot=rc([(1694,703),(1548,697),(1533,688),(1525,660),(1686,657),(1694,666)],5),
 big=rc([(1731,580),(1500,587),(1440,584),(1385,572),(1350,556),(1310,537),(1270,521),(1238,500),(1205,470),(1182,452),(1178,438),(1190,428),(1265,428),(1290,437),(1310,444),(1680,447),(1702,457),(1735,506),(1742,545),(1739,568)],5))
HANDLE=affinity.translate(ro([(1454,622),(1454,694),(1362,696),(1356,684),(1356,640),(1366,630),(1400,622)],4),*HND)   # room behind the inner handle; the steel itself is closed here except for a slot and three small openings
TABS=[(1500,449),(1338,446),(1206,430)]
for t in TABS: holes['big']=holes['big'].difference(affinity.translate(box(-9,-14,9,6).buffer(3),*map(float,pt(*t))))
for n,(q,r) in enumerate([((1893,710),6),((924,554),4),((937,411),4),((960,730),8),((1857,583),3),((1823,545),4),((1833,609),4.5),((903,745),2),((1484,711),3.4),((1486,607),3.4),((1761,675),3.4),((1750,603),3.4)]): holes[f'h{n}']=Point(*map(float,pt(*q,FACE if n<8 else REC))).buffer(r)
for k,q,r in(('h1',(924,554),4),('h2',(937,412),4),('low0',(1324,402),4.5),('low1',(1477,402),4.5),('low2',(1620,404),4.5),('h5',(1792,540),4.5),('h0',(1849,699),6)): holes[k]=Point(*q).buffer(r)   # the card's seven clips, car coordinates: middle between two photos' cameras, agreed with interior 11.4
holes['low3']=Point(1599,407).buffer(4.5)   # second hole beside the third lower one, moved down with it
for n,t in enumerate(((1503,443),(1346,444),(1214,425),(1703,459))): holes[f't{n}']=Point(*t).buffer(2.4)
c=pt(1055,436); holes['t9']=Point(1086,431).buffer(2.4)
# --- red door, seen nearly whole (camera from 25 marks, points left out land about 5 mm off): car coordinates
RP=lambda L,r=3: ch(rnd(Polygon(L),r))
def mid(a,b): ca,cb=a.centroid,b.centroid; return affinity.translate(a,(cb.x-ca.x)/2,(cb.y-ca.y)/2)      # shape from the red door, place halfway to the black one
_big=RP([(1191,444),(1191,433),(1200,423),(1250,419),(1275,421),(1300,434),(1324,438),(1500,434),(1650,436),(1685,445),(1700,452),(1740,520),(1742,560),(1735,577),(1469,578),(1430,575),(1410,575),(1388,569),(1360,558),(1330,545),(1299,528),(1260,508),(1224,482),(1204,465)],4)
TAB2=[(1503,441),(1346,442),(1214,423),(1703,457)]
def tabs(p):
    for y_,z_ in TAB2: p=p.difference(box(y_-9,z_-13,y_+9,z_+6).buffer(3))
    return p
holes['big']=tabs(_big)
for k_,L_ in dict(speaker=[(970,654),(973,680),(978,687),(989,688),(1041,687),(1052,683),(1058,672),(1050,640),(1045,604),(1029,583),(1005,575),(993,585),(992,620),(969,621)],lower_front=[(989,479),(995,483),(1064,483),(1079,470),(1104,464),(1105,449),(1104,438),(1081,438),(1076,432),(1008,434),(995,441),(991,454)],
  upper_tri=[(1152,677),(1157,687),(1170,691),(1194,690),(1203,685),(1205,673),(1197,646),(1184,639),(1173,643),(1159,659)],loom=[(1085,652),(1093,661),(1121,669),(1131,667),(1132,657),(1124,651),(1098,641),(1087,642)],six=[(1283,602),(1295,612),(1307,607),(1314,596),(1301,587),(1287,593)]).items(): holes[k_]=mid(RP(L_,2),holes[k_])
holes['hslot']=RP([(1419,627),(1419,649),(1426,655),(1471,655),(1473,628),(1465,621),(1428,620)],3)
holes['hsq1']=box(1388,658.5,1402.5,677.5).buffer(-1.5).buffer(1.5); holes['hsq2']=affinity.rotate(box(1457,670.5,1472,685.5),22).buffer(-1).buffer(1); holes['hclip']=affinity.skew(box(1486,680.5,1507,695.5),12)
holes['hc_lo']=box(1511,596,1525,614).buffer(-1).buffer(1); holes['hc_ru']=Polygon([(1721,675),(1763,673.5),(1759,652),(1720,656)]).buffer(-1).buffer(1); holes['hc_rl']=Polygon([(1714,606),(1750,604.5),(1741,586.5),(1712,587.5)]).buffer(-1).buffer(1)
holes['round2']=Point(1670,597).buffer(8.); holes['pull_clip']=box(1292,663,1306,682).buffer(-1).buffer(1); holes['pull_dot']=Point(1281,672).buffer(4.)
holes['h3']=Point(951,729).buffer(11.5); holes['a']=Point(1357,604).buffer(3); holes['b']=Point(1169,524).buffer(3); holes['round']=Point(1018,533).buffer(7); holes['h6']=Point(1808,592).buffer(8.); holes['h4']=Point(1829,571).buffer(3.)      # moved with the two rear clips: red and black photo together
holes['sq']=box(978,608,989,615).buffer(-1).buffer(1); holes['dot1']=Point(1108,423).buffer(3); holes['dot2']=Point(1007,424).buffer(3); holes['dot3']=Point(1082,669).buffer(3)
holes['rect']=box(1174,730,1200,757).buffer(-4).buffer(4); holes.pop('weldnut'); holes['shelf']=affinity.scale(Point(1812,768).buffer(1),13,4.6)
CL6=(1793,542); CL7=(1847,690); holes['h5']=Point(*CL6).buffer(4.5); holes['h0']=Point(*CL7).buffer(4.5)      # sixth clip: red and black door solved together 1794/538, loose cards 1791/544, close-up of an airbag card 1792/543; seventh: card 1844/689, bare doors 1850 to 1860/694
LOWS=np.array([(800,760),(926,757),(1066,757),(1084,740),(1200,738),(1232,746),(1250,751),(1512,754),(1800,760),(1825,750),(1960,760)],float); TOPS=np.array([(800,769),(1041,764),(1092,761),(1341,762),(1514,764),(1707,768),(1960,773)],float); RIM=[(1960,787),(1704,782),(1274,777),(1271,770),(1267,768),(1246,768),(1242,770),(1239,776.5),(1046,779),(800,784)]
H=REC-FACE
def tri_em(): return ch(Polygon([(1812,409),(1805,421),(1790,418),(1751,392),(1710,366),(1703,357),(1710,348),(1750,346),(1775,351),(1791,362),(1806,385)]),1)
def field():
    S=lambda p:sd(p,Y,Z)
    hem=S(OUT); up=sm((Z-326)/22); led=Xs-2.4-(4.+10.2*up)*sm((hem-9)/13)      # hem, then the ledge, 15 mm in from the skin; along the bottom the flange stays flat up to the wall
    led=led-2.*sm((S(Polygon([(1884,462),(1848,457),(1838,412),(1862,385)]))+3)/11)     # creased panel on the rear ledge
    flat=np.minimum(786.5-.0258*(Z-423),Xs-4.); led=led+(flat-led)*sm((925-Y)/20)*sm((hem-11)/11)*sm((Z-352)/22)      # the front ledge runs straight between the two hinges
    led=gaussian_filter(led,4.)*up+led*(1-up)
    for zz,xs,yy in((423.,786.5,874.),(675.,780.,879.)): led=led+(xs-led)*sm(1-np.maximum(abs(Y-yy)-18,0)/8)*sm(1-np.maximum(abs(Z-zz)-35,0)/10)   # flat seats of the hinges
    led=np.minimum(led,Xs-2.4)
    a=S(R); b=S(RB); w=np.maximum(b-a,4.)
    sh=2.5*sm((Y-1733)/4)*sm((1788-Y)/8)*sm((400-Z)/20)                                # the lower wall steps in behind Y 1735
    for yy in(1060,1322,1590):                                                       # three drain pockets, round at the top, open to the flange
        p=ch(Polygon([(yy-21,296),(yy+21,296),(yy+23,335),(yy+15,349),(yy,354),(yy-15,349),(yy-23,335)]),2); sh=np.maximum(sh,13.*sm((S(p)+1.5)/6))
    x0=FACE+LEAN(Z,Y); r=25.-20.*sm((Z-465)/50)*sm((Y-1650)/100)                                                          # face, 25 mm round edge, wall, soft foot on the ledge
    def wall(a): return x0+np.where(a>=r,0,np.where(a>0,r-np.sqrt(np.maximum(r*r-(r-np.clip(a,0,r))**2,0)),r+np.maximum(-a,0)*(np.maximum(led-x0,r+1)-r)/w))
    q=wall(a-sh); k=4.; h=np.clip(.5+.5*(led-q)/k,0,1); f=led+(q-led)*h-k*h*(1-h)*.5; f=np.where(led<q-k,led,np.where(q<led-k,q,f))
    p=rnd(Polygon([(882,322),(962,322),(960,337),(946,346),(932,351),(918,359),(904,362),(891,356),(884,342)]),9); f=f+np.maximum(763.5-f,0)*sm((S(p)+1)/7)+sm((S(p)+1)/6)*sm((f-752)/12)*(1.5+3.*sm((358-.64*(Y-904)-Z)/3))   # round pressing in the lower front corner, creased
    f=f+5.5*sm((S(tri_em())+3)/6)*sm((a+2)/6)
    gd=shapely.distance(GRV,shapely.points(Y,Z)); f=f+3.*np.exp(-(gd/5.5)**2)
    # rear face: slanted pressing beside the latch
    f=f+5*sm((S(rnd(Polygon(P([(1872,612),(1840,708),(1804,712),(1800,690),(1832,612)],FACE)),6))+1)/6)
    for q_ in(CL6,CL7): f=f+.9*sm((11.5-np.hypot(Y-q_[0],Z-q_[1]))/1.6)                    # shallow round seat of a clip, seen on two bare doors
    rec=S(RC); lo=sm((480-Z)/30)*sm((Y-1270)/40); k=sm((rec+1+23*lo)/(12+46*lo)); g=np.full(Y.shape,REC)
    band=lambda L,w,h,e=6,X=REC:h*sm((w/2+e-shapely.distance(LineString(P(L,X)),shapely.points(Y,Z)))/e)
    g=g-band([(1290,560),(1270,549)],14,3)-band([(1285,565),(1235,533),(1160,523),(1125,522)],24,4)       # curved beam
    g=g+band([(1337,722),(1330,668),(1306,618),(1272,583),(1232,564),(1180,556),(1118,556)],10,4.5)            # groove beside it
    g=g-band([(1232,512),(1180,499),(1120,496),(1084,499),(1062,510),(972,510)],9,3.)                     # lower ridge; 3 mm high: behind it sits the card's map pocket, 24 to 30 mm deep in the owner's scan
    g=g-band([(1172,492),(1168,428)],8,3.)-band([(1106,490),(1104,428)],5,3.)-band([(1760,648),(1512,644)],9,9)
    pad=lambda p,h,e=6:h*sm((S(p)+e)/e)
    g=g-pad(rc([(1412,612),(1335,612),(1318,626),(1276,602),(1288,562),(1312,536),(1385,568),(1425,580)]),11.,20)      # raised field between the handle and the large opening
    g=g-pad(box(*map(float,(*pt(985,517),*pt(1026,549)))),4.5)-pad(holes['lower_front'].buffer(6),3.)-pad(holes['upper_tri'].buffer(9),5.5)-pad(holes['oval'].buffer(8),4)-pad(rc([(1036,700),(960,700),(955,566),(1012,560),(1036,580),(1064,650),(1060,690)]),4)-pad(rc([(1122,632),(1085,632),(1040,560),(1048,548),(1122,552)]),3)
    g=g+pad(rnd(ch(Polygon(P([(1312,676),(1300,702),(1272,712),(1244,702),(1226,680),(1238,652),(1262,640),(1292,648)]))),12),7.)      # round pocket behind the pull handle
    g=g+pad(rnd(Polygon(P([(1742,735),(1512,732),(1510,656),(1742,654)])),9),6)+pad(rnd(Polygon(P([(1742,634),(1512,630),(1510,592),(1742,590)])),7),2.5)
    g=g-pad(affinity.translate(rnd(Polygon(P([(1462,618),(1462,706),(1350,712),(1344,690),(1344,634),(1360,622)])),8),*HND),4.5)                                # frame the handle sits on
    g=g-0*Y
    g=np.clip(g,697.2,REC+8)+LEAN(Z,Y); f=f+(g-f)*k
    f=f+3.*sm((13.5-np.hypot(Y-1841,Z-722))/6)                                          # round pressing in the upper rear corner
    zl=np.interp(Y,*LOWS.T); zt=np.interp(Y,*TOPS.T); xr=FACE-.054*340-__import__('geo').ease(Y)+12.; tt=np.clip((Z-zl)/(zt-zl),0,1)     # shelf along the top, then the upright rim behind the window seal
    f=f+(np.maximum(xr-.02*(Z-zt)-f,0)*sm(tt))*sm((a-1)/14)
    return gaussian_filter(f,1.3)
def build():
    F=field(); n=F.shape; V=np.c_[F.ravel(),Y.ravel(),Z.ravel()]; I=np.arange(n[0]*n[1]).reshape(n); a,b,c,d=I[:-1,:-1].ravel(),I[1:,:-1].ravel(),I[1:,1:].ravel(),I[:-1,1:].ravel()
    fc=np.r_[np.c_[a,b,c],np.c_[a,c,d]]; m=trimesh.Trimesh(V,fc,process=False); N=m.vertex_normals.copy(); N*=np.sign(N[:,:1]); 
    N[:,0]=np.maximum(N[:,0],.25); N/=np.linalg.norm(N,axis=1)[:,None]; V2=V+N*TH
    s=n[0]*n[1]; rim=np.r_[I[:,0],I[-1,1:],I[-2::-1,-1],I[0,-2:0:-1]]; r2=np.roll(rim,-1)
    fc2=np.r_[fc[:,::-1],fc+s,np.c_[rim,r2,r2+s],np.c_[rim,r2+s,rim+s]]; t=trimesh.Trimesh(np.r_[V,V2],fc2,process=False)
    if t.volume<0: t.invert()
    M=mf.Manifold(mf.Mesh(t.vertices.astype(np.float32),t.faces.astype(np.uint32))); print('sheet',M.status(),round(M.volume()/1e3,1))
    def prism(p,x0,x1):
        ps=[p] if p.geom_type=='Polygon' else list(p.geoms); L=[]
        for q in ps:
            q=shapely.geometry.polygon.orient(q.simplify(.05)); cs=mf.CrossSection([np.array(q.exterior.coords)[:-1]]+[np.array(i.coords)[:-1] for i in q.interiors]); L.append(mf.Manifold.extrude(cs,x1-x0).rotate((90,0,90)).translate((x0,0,0)))   # (u,v,w)->(w,u,v)
        return sum(L[1:],L[0]) if len(L)>1 else L[0]
    top=Polygon([(700,250),(2100,250)]+[(2100,787)]+RIM+[(700,784)]); M=M^prism(IN.intersection(top),600,900)
    for k,h in holes.items(): M=M-prism(h,630,718)
    bx=lambda x0,x1,y0,y1,z0,z1:mf.Manifold.cube((x1-x0,y1-y0,z1-z0)).translate((x0,y0,z0))
    M=M-bx(700.5,734.5,870,908,610,640)                                   # slot of the check strap in the front wall
    wy=lambda x,zz:float(np.interp(x,*(lambda c:(c[::-1],Y[:,0][:140][::-1]))(F[:140,int((zz-290)/G)])))    # where the front wall stands
    y0=wy(754,486); fr=lambda e,ya,yb:mf.Manifold.extrude(mf.CrossSection([np.array(shapely.geometry.polygon.orient(box(743-e,463-e,764+e,508+e).buffer(-2).buffer(3)).exterior.coords)[:-1]]),yb-ya).rotate((90,0,0)).translate((0,yb,0))
    print('front wall at the wiring slot',y0,'at the strap',wy(716,625)); M=M+(fr(3.2,y0-2.2,y0+1.4)-fr(.6,y0-9,y0+9)); M=M-fr(0,y0-14,y0+14)   # rectangular opening of the wiring, with its pressed rim
    M=M-mf.Manifold.extrude(mf.CrossSection([np.array([(1858.7,543.5),(1888,539.),(1950,539.),(1950,574.9),(1891,574.9),(1866.6,577.5)])]),54).rotate((90,0,90)).translate((630,0,0))-mf.Manifold.extrude(mf.CrossSection([np.array([(683.9,-539.),(683.9,-575.8),(698,-577.5),(724,-577.5),(724,-542.5)])]),70).rotate((-90,0,0)).translate((0,1880,0))                                 # latch opening, cut through the corner
    for y0 in(852,1800): M=M-bx(745,790,y0,y0+13,300,316)       # drain slots at both lower corners
    c_=lambda x,y,r,z0=290,h=62:mf.Manifold.cylinder(h,r,r,48).translate((x,y,z0))
    zw=lambda x,y:float(np.interp(-x,-F[int(round((y-806)/G)),20:75],Z[0,20:75]))          # height of the lower wall
    z3=zw(746,1752); M=M+(c_(746,1752,10.2,z3-1.6,3.6)-c_(746,1752,7.4,z3-9,20))-c_(746,1752,5.8)                # drain hole with a pressed collar
    M=M-c_(758,1518,11.)-c_(758,1105,11.)                                                                # two large holes in the lower wall
    for zz,yy in((423,874),(675,879)):
        for dz in(-17,17): M=M-mf.Manifold.cylinder(40,4.3,4.3,32).rotate((0,90,0)).translate((755,yy,zz+dz))
    q=M.decompose(); M=max(q,key=lambda k:k.volume()); print('pieces',len(q),[round(k.volume()/1e3,2) for k in q][:6])
    M=M.simplify(.05); o=M.to_mesh(); m=trimesh.Trimesh(o.vert_properties[:,:3],o.tri_verts,process=False); return m
if __name__=='__main__':
    m=build(); print(m.is_watertight,len(m.faces),m.bounds.round(1).tolist(),round(m.volume/1e3)); m.export('work/w/out/door_shell.stl')
