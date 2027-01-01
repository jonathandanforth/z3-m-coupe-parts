"""Side vents and light switch group, redrawn from the owner's scan of 29 Dec (local axes: x toward the car's middle, y up, z out of the dash; scan millimeters).
Everything sits on one arc: axis along x at y 5, z -23, radius 45.5."""
import numpy as np,math
from OCP.gp import *; from OCP.BRepPrimAPI import *; from OCP.BRepAlgoAPI import *; from OCP.BRepBuilderAPI import *; from OCP.BRepFilletAPI import *
from OCP.TopExp import *; from OCP.TopAbs import *; from OCP.TopoDS import *; from OCP.GC import GC_MakeArcOfCircle; from OCP.BRep import BRep_Tool; from OCP.BRepAdaptor import BRepAdaptor_Curve
from OCP.TopTools import TopTools_IndexedMapOfShape,TopTools_ListOfShape; from OCP.ShapeUpgrade import ShapeUpgrade_UnifySameDomain
Y0,Z0,R0=5.,-23.,45.5
P=lambda x,y,z:gp_Pnt(float(x),float(y),float(z)); D=lambda *a:gp_Dir(*map(float,a))
def box(x0,x1,y0,y1,z0,z1): return BRepPrimAPI_MakeBox(P(x0,y0,z0),P(x1,y1,z1)).Shape()
def cyl(x0,x1,r): return BRepPrimAPI_MakeCylinder(gp_Ax2(P(x0,Y0,Z0),D(1,0,0)),float(r),float(x1-x0)).Shape()
def fuse(a,*b):
    for q in b: a=BRepAlgoAPI_Fuse(a,q).Shape()
    u=ShapeUpgrade_UnifySameDomain(a,True,True,True); u.Build(); return u.Shape()
def cut(a,*b):
    for q in b: a=BRepAlgoAPI_Cut(a,q).Shape()
    return a
def com(a,b): return BRepAlgoAPI_Common(a,b).Shape()
def edges(s):
    m=TopTools_IndexedMapOfShape(); TopExp.MapShapes_s(s,TopAbs_EDGE,m); return [TopoDS.Edge_s(m.FindKey(i)) for i in range(1,m.Extent()+1)]
def mid(e): c=BRepAdaptor_Curve(e); q=c.Value((c.FirstParameter()+c.LastParameter())/2); return np.array([q.X(),q.Y(),q.Z()])
def fil(s,r,f):
    k=BRepFilletAPI_MakeFillet(s); n=0
    for e in edges(s):
        if f(mid(e)): k.Add(float(r),e); n+=1
    try:
        if n: o=k.Shape(); return o
    except Exception as x: print('fillet left out',r,n)
    return s
at=lambda deg,r:(Y0+r*math.sin(math.radians(deg)),Z0+r*math.cos(math.radians(deg)))   # angle up from straight out
def radial(x,deg,r0,r1,rad,rad2=None):
    y,z=at(deg,r0); ax=gp_Ax2(P(x,y,z),D(0,math.sin(math.radians(deg)),math.cos(math.radians(deg))))
    return (BRepPrimAPI_MakeCylinder(ax,float(rad),float(r1-r0)) if rad2 is None else BRepPrimAPI_MakeCone(ax,float(rad),float(rad2),float(r1-r0))).Shape()
