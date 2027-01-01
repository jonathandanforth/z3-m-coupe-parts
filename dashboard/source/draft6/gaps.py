"""Parts behind and under the dash that were stand-ins. Drawn straight in car axes (mm). Shapes: BMW repair manual photos R64 0189-0211
(heater, blower, evaporator), listing photos and the neighbouring models; every size not named there is an estimate."""
import os,json,sys,time; import numpy as np
from brep import *
from shapely.geometry import Polygon,box as sb,LineString,Point
from shapely.ops import unary_union
from shapely import affinity
from OCP.BRepTools import BRepTools
from OCP.BRepFilletAPI import BRepFilletAPI_MakeFillet
from OCP.TopAbs import TopAbs_EDGE
from OCP.BRepBuilderAPI import BRepBuilderAPI_MakePolygon,BRepBuilderAPI_MakeFace
from OCP.ShapeUpgrade import ShapeUpgrade_UnifySameDomain
G={}; A=lambda *v:np.array(v,float)
def tf(o,x,z): t=gp_Trsf(); t.SetTransformation(gp_Ax3(P3(o),gp_Dir(*map(float,z)),gp_Dir(*map(float,x))),gp_Ax3()); return t
def ext(P,z0,z1,t=None):   # flat shape pulled straight, optional frame
    from shapely.geometry.polygon import orient; o=[]
    for q in(P.geoms if hasattr(P,'geoms') else [P]):
        if q.geom_type!='Polygon' or q.area<.05: continue
        q=orient(q.simplify(.01)); w=lambda r:(lambda m:([m.Add(gp_Pnt(float(x),float(y),float(z0))) for x,y in list(r.coords)[:-1]],m.Close(),m.Wire())[2])(BRepBuilderAPI_MakePolygon())
        f=BRepBuilderAPI_MakeFace(w(q.exterior)); [f.Add(w(r)) for r in q.interiors]; s=pos(BRepPrimAPI_MakePrism(f.Face(),gp_Vec(0,0,float(z1-z0))).Shape()); o.append(mv(s,t) if t else s)
    return o
SX=lambda P,x0,x1:ext(P,x0,x1,tf((0,0,0),(0,1,0),(1,0,0)))   # P in (Y,Z), pulled along X
SY=lambda P,y0,y1:ext(P,-y1,-y0,tf((0,0,0),(1,0,0),(0,-1,0)))   # P in (X,Z), pulled along Y
SZ=lambda P,z0,z1:ext(P,z0,z1)
rr=lambda x0,y0,x1,y1,r:sb(x0+r,y0+r,x1-r,y1-r).buffer(r,quad_segs=8)
rd=lambda P,r:P.buffer(-r,quad_segs=8).buffer(2*r,quad_segs=8).buffer(-r,quad_segs=8)
def rot(s,p,d,a): t=gp_Trsf(); t.SetRotation(gp_Ax1(P3(p),gp_Dir(*map(float,d))),np.radians(a)); return mv(s,t)
def tr(s,*v): t=gp_Trsf(); t.SetTranslation(gp_Vec(*map(float,v))); return mv(s,t)
def rev(prof,x0=0,o=(0,0),a=360,start=0):   # profile (x,r) turned about the X axis through (Y,Z)=o
    m=BRepBuilderAPI_MakePolygon(); [m.Add(gp_Pnt(float(x),float(o[0]+r),float(o[1]))) for x,r in prof]; m.Close(); s=BRepPrimAPI_MakeRevol(BRepBuilderAPI_MakeFace(m.Wire()).Face(),gp_Ax1(gp_Pnt(0,float(o[0]),float(o[1])),gp_Dir(1,0,0)),np.radians(a)).Shape(); return pos(rot(s,(0,o[0],o[1]),(1,0,0),start) if start else s)
