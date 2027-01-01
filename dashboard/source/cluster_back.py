"""Back of the instrument cluster: cover, circuit board, plug sockets, bulb holders, coding plug; screw ears of the housing.
Layout: BMW repair manual drawing 36 62 007 (Z3) for the places, IR 62 0005 for the coding plug, the owner's photo of a loose Z3 cluster (2026-12-29) for shapes and colors. Scale from the width of the housing in the model. Depths are estimates."""
import sys; sys.path[:0]=['project/dash/gbx']
from build123d import *
import numpy as np,trimesh,os,json
from shapely.geometry import Polygon as SP,Point as SPt,box as sb
from shapely.ops import unary_union,polygonize
from shapely import affinity
OUT='project/dash/cb/'; os.makedirs(OUT,exist_ok=True)
C=trimesh.load('project/dash/fin/instrument_cluster.0.stl'); C.merge_vertices(digits_vertex=4)
i=max((k for k in range(len(C.facets)) if C.facets_normal[k][1]<-.9),key=lambda k:C.facets_area[k]); n=C.facets_normal[i]; v=C.vertices[np.unique(C.faces[C.facets[i]])]
x=np.array([1.,0,0]); x-=n*(x@n); x/=np.linalg.norm(x); y=np.cross(n,x); y=y if y[2]>0 else -y
q=np.c_[v@x,v@y]; O0=np.array([(q[:,0].min()+q[:,0].max())/2,q[:,1].min()]); O=x*O0[0]+y*O0[1]+n*(v@n).mean(); PL=Plane(origin=tuple(O),x_dir=tuple(x),z_dir=tuple(n)); assert np.dot(tuple(PL.y_dir),y)>.99
R_=SP(q-O0).convex_hull.simplify(.05); W,H=R_.bounds[2]-R_.bounds[0],R_.bounds[3]; print('rear face',round(W,1),'x',round(H,1),'normal',n.round(3))
K=W/1105.; m=lambda u,w:((u-627)*K,(640-w)*H/388.)          # drawing -> plane, mm
R={}
def one(s): return sorted(s.solids(),key=lambda t:-t.volume)[0]
def add(nm,t,s,col,mat,det,src,area='Cabin details'):
    s=s if isinstance(s,list) else [s]; s=[PL*one(k) for k in s]; s=[one(k) for k in s]; R[nm]=(t,s,col,mat,det,src,area); b=[k.bounding_box() for k in s]
    print(f'{nm:24s} n={len(s)} valid={all(k.is_valid() for k in s)} vol={sum(k.volume for k in s)/1e3:.2f} Y{min(k.min.Y for k in b):.0f}..{max(k.max.Y for k in b):.0f} Z{min(k.min.Z for k in b):.0f}..{max(k.max.Z for k in b):.0f}',flush=True)
def ex(P,a,b):     # shapely area pulled along the plane's normal
    o=[]
    for g in(P.geoms if hasattr(P,'geoms') else [P]):
        if g.geom_type!='Polygon' or g.area<.02: continue
        g=g.simplify(.02); f=Face(Wire.make_polygon([Vector(*p,a) for p in list(g.exterior.coords)[:-1]],close=True),[Wire.make_polygon([Vector(*p,a) for p in list(r.coords)[:-1]],close=True) for r in g.interiors]); s=Solid.extrude(f,Vector(0,0,b-a)); o.append(s)
    return o
def rr(x0,y0,x1,y1,r): return sb(x0+r,y0+r,x1-r,y1-r).buffer(r,quad_segs=8)
def fz(*L):
    s=None
    for g in L:
        for k in(g if isinstance(g,(list,tuple)) else [g]): s=k if s is None else s.fuse(k)
    return s
def ct(s,*L):
    for g in L:
        for k in(g if isinstance(g,(list,tuple)) else [g]): s=s-k
    return s
