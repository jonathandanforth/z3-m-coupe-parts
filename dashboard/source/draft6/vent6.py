"""Air vents and light switch panel, redrawn from straightened photos (draft 6). Local frame per vent: x image right, y up, z toward the cabin; z 0 = front of the slats. mm."""
from build123d import *
import numpy as np,pickle,trimesh,json
from math import cos,sin,radians as rd
OFF=np.array([0,26,-4.]); L,Rr=pickle.load(open('work/ov/vpose.pkl','rb'))
pl=lambda c,R: Plane(origin=tuple(c),x_dir=tuple(R[0]),z_dir=tuple(R[2]))
PLS=dict(left=pl(L[0],L[1]),right=pl(Rr[0],Rr[1]),center=pl(np.array([0,1140.,780.]),np.array([[-1,0,0],[0,0,1],[0,1,0]],float)))
FR=5.2      # frame stands this much in front of the slats
box=lambda x0,x1,y0,y1,z0,z1: Pos((x0+x1)/2,(y0+y1)/2,(z0+z1)/2)*Box(x1-x0,y1-y0,z1-z0)
def rbox(x0,x1,y0,y1,z0,z1,r): return Pos((x0+x1)/2,(y0+y1)/2,z0)*extrude(RectangleRounded(x1-x0,y1-y0,min(r,(x1-x0)/2-.01,(y1-y0)/2-.01)),z1-z0)
def poly(P): 
    P=[tuple(map(float,p)) for p in P]; a=sum(P[i][0]*P[(i+1)%len(P)][1]-P[(i+1)%len(P)][0]*P[i][1] for i in range(len(P))); return Polygon(*(P if a>0 else P[::-1]),align=None)
def profx(P,x0,x1): return Pos(x0,0,0)*(Rot(0,0,0)*(Plane(origin=(0,0,0),x_dir=(0,1,0),z_dir=(1,0,0))*extrude(poly(P),x1-x0)))      # (y,z) outline pulled along x
one=lambda s: sorted(s.solids(),key=lambda t:-t.volume)[0]
CFG=dict(
 left=dict(o=(-43.7,53.6,-48,44),i=(-33,47.6,-39,36.8),r=(2.5,2.5),s=[(-30,30.4)],rows=[20-10.1*k for k in range(-1,6)],w=(36.2,46.6),wy=(-28,26.8),I=(41.4,31.9),O=(41.4,-33.4),t=[(2,0)],sl=(30.5,-34),deep=30),
 right=dict(o=(-60,51.7,-41,42.7),i=(-53.4,39.2,-35.5,37.),r=(5,2.),s=[(-37.4,36.8)],rows=[18.9-9.4*k for k in range(-1,6)],w=(-52.4,-42.4),wy=(-25.4,28),I=(-47.4,32.4),O=(-47.4,-29.8),t=[(-4,0)],sl=(30.2,-26.8),deep=30),
 center=dict(o=(-105.5,105.5,-42,40.5),i=(-99.8,101,-35.2,34.6),r=(1.5,1.5),s=[(-98.4,-10.4),(10.2,100)],rows=[23.0-8.7*k for k in range(0,6)],w=(-4.9,4.9),wy=(-26,26.4),I=(0,31),O=(0,-30.6),t=[(-55,-3.1),(56,-3.1)],sl=(27.2,-25.8),deep=62))