def filt(s,r,pick):   # rounds the chosen edges; keeps the shape if it cannot
    f=BRepFilletAPI_MakeFillet(s); e=TopExp_Explorer(s,TopAbs_EDGE); n=0
    while e.More():
        E_=TopoDS.Edge_s(e.Current()); q=GProp_GProps(); BRepGProp.LinearProperties_s(E_,q); c=q.CentreOfMass()
        if pick(c.X(),c.Y(),c.Z(),q.Mass()): f.Add(r,E_); n+=1
        e.Next()
    try: f.Build(); q=main(f.Shape()); assert BRepCheck_Analyzer(q[0]).IsValid(); return q[0]
    except Exception as x: print('  round skipped',r,n,repr(x)[:50]); return s
def put(n,title,s,col='1f2023',src='estimate',num='',group='dash'):
    q=s if isinstance(s,list) else main(s); G[n]=dict(title=title,solids=q,col=col,src=src,num=num); b=[]
    for x in q: BRepMesh_IncrementalMesh(x,.15,False,.25,True)
    print(n,len(q),[round(vol(x)/1e3,1) for x in q],all(BRepCheck_Analyzer(x).IsValid() for x in q),flush=True)
CLIP=lambda y0,z0,w=14:sb(y0-w/2,z0-5,y0+w/2,z0+5)
# ---------- blower: three-piece cover over two scrolls, sheet straps, motor and two squirrel-cage wheels (R64 0198, 0202, 0203, 0190)
BO=(691.,690.); R1=68.
def blower():
    xs=np.linspace(-128,128,129); ax=np.abs(xs); r=np.full_like(xs,R1); k=ax<34; r[k]=R1-15*(.5+.5*np.cos(np.pi*ax[k]/34)); e=ax>112; r[e]=R1-10+np.sqrt(np.maximum(100-((ax[e]-112)*10/16.2)**2,0))
    o=[(x,q) for x,q in zip(xs,r)]; i=[(x,q-2.4) for x,q in zip(xs,r)][::-1]; sh=rev(o+i,o=BO,a=180)
    ends=[rev([(s*128,r[-1]),(s*125.6,r[-1]),(s*125.6,45),(s*121,42.5),(s*121,40.5),(s*128,40.5)],o=BO,a=180) for s in(1,-1)]   # inlet mouths, lip turned in
    seams=[rev([(x-1.6,R1-1.5),(x+1.6,R1-1.5),(x+1.6,R1+1.2),(x-1.6,R1+1.2)],o=BO,a=180) for x in(-62,-36,36,62)]
    fl=SX(sb(BO[0]-R1-7,BO[1]-.0,BO[0]-R1+2.4,BO[1]+2.6),-110,110)+SX(sb(BO[0]+R1-2.4,BO[1],BO[0]+R1+7,BO[1]+2.6),-110,110)
    nose=[cyl((0,BO[0],BO[1]+48),(0,0,1),9,10),cyl((0,BO[0],BO[1]+48),(0,0,1),5.5,13)]
    V=[]   # V ribs from the centre knob to the edge
    for s in(1,-1): V.append(mv(rev([(-2,50),(2,50),(2,63),(-2,63)],o=(0,0),a=70),tf(A(0,BO[0],BO[1]),U_(A(1,-.0,s*.32)),A(-s*.32,0,1)/np.hypot(1,.32))) if 0 else None)
    s=fuse(sh,ends+seams+fl+nose); lug=[box(x-6,y-2,BO[1]-6,x+6,y+2,BO[1]+3) for x in(-95,-49,-18,18,49,95) for y in(BO[0]-R1-5,BO[0]+R1+5)]; s=main(fuse(s,lug))[0]
    st=[main(cut(rev([(x-5,R1+1.3),(x+5,R1+1.3),(x+5,R1+2.3),(x-5,R1+2.3)],o=BO,a=180),[]) if 0 else fuse(rev([(x-5,R1+1.4),(x+5,R1+1.4),(x+5,R1+2.4),(x-5,R1+2.4)],o=BO,a=180),[box(x-5,y0,BO[1]-8,x+5,y0+1,BO[1]+.5) for y0 in(BO[0]-R1-8.4,BO[0]+R1+7.4)]+[box(x-5,min(a_,b_),BO[1]-.2,x+5,max(a_,b_),BO[1]+.8) for a_,b_ in((BO[0]-R1-8.4,BO[0]-R1-1.4),(BO[0]+R1+1.4,BO[0]+R1+8.4))]))[0] for x in(-49,49)]
    return s,st