c=lambda u,w,r:SPt(*m(u,w)).buffer(r,quad_segs=10)
SRC="layout from BMW's Z3 repair manual (36 62 007), shape and color from the owner's photo of a loose Z3 cluster; depths estimated"
# places
ROW=[257,302,350,440,490,536,580,627,671,717,762,807,855,901,945,991]; TOP=[(578,278),(624,278),(671,278)]
S={k:(u,616) for k,u in {27:257,26:302,25:350,23:440,22:490,21:536,20:580,18:627,17:671,16:717,15:762,13:807,12:855,11:901,10:945,9:991}.items()}      # numbers as in the drawing; 24 is not on the photographed board
S.update({4:TOP[0],5:TOP[1],6:TOP[2],2:(265,377),7:(986,373),1:(138,451),8:(1117,448),19:(627,566),141:(781,524),142:(809,561)}); BIG={31:(279,441),32:(627,504),33:(975,441)}
# openings of the cover
bl=rr(*m(232,664),*m(1020,588),2.); tower=rr(*m(598,620),*m(658,470),8.4); a,b=m(752,620),m(840,507); disp=SP([a,(a[0],b[1]-4),(a[0]+4,b[1]),(m(797,0)[0],b[1]),(b[0],m(0,551)[1]),(b[0],a[1])]).buffer(-2).buffer(2)
top=unary_union([rr(*m(553,303),*m(697,230),2.5)]); bean=lambda s:unary_union([c(265 if s<0 else 986,375,6.6),c(279 if s<0 else 975,441,9.),SP([m(248 if s<0 else 958,380),m(290 if s<0 else 1003,380),m(300 if s<0 else 996,436),m(255 if s<0 else 954,436)])]).buffer(1.5).buffer(-1.5)
PK=unary_union([bl,tower,disp]).buffer(1.2).buffer(-1.2); PK=[PK,top,bean(-1),bean(1),c(138,451,6.8),c(1117,448,6.8)]; PA=unary_union(PK)
CON=[('white','ece7d6',(355,391),18.2,44.5,13),('blue','3f8fd6',(897,390),18.2,44.5,13),('black','1c1d1f',(1058,441),18.6,29.5,7)]
cr=lambda k:(lambda p:rr(p[0]-k[3]/2,p[1]-k[4]/2,p[0]+k[3]/2,p[1]+k[4]/2,.8))(m(*k[2])); CO=unary_union([cr(k).buffer(.35) for k in CON])
cx,cy=-101.5*W/316.7,37.; cod=rr(cx-13.6,cy-9.6,cx+13.6,cy+9.6,1.2)
Z0,Z1=6.6,8.6; P=R_.buffer(-.4)
wall=unary_union([P.difference(P.buffer(-1.9)),PA.buffer(1.6).difference(PA).intersection(P),CO.buffer(1.4).difference(CO).intersection(P)]).difference(PA).difference(CO)
mid=SP([m(395,250),m(395,588),m(598,588),m(598,470),m(658,470),m(658,588),m(752,588),m(752,505),m(840,505),m(858,588),m(858,250)]).intersection(P.buffer(-1.4)).difference(PA.buffer(1.2)).difference(CO.buffer(1.2)).buffer(-1).buffer(1)
rp=rr(*m(925,582),*m(1012,468),1.5).difference(PA.buffer(1)).difference(CO.buffer(1))
cv=fz(ex(P.difference(PA).difference(CO),Z0,Z1),ex(wall,1.95,Z0+.1),ex(mid,Z1-.1,Z1+1.5),ex(rp,Z1-.1,Z1+.9)); cv=one(cv)
HO=[m(118,506),m(1140,506)]; hol=[(m(545,287)[0]-3,m(0,277)[1]),(m(705,0)[0]+3,m(0,277)[1])]
small=[(-78+4.6*k,23.) for k in range(4)]+[(-66,36.),(-37,32.),(-52,24.),(-22,20.5),(11,20.5),(-117,66.)]
cv=ct(cv,ex(unary_union([SPt(p).buffer(2.9) for p in HO]),0,20),ex(unary_union([SPt(p).buffer(1.5) for p in small if P.contains(SPt(p)) and not PA.buffer(1.8).contains(SPt(p))]),5,20),ex(unary_union([SPt(p).buffer(3.4) for p in hol]),3.4,20))
cv=one(cv); post=[ex(SPt(p).buffer(4.6).difference(SPt(p).buffer(1.35)).intersection(P).difference(PA),1.95,3.4) for p in hol]; cv=one(fz(cv,[t for L in post for t in L]))
cb=ct(cv,ex(rr(cx-11.8,cy-7.8,cx+11.8,cy+7.8,1),3.,20)); ribs=[ex(sb(cx-13.6,cy-9.6+k,cx+13.6,cy-9.6+k+1.4),Z1-.1,Z1+2.) for k in(0,17.8)]; cb=one(fz(cb,[t for L in ribs for t in L]))
# guide arm and clips of the coding plug, vent slot at the top, notches at both ends (photo)
cb=one(fz(cb,ex(rr(cx-31,cy-3.4,cx-13.2,cy+4.2,1.2),Z1-.1,Z1+1.6),ex(unary_union([sb(cx-13.6,cy+t*12.6-2.2,cx-5.6,cy+t*12.6+2.2) if t>0 else sb(cx+5.6,cy+t*12.6-2.2,cx+13.6,cy+t*12.6+2.2) for t in(1,-1)]).difference(PA.buffer(.8)),Z1-.1,Z1+1.8)))
cb=one(ct(cb,ex(unary_union([sb(cx-11.6,cy+11.2,cx-7.6,cy+14),sb(cx+7.6,cy-14,cx+11.6,cy-11.2)]).difference(PA.buffer(1.6)),Z1+.4,30)))
ty=[g for g in [P.exterior.intersection(sb(42.9,50,43.1,200))]][0].centroid.y; cb=one(ct(cb,ex(affinity.rotate(rr(35.5,ty-6.6,50.5,ty-3.6,.6),-6),Z0-1,30)))
cb=one(ct(cb,ex(unary_union([SPt(P.bounds[k],HO[0][1]-1.5).buffer(2.6) for k in(0,2)]),4.4,30)))
# engraved labels and the frame round the display lamps
def txt(s,u,w,h,z): p=m(u,w); return Pos(p[0],p[1],z-.35)*extrude(Text(s,font_size=h),2)
for s,u,w,h,z in(('CHECK',700,560,3.4,Z1+1.5),('ENGINE',700,574,3.,Z1+1.5),('> ABS <',560,400,6.,Z1+1.5),('12V',700,330,5,Z1+1.5),('12V 1.2W',560,440,4,Z1+1.5),('2x 12V 1.5W',797,494,3.2,Z1+1.5),('A',345,574,4,Z1)):
    try:
        t=one(cb-txt(s,u,w,h,z)); cb=t if t.is_valid() else cb
    except Exception as e: print('label',s,e)