def rot(s,deg): t=gp_Trsf(); t.SetRotation(gp_Ax1(P(0,Y0,Z0),D(1,0,0)),math.radians(-deg)); return BRepBuilderAPI_Transform(s,t,True).Shape()
def slab(x0,x1,y0,y1,r1,back): return com(cyl(x0,x1,r1),box(x0,x1,y0,y1,back,60))
E=0.; SX0,SX1=-55.,-3.7; TILT=1.2; PITCH=12.1; ANG=[TILT+PITCH*(2.5-i) for i in range(6)]
def vent(E=0.):
    SX0=-55.-E
    f=slab(-67-E,14.3,-36,44.5,R0,Z0-2); f=fil(f,3.5,lambda m:m[0]<-66.9-E and m[2]>-15 and abs(math.hypot(m[1]-Y0,m[2]-Z0)-R0)<.3)
    f=cut(f,box(-56-E,7.7,2,40.2,6.4,60),box(-56-E,7.7,-31.5,2.1,3.4,60),box(-56-E,7.7,-23,31,Z0-9,60),box(-65-E,12.5,-34,42.5,Z0-9,-3.))      # rails, opening, hollow back
    f=fuse(f,box(-3.2,-1.6,-23.5,31.5,-3.5,6))                                                                                              # web between grille and wheel
    g=cut(cyl(SX0,SX1,42),cyl(SX0+1.6,SX1-1.6,39.4)); g=com(g,box(SX0,SX1,-22.4,30.5,-4,60)); sl=[]
    for a in ANG:
        y,z=at(a,34); h=2.45; w=BRepPrimAPI_MakeBox(P(-53-E+h,-h,34),P(-5.8-h,h,48)).Shape()
        for x in(-53-E+h,-5.8-h): w=BRepAlgoAPI_Fuse(w,BRepPrimAPI_MakeCylinder(gp_Ax2(P(x,0,34),D(0,0,1)),h,14.).Shape()).Shape()
        t=gp_Trsf(); t.SetTranslation(gp_Vec(0,Y0,Z0)); w=BRepBuilderAPI_Transform(w,t,True).Shape(); sl.append(rot(w,a))
    g=cut(g,*sl); g=fil(g,.6,lambda m:abs(math.hypot(m[1]-Y0,m[2]-Z0)-42)<.05 and SX0+1<m[0]<SX1-1 and -21<m[1]<29.5)
    v=[com(cyl(x-.6,x+.6,37),box(x-.6,x+.6,-21,29,-2,40)) for x in np.linspace(-47-E,-12,5+round(E/9))]; bar=com(cut(cyl(SX0+1,SX1-1,33),cyl(SX0,SX1,31.4)),box(SX0+1,SX1-1,-5,14,-10,40))   # vanes and the bar that joins them
    g=fuse(g,*v,bar)
    a=ANG[3]; tb=BRepPrimAPI_MakeBox(P(-42.5-E/2,-2.1,33.),P(-20.3-E/2,2.1,44.2)).Shape(); tb=fil(tb,.9,lambda m:m[2]>44.1)
    for x in np.linspace(-38.8-E/2,-24-E/2,5): tb=cut(tb,BRepPrimAPI_MakeCylinder(gp_Ax2(P(x,-4,44.9),D(0,1,0)),1.35,8.).Shape())
    t=gp_Trsf(); t.SetTranslation(gp_Vec(0,Y0,Z0)); tb=rot(BRepBuilderAPI_Transform(tb,t,True).Shape(),a)
    w=cut(cyl(-1.1,7.4,42.6),cyl(-2,9,36)); w=com(w,box(-2,8,-22.4,30.4,-8,60))
    for i in range(7): y,z=at(33-PITCH*i-1,44.9); w=cut(w,BRepPrimAPI_MakeCylinder(gp_Ax2(P(-3,y,z),D(1,0,0)),4.,12.).Shape())
    return f,g,tb,w
def vent_r(E=19.,S=-18.):
    """passenger side: flat frame, longer slots, drum set S deeper (photos of the passenger side)"""
    f=box(-67-E,14.3,-36,44.5,-45,2.5); f=fil(f,3.,lambda m:m[2]>2.4 or (m[2]>-40 and (m[0]<-66.9-E or m[0]>14.2) and (m[1]<-35.9 or m[1]>44.4)))
    f=cut(f,box(-60-E,7.7,-31.5,40.2,-1.,60),box(-55.4-E,7.7,-22.8,30.9,-60,60),box(-65-E,12.5,-34,42.5,-60,-4.)); f=fuse(f,box(-3.2,-1.6,-23.5,31.5,-22,-1.5))
    _,g,tb,w=vent(E); t=gp_Trsf(); t.SetTranslation(gp_Vec(0,0,S)); mv=lambda q:BRepBuilderAPI_Transform(q,t,True).Shape(); return f,mv(g),mv(tb),mv(w)