U_=lambda v:np.asarray(v,float)/np.linalg.norm(v)
def wheels():
    o=[]
    for s in(1,-1):
        a,b=sorted((s*63,s*116)); hub=a if s>0 else b
        rings=[cut(cyl((x,*BO),(1,0,0),57,3),[cyl((x-1,*BO),(1,0,0),46,5)]) for x in(a,b-3)]+[cyl(((a if s>0 else b-3),*BO),(1,0,0),50,3)]; hb=cyl(((a if s>0 else b-14),*BO),(1,0,0),9,14)
        bl=[]
        for k in range(32): bl.append(rot(box(a+1,BO[0]+47.5,BO[1]-.8,b-1,BO[0]+56.2,BO[1]+.8),(0,*BO),(1,0,0),k*11.25))
        w=fuse(rings[0],rings[1:]+[hb]+[rot(x,(0,BO[0]+0,BO[1]),(1,0,0),0) for x in bl]); o.append(main(cut(w,[cyl((a-20,*BO),(1,0,0),4.1,100)]))[0])
    return o
def motor():
    s=fuse(cyl((-34,*BO),(1,0,0),37,62),[cyl((-38,*BO),(1,0,0),30,72),cyl((-42,*BO),(1,0,0),14,80),cyl((-82,*BO),(1,0,0),4,164)]); s=cut(s,[cyl((37,BO[0]+22*np.cos(t),BO[1]+22*np.sin(t)),(-1,0,0),4.5,8) for t in np.linspace(0,2*np.pi,7)[:-1]]+[cyl((-36.5,BO[0]+22*np.cos(t),BO[1]+22*np.sin(t)),(-1,0,0),4.5,8) for t in np.linspace(0,2*np.pi,7)[:-1]])
    return fuse(s,[box(8,BO[0]+30,BO[1]-9,26,BO[0]+44,BO[1]+9)])