def vent(n):
    c=CFG[n]; x0,x1,y0,y1=c['o']; a0,a1,b0,b1=c['i']; g=.35; D=c['deep']
    fr=rbox(x0+g,x1-g,y0+g,y1-g,-D,FR,c['r'][0]); fr=one(fr)
    e=fr.faces().sort_by(Axis.Z)[-1].edges(); fr=fr.fillet(1.0,e)
    fr-=rbox(a0,a1,b0,b1,-1.2,FR+1,1.4)               # sunk field
    fr-=box(x0+g+1.8,x1-g-1.8,y0+g+1.8,y1-g-1.8,-D-1,-4.2)      # hollow behind
    st,sb_=c['sl']; ym=(st+sb_)/2; h=(st-sb_)/2
    P=[(b1+.4,FR-1.6),(st,.15)]+[(ym+h*k,.9*(1-k*k)) for k in np.linspace(.96,-.96,15)]+[(sb_,.15),(b0-.4,FR-1.6),(b0-.4,-4.4),(b1+.4,-4.4)]
    f=profx(P,a0-.4,a1+.4); body=fr+f
    for s0,s1 in c['s']:
        for y in c['rows']:
            t_=min(y+3.15,st-.2); b_=max(y-3.15,sb_+.2)
            if t_-b_<1.2: continue
            body-=rbox(s0,s1,b_,t_,-6,6,3.1)
    wx0,wx1=c['w']; wy0,wy1=c['wy']; body-=rbox(wx0-1.4,wx1+1.4,wy0-1,wy1+1,-8,FR+2,1.2)
    # upright vanes behind the slats
    for s0,s1 in c['s']:
        m=int(round((s1-s0)/15)); 
        for k in range(m+1): x=(s0+s1)/2+(k-m/2)*15; body+=box(x-.6,x+.6,y0+1,y1-1,-22,-6.2) if s0+1<x<s1-1 else box(s0,s0+.1,y0+1,y1-1,-5,-4.9)
    body=one(body)
    # thumb wheel: arc with raised pads, white bar
    R_=39.; cy=(wy0+wy1)/2; half=(wy1-wy0)/2; cz=-np.sqrt(R_*R_-half*half)-.4; xm=(wx0+wx1)/2; ww=wx1-wx0
    cyl=lambda r,w_: Pos(xm,cy,cz)*Rot(0,90,0)*Cylinder(r,w_)
    wh=cyl(R_,ww)-cyl(R_-4,ww+1); ang=np.degrees(np.arcsin(half/R_))
    for k in range(-6,7):
        p=Pos(xm,cy,cz)*Rot(k*14+7,0,0)*Pos(0,0,R_-.2)*Box(ww-.4,5.2,2.6); wh+=p&cyl(R_+1.25,ww-.4)
    wh=one(wh&box(wx0-1,wx1+1,cy-half-9,cy+half+9,cz+8,20))
    wb=Pos(xm,cy,cz)*Rot(-14*1-3.5*0-7,0,0)*Pos(0,0,R_+.2)*Box(ww-1.6,1.9,2.4); wb=wb&(cyl(R_+1.4,ww)-cyl(R_+.35,ww+1)); wh=one(wh-wb)
    body=one(body-cyl(R_+1.9,ww+1.2)) if 0 else body
    # sliding tabs, ribbed
    T=[]
    for x,y in c['t']:
        w_=30 if n=='center' else 26.4; q=box(x-w_/2,x+w_/2,y-2.6,y+2.6,-5.6,1.4)
        for k in range(6): q-=Pos(x-w_/2+(k+.5)*w_/6,y,2.2)*Rot(90,0,0)*Cylinder(1.35,7)
        T.append(one(q))
    # white marks
    M=[one(wb)]; ix,iy=c['I']; ox,oy=c['O']; tilt=lambda y,top: (FR-1.6-.15)*((y-st)/(b1+.4-st) if top else (sb_-y)/(sb_-b0+.4))+.15
    sk=Pos(0,0,0)
    for g_,y,top in((Pos(ix,iy)*RectangleRounded(1.15,4.9,.5),iy,1),(Pos(ox,oy)*(RectangleRounded(3.2,4.9,1.55)-RectangleRounded(1.3,3.0,.6)),oy,0)):
        z=tilt(y,top); s=extrude(Pos(0,0,z-2)*g_,4); s=s&(Pos(0,0,.12)*f)-0*f if 0 else (s&(Pos(0,0,.12)*f)); s=s-(Pos(0,0,-.35)*f); M+=[one(s)]
    if n=='center':
        for x in(-98.3,99.5): s=box(x-.4,x+.4,-33,-28,-3,6); s=s&(Pos(0,0,.12)*f); s=s-(Pos(0,0,-.35)*f); M.append(one(s))
    for m in M[1:]: body-=m
    return one(body),wh,T,M
OUT={}
def add(k,L_,c): OUT.setdefault(k,([],c))[0].extend(L_)
HOLE={}
for n in CFG:
    b,w,t,m=vent(n); P=PLS[n].location; add({'left':'side_vent_left','right':'side_vent_right','center':'center_vent'}[n],[P*b],'26282a'); add('vent_wheels',[P*w],'2f3133'); add('vent_tabs',[P*x for x in t],'8c8f93'); add('vent_marks',[P*x for x in m],'f0efe9'); print(n,b.is_valid(),round(b.volume/1e3,1),[round(x.volume) for x in t+m],flush=True)