add('cluster_back_cover','Instrument cluster, back cover',cb,'17181a','ABS','detailed',SRC)
# circuit board
pb=P.buffer(-.0).difference(unary_union([SPt(m(*p)).buffer(3.1) for p in S.values()]+[SPt(m(*p)).buffer(5.6) for p in BIG.values()]+[SPt(p).buffer(2.9) for p in HO]+[sb(m(*p)[0]-4.3,m(*p)[1]-1,m(*p)[0]+4.3,m(*p)[1]+1) for p in S.values()]))
bd=ex(pb,.15,1.85); add('cluster_circuit_board','Instrument cluster, circuit board',bd,'2f6a45','fiberglass','detailed',SRC)
from shapely import affinity
def arcs(p,r0,r1): g=SPt(*p).buffer(r1,quad_segs=10).difference(SPt(*p).buffer(r0,quad_segs=10)); w=unary_union([affinity.rotate(sb(p[0]-r1-1,p[1]-1.5,p[0]+r1+1,p[1]+1.5),a,origin=p) for a in(0,58)]); return [k for k in g.difference(w).geoms if k.area>1.5]
AR=[k for z,p in S.items() for k in arcs(m(*p),3.5,5.2) if P.buffer(-.3).contains(k)]+[k for p in BIG.values() for k in arcs(m(*p),6.,7.9)]
add('cluster_contacts','Instrument cluster, contacts around the bulb sockets',[ex(k,1.86,2.0)[0] for k in AR],'c9ccce','tinned copper','detailed',SRC)
# plug sockets
for nm,col,p,w,h,rows in CON:
    k=(nm,col,p,w,h,rows); g=cr(k); X,Y=m(*p); inn=rr(X-w/2+1.5,Y-h/2+2.6,X+w/2-1.5,Y+h/2-2.6,.4); notch=[sb(X+s*(w/2-2)-1.3,Y+t*(h/2-7)-2.,X+s*(w/2-2)+1.3,Y+t*(h/2-7)+2) for s in(1,-1) for t in(1,-1)]
    s=fz(ex(g.difference(inn),1.9,10.8),ex(g,1.9,3.)); s=ct(s,ex(unary_union([sb(X-w/2+3,Y+t*h/2-1.4,X+w/2-3,Y+t*h/2+1.4) for t in(1,-1)]),7.6,12)); s=fz(s,ex(unary_union(notch).intersection(inn.buffer(.2)),2.9,9.2)); s=one(s)
    add(f'cluster_plug_{nm}',f'Instrument cluster plug socket, {nm}',s,col,'plastic','detailed',SRC+'; which plug is which color is from the photo')
    pins=[ex(sb(X+a-.3,Y+b-.3,X+a+.3,Y+b+.3),3.05,8.2)[0] for a in(-1.9,1.9) for b in np.linspace(-h/2+6.4,h/2-6.4,rows)]; R.setdefault('_pins',[]).extend(pins)
