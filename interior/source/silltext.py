"""Strip lines, M mark and the word coupe of the door sill cover, read from the texture of the owner's scan of 29 December (0.05 mm per pixel, blur about half a millimeter). u runs along the reading direction, v up, in mm."""
from base import *
from shapely.geometry import Polygon as SP
from shapely.ops import unary_union
XS,ZS=727.75,290.45; YC=1358.8                    # middle of the strip, top of its black base, middle of the M mark
SL=10.25/22                                       # slant of the stripes
def solid2(g,h,z=0):
    o=[]
    for p in getattr(g,'geoms',[g]):
        f=make_face(Polyline(*[tuple(a) for a in np.array(p.exterior.coords)[:-1]],close=True))
        for r in p.interiors: f=f-make_face(Polyline(*[tuple(a) for a in np.array(r.coords)[:-1]],close=True))
        o.append(Pos(0,0,z)*extrude(f,h))
    return [q for s in o for q in s.solids()]
def mmark(h=.55):
    P=lambda a,b:[(px-766)*.05 for px in(a,b)]
    st=lambda a,b:SP([((a-766)*.05,-11),((b-766)*.05,-11),((b-766)*.05+10.25,11),((a-766)*.05+10.25,11)])
    M=SP([((x-766)*.05,(275-y)*.05) for x,y in((752,495),(957,55),(1122,55),(1150,175),(1195,55),(1400,55),(1400,495),(1264,495),(1225,385),(1145,495),(988,495),(962,385),(918,495))])
    return dict(light_blue=solid2(st(130,320),h),dark_blue=solid2(st(327,519),h),red=solid2(st(526,716),h),silver=solid2(M,h))
def lines(sg,y0,y1,h=.55):
    """Five lines either side of the mark; y0, y1 = ends of the strip in the car. On the right the mark reads the other way round, so the slanted ends are at the rear."""
    a,b=(y0-YC,y1-YC) if sg>0 else (YC-y1,YC-y0); o=[]
    for i in range(5):
        v=9.4-4.7*i; q0,q1=v-1.45,v+1.45; e=lambda v:-31.8+(v+11)*SL-2.7
        o+=solid2(SP([(a+1.6,q0),(e(q0),q0),(e(q1),q1),(a+1.6,q1)]),h); o+=solid2(SP([(36.2,q0),(b-1.6,q0),(b-1.6,q1),(36.2,q1)]),h)
    return o
def coupe(h=.3):
    c=SP([(112,268),(118,295),(394,295),(418,258),(250,258),(268,218),(385,218),(428,224),(444,200),(428,181),(205,181),(152,215)])
    o=SP([(450,297),(512,181),(792,181),(736,297)],[[(598,270),(640,270),(687,206),(630,206)]])
    u=SP([(778,297),(838,181),(947,181),(905,270),(985,270),(1031,181),(1114,181),(1076,297)])
    p=SP([(1104,326),(1192,175),(1462,173),(1398,294),(1238,294),(1220,326)],[[(1243,268),(1307,268),(1347,200),(1283,200)]])
    e=SP([(1452,293),(1512,171),(1798,167),(1764,230),(1608,233),(1586,272),(1838,270),(1828,290)],[[(1612,218),(1692,217),(1706,188),(1628,190)]])
    j=[SP([(380,284),(480,284),(480,295),(380,295)]),SP([(1440,172),(1530,171),(1530,183),(1440,184)])]             # thin joins c-o below and p-e above
    r=lambda g,k:g.buffer(-k).buffer(2*k,quad_segs=6).buffer(-k,quad_segs=6)
    g=unary_union([r(q,5) for q in(c,o,u,p,e)]+j)
    from shapely.affinity import affine_transform as T
    return solid2(T(g,[.044,0,0,-.044,-955*.044,238*.044]).simplify(.015),h)
def strip_plane(sg,y): return Plane(origin=(sg*XS,y,ZS),x_dir=(0,sg,0),z_dir=(0,0,1)).location
def text_plane(sg):       # on the cover's sloping outer side, 752.9 from the middle of the car
    n=np.array([.14,0,.99]); n/=np.linalg.norm(n); return Plane(origin=(sg*752.9,1355.2,287.1-(752.9-747.3)*.14-.02),x_dir=(0,sg,0),z_dir=(sg*n[0],0,n[2])).location