# ---- light switch panel beside the left vent
P=PLS['left'].location; T_=[(54.0,-41.5),(98.5,-41.5),(98.5,44),(54.0,44)]
sk=make_face(Polyline((54,44),(98.6,44),(98.6,-41),(54,-48),close=True).edges()); v=sk.vertices(); sk=fillet([q for q in v if q.X>90 and q.Y>0],15); sk=fillet([q for q in sk.vertices() if q.X>90 and q.Y<0],8)
p=one(extrude(Pos(0,0,FR-3)*sk,3)); p=p.fillet(.9,p.faces().sort_by(Axis.Z)[-1].edges()); p=one(p+extrude(Pos(0,0,FR-22)*sk,20)-extrude(Pos(0,0,FR-23)*offset(sk,-2),20.2))
K=(78.3,18.5); 
pq=make_face(Polyline((62.5,18),(94.2,18),(94.2,-17.8),(62.5,-17.8),close=True).edges()); pq=fillet([q for q in pq.vertices() if q.Y<0],8)
p-=extrude(Pos(0,0,FR-.5)*(offset(pq,.25)-offset(pq,-.25)),1)      # fine line round the switch's own plate
p-=Pos(K[0],K[1],0)*Cylinder(6.5,40); p-=rbox(65.7,89.5,-13.2,-4.7,FR-.35,FR+1,4.1)
p=one(p)
# knob with bright ring
kn=Pos(K[0],K[1],FR+9)*Cylinder(14.5,12.6); kn=one(kn); kn=kn.fillet(1.1,kn.edges().filter_by(GeomType.CIRCLE).sort_by(Axis.Z)[-1:]); kn=one(kn+Pos(K[0],K[1],FR-8)*Cylinder(4,24)-Pos(K[0],K[1],FR+4.2)*(Cylinder(12.6,8)-Cylinder(5.5,8)))
rim=Pos(K[0],K[1],FR+12.7)*(Cone(15.6,14.95,3.6)-Cylinder(14.55,5)); rim=one(rim)
# symbols: lamp and side lights
def ln(a,b,w=.45): a,b=np.array(a,float),np.array(b,float); d=np.linalg.norm(b-a); return Pos(*((a+b)/2))*Rot(0,0,np.degrees(np.arctan2(*(b-a)[::-1])))*Rectangle(d,w)
S=[]; c=np.array([71.5,-8.8]); g=[Pos(*c)*(Circle(1.75)-Circle(1.25)),Pos(c[0],c[1]+2.05)*Rectangle(1.5,.9)]
g+=[ln(c+2.5*np.array([cos(rd(a)),sin(rd(a))]),c+3.6*np.array([cos(rd(a)),sin(rd(a))]),.38) for a in(-90,-45,0,45,180,225,135)]
c2=np.array([83.2,-8.8])
for s in(1,-1): x=c2[0]+s*1.0; q=make_face([*Polyline((x,-10.4),(x,-7.2)).edges(),ThreePointArc((x,-7.2),(x+s*1.9,-8.8),(x,-10.4)).edge()]); g+=[q-offset(q,-.42)]; g+=[ln((x+s*2.3,-8.8+k),(x+s*4.0,-8.8+k*1.25),.36) for k in(-1.2,0,1.2)]
for q in g:
    for f in q.faces(): S+=extrude(Pos(0,0,FR-.6)*f,.33,dir=(0,0,1)).solids()
for s in S: p=p-s
p=one(p); add('switch_panel_left',[P*p],'242628'); add('light_switch',[P*kn],'2a2c2e'); add('light_switch_rim',[P*rim],'d4d6d8'); add('light_switch_symbols',[P*s for s in S],'f0efe9'); print('panel',p.is_valid(),kn.is_valid(),len(S))
# ---- openings for the covers
def cutter(sk_,PL_,z0,z1): return PL_.location*extrude(Pos(0,0,z0)*sk_,z1-z0,dir=(0,0,1))
def quad(o,g): x0,x1,y0,y1=o; return Pos((x0+x1)/2,(y0+y1)/2)*RectangleRounded(x1-x0+2*g,y1-y0+2*g,2.6)
CUT=dict(left=cutter(quad(CFG['left']['o'],.25),PLS['left'],-26,24).solids()+cutter(offset(sk,.25),PLS['left'],-26,24).solids()+cutter(Pos(54,-2)*Rectangle(4,91.5),PLS['left'],-26,24).solids(),right=cutter(quad(CFG['right']['o'],.25),PLS['right'],-26,24).solids(),center=cutter(quad(CFG['center']['o'],.25),PLS['center'],-60,24).solids())
if __name__=='__main__':
    for k,(L_,c) in OUT.items():
        C=Compound(L_); export_step(C,f'v6/{k}.step'); export_stl(C,f'n6/{k}.stl',tolerance=.03,angular_tolerance=.2); m=trimesh.load(f'n6/{k}.stl'); print(k,len(L_),all(q.is_valid() for q in L_),m.is_watertight,m.bounds.round(0).tolist())
    json.dump({k:c for k,(l,c) in OUT.items()},open('v6/col.json','w'))
    for k,l in CUT.items(): export_brep(Compound(l),f'v6/cut_{k}.brep')