def mark(x0,x1,deg,h,r,t=.25): # raised bar lying on radius r
    m=box(x0,x1,-h/2,h/2,r-.3,r+t); q=gp_Trsf(); q.SetTranslation(gp_Vec(0,Y0,Z0)); return rot(BRepBuilderAPI_Transform(m,q,True).Shape(),deg)
def ring(cx,cy,z,rx,ry,wd,h=.45):
    def e(a,b):
        ax=gp_Ax2(P(cx,cy,z),D(0,0,1),D(0,1,0) if b>=a else D(1,0,0)); from OCP.gp import gp_Elips
        return BRepPrimAPI_MakePrism(BRepBuilderAPI_MakeFace(BRepBuilderAPI_MakeWire(BRepBuilderAPI_MakeEdge(gp_Elips(ax,float(max(a,b)),float(min(a,b)))).Edge()).Wire()).Face(),gp_Vec(0,0,h)).Shape()
    return cut(e(rx,ry),e(rx-wd,ry-wd))
def marks():
    return [mark(-.4,6.6,24,1.6,42.6),box(3.2,4.4,33.2,37.6,6.2,6.75),ring(3.9,-27.4,3.2,1.75,2.4,.75)]
KX=33.; KA=23.3
def switch():
    p=slab(14.7,53.5,-36,44.5,R0-.2,Z0+4); p=cut(p,cyl(10,60,R0-3.2))
    c=box(14.7,53.5,-36,44.5,-30,60); c=fil(c,4.,lambda m:m[0]>53.4 and m[1]<-35.9 and abs(m[2]-15)<1); c=fil(c,14.,lambda m:m[0]>53.4 and m[1]>44.4 and abs(m[2]-15)<1); p=com(p,c)
    p=cut(p,radial(KX,KA,35,60,15.2)); q=slab(23.5,46.5,-7.3,6.3,R0-.9,0); q=cut(q,cyl(10,60,R0-3.2))
    p=cut(p,com(cut(cyl(23.5,46.5,R0+1),cyl(20,50,R0-.95)),box(23.5,46.5,-7.3,6.3,0,60)))                                          # sunk plaque for the symbols
    k=fuse(radial(KX,KA,38,59.4,14.4,14.0),radial(KX,KA,59.,61.4,13.0,12.9)); k=fil(k,.5,lambda m:math.hypot(m[1]-Y0,m[2]-Z0)>61)
    for i in range(24):                                                                                                               # fine grip grooves
        t=2*math.pi*i/24; y,z=at(KA,44.5); c,s_=math.cos(math.radians(KA)),math.sin(math.radians(KA)); u=14.75*math.sin(t); ax=gp_Ax2(P(KX+14.75*math.cos(t),y+u*c,z-u*s_),D(0,s_,c)); k=cut(k,BRepPrimAPI_MakeCylinder(ax,.6,12.5).Shape())
    r=cut(radial(KX,KA,59.45,61.6,14.2,13.6),radial(KX,KA,58,63,13.05))
    b=radial(KX,KA,0.,42.4,14.5); return p,k,r,b
if __name__=='__main__':
    from wcad import *; from OCP.StlAPI import StlAPI_Writer; from OCP.GProp import GProp_GProps; from OCP.BRepGProp import BRepGProp; import trimesh
    os.makedirs('v8',exist_ok=True); f,g,tb,w=vent(); p,k,r,b=switch(); mk=marks()
    from OCP.BRepTools import BRepTools
    f2,g2,tb2,w2=vent_r()
    for n,s in dict(rframe=f2,rgrille=g2,rtab=tb2,rwheel=w2,frame=f,grille=g,tab=tb,wheel=w,m0=mk[0],m1=mk[1],m2=mk[2],panel=p,knob=k,rim=r,body=b).items():
        BRepMesh_IncrementalMesh(s,.04,False,.15,True); StlAPI_Writer().Write(s,f'v8/{n}.stl'); BRepTools.Write_s(s,f'v8/{n}.brep'); m=trimesh.load(f'v8/{n}.stl'); m.merge_vertices(digits_vertex=4); print(n,'solids',len(smap(s,TopAbs_SOLID)),'closed',m.is_watertight,'cm3 %.2f'%(m.volume/1e3),len(m.faces),'valid',BRepCheck_Analyzer(s).IsValid())