add('cluster_plug_pins','Instrument cluster plug pins',R.pop('_pins'),'c9b26a','brass','detailed',SRC)
# bulb holders: 14 + 2 + 3 as in BMW's list for the M Coupe
USE=[4,5,6,2,7,8,1,27,25,23,22,19,15,9,141,142]
def holder(p,r,big=0):
    X,Y=m(*p); h=Pos(X,Y,.3)*Cylinder(r-1.9 if not big else 5.3,1.8,align=(Align.CENTER,Align.CENTER,Align.MIN))+Pos(X,Y,2.05)*Cylinder(r,1.5,align=(Align.CENTER,Align.CENTER,Align.MIN))+Pos(X,Y,3.5)*Cylinder(r-1.1,1.5,align=(Align.CENTER,Align.CENTER,Align.MIN)); h=h+Pos(X,Y,5.5)*Rot(0,0,40)*(Box(2*(r-1.2),1.8,1.4)) ; h=h-Pos(X,Y,6)*Rot(0,0,40)*Box(r,.7,1.2); return one(h)
add('cluster_bulb_holders','Instrument cluster bulb holders',[holder(S[k],4.9) for k in USE]+[holder(p,7.6,1) for p in BIG.values()],'232427','plastic','detailed',SRC+"; 19 fitted, the number in BMW's parts list for this car. Which sockets stay empty is a guess")
# coding plug and its label
cp=fz(ex(rr(cx-11.4,cy-7.4,cx+11.4,cy+7.4,.9),3.1,Z1+1.6),ex(rr(cx-9.4,cy-5.2,cx+9.4,cy+5.2,.8),Z1+1.5,Z1+2.4)); cp=ct(cp,ex(unary_union([sb(cx+s*8.2-.9,cy-1.4,cx+s*8.2+.9,cy+1.4) for s in(1,-1)]),Z1,30))
add('cluster_coding_plug','Instrument cluster coding plug (62118364215)',one(cp),'1b1c1f','plastic','detailed',SRC); add('cluster_coding_label','Coding plug label',ex(rr(cx-5.4,cy-2.4,cx+5.4,cy+2.4,.3),Z1+2.41,Z1+2.55),'e9e9e4','paper','detailed',SRC)
sc=[]
for p in hol: s=Pos(*p,3.45)*Cylinder(2.9,1.8,align=(Align.CENTER,Align.CENTER,Align.MIN))-Pos(*p,5)*(Box(4,.8,1.6)+Box(.8,4,1.6))+Pos(*p,2.0)*Cylinder(1.25,1.6,align=(Align.CENTER,Align.CENTER,Align.MIN)); sc.append(one(s))
add('cluster_back_screws','Instrument cluster back cover screws',sc,'2c2f32','steel','approximate',SRC)
if __name__=='__main__':
    from OCP.BRepTools import BRepTools
    J={}
    def mesh_(s,f,n):
        for tol,an in((.05,.2),(.03,.25),(.08,.3),(.02,.15)):
            BRepTools.Clean_s(s.wrapped); export_stl(s,f,tolerance=tol,angular_tolerance=an); q=trimesh.load(f); q.merge_vertices(digits_vertex=4); q.update_faces(q.nondegenerate_faces()); q.fill_holes(); q.export(f)
            if q.is_watertight: return
        print('OPEN',n)
    for nm,(t,ss,col,mat,det,src,area) in R.items():
        for k,s in enumerate(ss): export_brep(s,f'{OUT}{nm}.{k}.brep'); mesh_(s,f'{OUT}{nm}.{k}.stl',nm)
        J[nm]=dict(title=t,n=len(ss),col=col,mat=mat,det=det,src=src,area=area)
    json.dump(J,open(OUT+'parts.json','w'),indent=1); np.save(OUT+'frame.npy',np.array([O,x,y,n]))
