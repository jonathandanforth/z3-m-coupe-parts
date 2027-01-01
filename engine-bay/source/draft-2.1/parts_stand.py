from lib import *
from preg import *
from parts_scan import A1,A2,A3,A4,A5,A6,Bk,Gy,Al,Zn,U
from parts_photo import xz
N='Stand-in: marks the space only, the shape is not measured.'
sg='#7d8790'
def ap(*a,note='',**k):return part(*a,'approximate',G,note=(N+' '+note).strip(),**k)
@ap('engine-block','Engine block (stand-in)',A4,sg,'cast iron')
def _():return xz([(-110,300),(110,300),(120,400),(60,640),(20,700),(-90,672),(-190,560),(-150,400)],-232,372)
@ap('cylinder-head','Cylinder head (stand-in)',A4,'#8d969e','cast aluminum')
def _():return xz([(-92,674),(18,702),(12,730),(-90,735),(-106,712),(-190,700),(-266,640),(-262,600),(-192,562)],-182,362).rotate((0,-174,745),(1,-174,745),-3)
@ap('oil-pan','Oil pan (stand-in)',A4,sg,'aluminum')
def _():return fil(box(-105,105,-225,365,255,299),12,'|Z').union(fil(box(-95,95,120,350,180,256),14,'|Z'))
@ap('exhaust-manifold','Exhaust manifolds (stand-in)',A4,'#8a7d70','steel')
def _():
    r=None
    for i in range(6):
        y=-110+84*i;yc=-30 if i<3 else 230;q=vtube([(-255,y,598),(-300,y,585),(-315,(y+yc)/2,530),(-290,yc+(i%3-1)*12,440)],[19,19,19,19]);r=q if r is None else r.union(q)
    for yc in(-30,230):r=r.union(cyl((-292,yc,446),(.35,0,-1),190,33))
    return r.union(box(-262,-250,-140,345,574,622)).union(box(-262,-215,90,110,300,330)).union(box(-255,-225,-30,230,290,310))
@ap('steering-pump','Power steering pump (stand-in)',A5,sg,'aluminum')
def _():return cyl((150,-265,380),(0,1,0),110,48).union(cyl((150,-297,380),(0,1,0),34,40))
@ap('ac-compressor','Air conditioning compressor (stand-in)',A5,sg,'aluminum')
def _():return cyl((-165,-250,330),(0,1,0),190,58).union(cyl((-165,-290,330),(0,1,0),42,60))
@ap('crank-pulley','Crankshaft pulley (stand-in)',A5,'#4b4f54','steel')
def _():return cyl((0,-297,360),(0,1,0),24,80).cut(cyl((0,-298,360),(0,1,0),12,60)).union(cyl((0,-292,360),(0,1,0),62,24))
@ap('engine-fan','Engine driven fan (stand-in)',A3,'#4b4f54','plastic')
def _():
    c=(-15,-350,520);r=cyl(c,(0,1,0),40,62)
    for i in range(11):r=r.union(box(-26,26,-2,2,50,196).rotate((0,0,0),(0,0,1),28).rotate((0,0,0),(0,1,0),i*360/11).translate((-15,-334,520)))
    return r.union(cyl((-15,-312,520),(0,1,0),80,16)).union(cyl((-15,-297,520),(0,1,0),22,54.8))
@ap('throttle-body','Throttle body (stand-in)',A2,Al,'cast aluminum')
def _():return cyl((303,178,700),(-.15,1,0),40,40).union(fil(box(250,330,196,262,655,748),8,'|Z')).union(box(212,252,236,262,680,738))
@ap('condenser','Air conditioning condenser (stand-in)',A3,'#9aa0a5','aluminum')
def _():return box(-265,265,-505,-485,330,680)
@ap('lower-radiator-hose','Lower radiator hose (stand-in)',A3,'#33353a','rubber')
def _():return tube([(300,-392,390),(296,-340,385),(262,-310,385),(200,-318,400),(120,-318,430),(60,-306,455)],20)
@ap('left-frame-rail','Frame rail (stand-in)',A1,'#b9bec2','sheet steel',side='left',note="Place and widths follow BMW's body measuring drawings; the section is a guess.")
def _():
    from place import inv   # sections in true car mm: y, middle x, width, bottom, top
    S=[]
    for o in(0,3):
        L=[]
        for y,x,b,z0,z1 in((-520,377.5,70,350,439),(-75,395,76,271,439),(94,395,76,254,425),(170,381,96,262,424),(520,381,96,262,424)):
            a=inv((x,y+(o if y==-520 else -o if y==520 else 0),z0));c=inv((x,y,z1));h=b/.988/2-o;L.append(cq.Wire.makePolygon([cq.Vector(a[0]+i*h,a[1],k) for i,k in((-1,a[2]+o),(1,a[2]+o),(1,c[2]-o),(-1,c[2]-o))],close=True))
        S.append(cq.Workplane(obj=cq.Solid.makeLoft(L,True)))
    return S[0].cut(S[1])
@ap('firewall','Firewall (stand-in)',A1,'#b9bec2','sheet steel')
def _():return xz([(-330,300),(-330,775),(-200,785),(300,790),(440,785),(440,300)],556,559)
@ap('brake-booster','Brake booster (stand-in)',A4,'#1f2023','sheet steel')
def _():return rev((375,556,665),(0,-1,0),[(0,0),(110,0),(122,14),(122,52),(112,66),(70,88),(0,92)]).union(cyl((375,470,665),(0,-1,0),130,21))
@ap('abs-unit','ABS unit (stand-in)',A4,sg,'aluminum')
def _():return fil(box(355,470,190,300,560,660),5,'|Z').union(cyl((412,246,520),(0,0,1),42,38))
@ap('alarm-siren','Alarm siren (stand-in)',A6,'#26282b','plastic')
def _():return rev((575,224,560),(0,0,1),[(0,0),(34,0),(38,8),(38,70),(30,80),(0,82)])
@ap('headlight-housing','Back of the headlight (stand-in)',A6,'#33363a','plastic',side='left')
def _():return cq.Workplane('XY',origin=(0,0,520)).polyline([(420,-560),(690,-420),(690,-390),(430,-470)]).close().extrude(110)