# ---------- heater and air conditioning box (R64 0194, 0195, 0196, 0211): moulded tub, clipped lid seam, footwell outlets, evaporator bay on the right
YF,YR,ZB,ZT=611.,880.,476.,688.
def heater():
    from shapely.geometry import MultiPolygon
    prof=rd(Polygon([(YF+4,ZT-2),(YF+4,560),(YF+26,ZB+6),(YF+190,ZB),(YR-34,ZB+22),(YR,ZB+74),(YR,ZT-28),(YR-22,ZT)]),13); inn=prof.buffer(-2.6)
    evo=rd(Polygon([(YF+8,ZT-48),(YF+8,ZB+18),(YF+20,ZB+4),(YF+212,ZB+4),(YF+226,ZB+22),(YF+226,ZT-52),(YF+208,ZT-42)]),13)
    tub=SX(prof,-130,140)[0]; bay=SX(evo,-330,-126)[0]; s=fuse(tub,[bay])
    # raised ribs that follow the moulding, a flange round the seam between the halves, spring clips along it
    ribs=[]
    for x in(-92,-56,70,106): ribs+=SX(prof.buffer(2.6).difference(prof.buffer(-1)).intersection(sb(YF+30,ZB-9,YR+9,ZT-60)),x-2,x+2)
    ribs+=SX(prof.buffer(6).difference(prof.buffer(-1)).intersection(sb(YF-9,ZB-9,YR+9,ZT-26)),3,8)
    for x in(-200,-262): ribs+=SX(evo.buffer(2.6).difference(evo.buffer(-1)),x-2,x+2)
    ribs+=SX(evo.buffer(5).difference(evo.buffer(-1)),-330,-325)+SX(evo.buffer(4).difference(evo.buffer(-1)).intersection(sb(YF,ZB,YR,ZT)),-136,-130)
    zc=ZT-52; ribs+=[box(x-8,YF+222,zc-14,x+8,YF+229,zc+4) for x in(-300,-250,-180)]+[box(x-7,YR-3,ZT-64,x+7,YR+3.5,ZT-40) for x in(-100,-30,40,110)]
    s=fuse(s,ribs)
    # upper mouth to the centre duct, cradle for the blower
    MY0,MY1=744.,806.; tower=SZ(rr(-106,MY0,106,MY1,9),ZT-14,741)[0]; s=fuse(s,[tower]+SZ(rr(-109,MY0-3,109,MY1+3,11),738,741.6))
    s=cut(s,SZ(rr(-102.5,MY0+3.5,102.5,MY1-3.5,6),ZT-60,760)+[cyl((-134,*BO),(1,0,0),R1+9,300)]+[box(-140,YF-20,ZT-30,160,BO[0]+R1+9,ZT+50) if 0 else box(-131,YF-5,ZT-1,141,744,ZT+40)])
    s=cut(s,SX(inn,-127.4,137.4)+SX(evo.buffer(-2.6),-327.4,-120)); s=max(main(s),key=vol)   # hollow, walls about 2.6 mm
    tro=rev([(-128,R1+1.6),(128,R1+1.6),(128,R1+4),(-128,R1+4)],o=BO,a=180,start=180); s=fuse(s,[tro]+[box(-131,BO[0]+k*(R1+9)-(8 if k>0 else 0),BO[1]-4.6,141,BO[0]+k*(R1+9)+(0 if k>0 else 8),BO[1]-2.2) for k in(1,-1)])   # lower half of the fan scrolls, ledge the blower cover sits on
    # footwell outlets: flared scoops low on both sides, open at the end
    for sx in(1,-1):
        xs=140 if sx>0 else -130
        if sx>0:
            L=[ (xs-8,A(800,560),34,30),(xs+22,A(806,548),36,26),(xs+44,A(812,530),42,21)]
            f=lambda d,e:pl_([[(x+e*(k-1),c[0]+(a-d)*np.sign(np.cos(t))*abs(np.cos(t))**.5,c[1]+(b-d)*np.sign(np.sin(t))*abs(np.sin(t))**.5) for t in np.linspace(0,2*np.pi,41)[:-1]] for k,(x,c,a,b) in enumerate(L)])
            s=cut(fuse(s,[cut(f(0,0),SX(prof.buffer(-1),-140,xs))]),[f(2.4,3)])
        else: s=cut(fuse(s,SX(rr(836,540,884,586,8),-122,-60)),[]) if 0 else s
    s=max(main(s),key=vol)
    # rear outlet to the cabin floor, both feet of the tub
    s=cut(s,SY(unary_union([rr(-118,512,-66,540,6),rr(76,512,128,540,6)]),YR-70,YR+20)); s=max(main(s),key=vol)
    return s
def pl_(R):
    L=BRepOffsetAPI_ThruSections(True,True,1e-4)
    for r in R: m=BRepBuilderAPI_MakePolygon(); [m.Add(P3(p)) for p in r]; m.Close(); L.AddWire(m.Wire())
    L.Build(); return pos(L.Shape())
def tube(P,r,bend=None):   # round pipe through points, corners rounded
    P=np.array(P,float); Q=[P[0]]; rb=bend or 3*r
    for a,b,c in zip(P[:-2],P[1:-1],P[2:]):
        u,v=U_(a-b),U_(c-b); d=min(rb,.45*np.linalg.norm(a-b),.45*np.linalg.norm(c-b)); t=np.linspace(0,1,9)[:,None]; Q+=list((1-t)**2*(b+u*d)+2*t*(1-t)*b+t*t*(b+v*d))
    Q=np.array(Q+[P[-1]]); T=np.gradient(Q,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; u=np.cross(T[0],[.3,.2,1]); u=U_(u); th=np.linspace(0,2*np.pi,25)[:-1]; R=[]
    for q,d in zip(Q,T): u=U_(u-d*(u@d)); w=np.cross(d,u); R.append(q+r*(np.outer(np.cos(th),u)+np.outer(np.sin(th),w)))
    return pl_(R)
def heater_pipes():   # two water pipes from the left side of the box, forward through the firewall; places from the engine bay thread (heater valve in close photos, about 15 mm)
    return [tube([(134,692,596),(222,692,596),(222,535,596)],8.),tube([(134,658,580),(205,658,580),(205,535,580)],8.)]
def ac_pipes(): return [tube([(-287,640,599),(-287,600,599),(-287,560,599)],8.),tube([(-312,640,612),(-312,600,612),(-312,560,612)],5.5)]   # places from the owner's engine bay scan, about 10 mm
def evap_cover():
    P=rd(Polygon([(YF+9,ZT-50),(YF+9,ZB+18),(YF+20,ZB+5),(YF+212,ZB+5),(YF+225,ZB+22),(YF+225,ZT-54),(YF+207,ZT-44)]),13).buffer(2); s=SX(P,-333.4,-330.6)[0]
    rib=[y for a in(sb(700,ZB,702.4,ZT),sb(768,ZB,770.4,ZT),sb(YF,556,YR,558.4)) for y in SX(a.intersection(P.buffer(-8)),-337,-333)]+SX(P.difference(P.buffer(-3)),-336,-333)
    ears=[]
    for y,z in((660,484),(790,484),(838,556),(660,631),(780,641)): c=Point(y,z); ears+=SX(c.buffer(7),-335.4,-330.6)
    s=fuse(s,rib+ears); s=cut(s,[cyl((-340,y,z),(1,0,0),2.2,20) for y,z in((660,484),(790,484),(838,556),(660,631),(780,641))]+SX(rr(716,590,752,616,6),-340,-325)); return max(main(s),key=vol)
b_,st=blower(); st=[max(main(cut(x,[b_])),key=vol) for x in st]; HP,AP=heater_pipes(),ac_pipes()
put('blower_housing','Blower cover over the two fans (64111370934)',b_,'1c1d1f','manual','64111370934'); put('blower_straps','Blower cover, sheet straps',st,'b9bcc0','manual'); put('blower_wheels','Blower fan wheels',wheels(),'e6e2d6','manual'); put('blower_motor','Blower motor',motor(),'a9adb2','manual')
put('heater_housing','Heater and air conditioning housing',max(main(cut(heater(),[b_]+st+HP+AP)),key=vol),'202124','manual'); put('heater_pipes','Heater water pipes',HP,'b9bcc0','manual'); put('evaporator_pipes','Evaporator pipes',AP,'b9bcc0','manual'); put('evaporator_cover','Evaporator cover (64111376851)',evap_cover(),'1c1d1f','manual','64111376851')
if __name__=='__main__': exec(open('gaps2.py').read())
if __name__=='__main__':
    import trimesh; os.makedirs('gout',exist_ok=True)
    for n,q in G.items():
        for i,x in enumerate(q['solids']):
            BRepTools.Write_s(x,f'gout/{n}.{i}.brep'); w=StlAPI_Writer(); w.ASCIIMode=False; w.Write(x,f'gout/{n}.{i}.stl'); m=trimesh.load(f'gout/{n}.{i}.stl'); m.merge_vertices(digits_vertex=4); m.update_faces(m.nondegenerate_faces()); m.export(f'gout/{n}.{i}.stl')
            if not m.is_watertight: print('open',n,i)
    json.dump({n:{k:v for k,v in q.items() if k!='solids'}|{'n':len(q['solids'])} for n,q in G.items()},open('gout/parts.json','w'),indent=1)
