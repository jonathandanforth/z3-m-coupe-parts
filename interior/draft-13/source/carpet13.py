"""Carpet of the transmission tunnel with its openings, draft 13 (final car coordinates).
Flanks: tunnel3.py (two scans of 27 December, 2 mm). Top line, openings and cut lines: the scan of 31 December with the console out, laid over the console by the tunnel nut and the carpet edges (3 to 5 mm)."""
import sys; sys.path.insert(0,'work/w/build')
from ccad import *
import numpy as np,math,trimesh,tunnel3 as T
from scipy.interpolate import PchipInterpolator as PI
OUT='work/w/c13/out/'
Y0,Y1=612.,1878.
HY=[500,612,1000,1045,1090,1120,1150,1180,1210,1240,1270,1300,1330,1370,1420,1480,1507,1530,1556,1640,1790,1814,1840,1860,1878,1950]; HZ=[465,465,465,464,455,446,437.5,432,428,424,420,416,413,410,409,408,405,399,394.5,394,394,403,419,426,433,441]
H_=PI(HY,HZ); T.H=lambda y:float(H_(y)); RC_=PI([500,612,800,1000,1100,1200,1300,1450,1560,1700,1800,1878,1950],[44,44,50,64,66,52,44,42,54,60,60,52,50]); T.RC=lambda y:float(RC_(y))      # shoulders: softer than in the free scan profile, because the console's lower edge presses them down
def rr(x0,x1,y0,y1,r,z0=330,z1=560): return Pos((x0+x1)/2,(y0+y1)/2,z0)*one(extrude(RectangleRounded(x1-x0,y1-y0,r),z1-z0))
def poly(P,R,z0=330,z1=560): return one(extrude(make_face(FilletPolyline(*P,radius=R,close=True)) if isinstance(R,(int,float)) else None,z1-z0)) if 0 else Pos(0,0,z0)*one(extrude(rp(P,R),z1-z0))
def rp(P,R):      # polygon with its own radius at every corner
    n=len(P); E=[]; A=[]
    for i,(p,r) in enumerate(zip(P,R)):
        p=np.array(p,float); a=np.array(P[i-1],float)-p; b=np.array(P[(i+1)%n],float)-p; la,lb=np.hypot(*a),np.hypot(*b); a/=la; b/=lb
        if r<=0: A.append((p,p,None)); continue
        h=math.acos(max(-1,min(1,float(a@b))))/2; t=r/math.tan(h); m=(a+b)/np.hypot(*(a+b)); c=p+m*r/math.sin(h); A.append((p+a*t,p+b*t,c-m*r))
    for i,(s,e,m) in enumerate(A):
        if m is not None: E.append(ThreePointArc(tuple(s),tuple(m),tuple(e)))
        q=A[(i+1)%n][0]
        if np.hypot(*(np.array(q)-e))>1e-4: E.append(Line(tuple(e),tuple(q)))
    return make_face(Curve()+E)
def out(n,P):
    from surfmesh import fmesh
    c=P[0] if len(P)==1 else Compound(P); export_step(c,OUT+n+'.step'); m=fmesh(c,.12,.45); m.export(OUT+n+'.stl'); say(n,all(p.is_valid for p in P),len(P),'solids',round(sum(p.volume for p in P)/1e3,2),'cm3 wt',m.is_watertight,len(m.faces))
if __name__=='__main__':
    def row(y,n=61):      # points at even distances along the outline
        q=np.array(T.outline(y,0.,T.seam(y),(15,25,9))); L=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))]; k=np.r_[True,np.diff(L)>1e-6]; u=np.linspace(0,L[-1],n); return [Vector(float(np.interp(a,L[k],q[k,0])),y,float(np.interp(a,L[k],q[k,1]))) for a in u]
    G=[row(float(y)) for y in np.linspace(Y0,Y1,64)]
    F=Face.make_surface_from_array_of_points(G,tol=.2,smoothing=None,min_deg=3,max_deg=3); A=[Solid.thicken(F,d) for d in(5.,-5.)]; bb=F.bounding_box(); say('box',bb); say('sheet',round(F.area),[(q.is_valid,round(q.volume/1e3)) for q in A]); s=min([q for q in A if q.is_valid and q.volume>4*F.area],key=lambda q:q.bounding_box().max.Z); say('shell',s.is_valid,round(s.volume/1e3,1))
    PAN=[(-71.5,1214),(71.5,1214),(71.5,1389),(-71.5,1389)]; PR=[26,26,24,24]        # the piece round the shifter is cut out on its own
    grow=lambda P,g:[(x+g*(1 if x>0 else -1),y+g*(1 if y>1300 else -1)) for x,y in P]
    panel=one(one(s&poly(PAN,PR))-Pos(-4,1303,330)*Cylinder(64,230,align=(Align.CENTER,Align.CENTER,Align.MIN))); say('panel',panel.is_valid)
    c=one(s-poly(grow(PAN,2.),[r+2 for r in PR]))
    c=one(c-rr(-81,81,1008,1142,9.))                                                      # over the airbag control unit and its yellow bracket
    c=one(c-rr(-36.5,-4,1509,1562,2.))                                                    # over the nut for the console's large screw
    c=one(c-bx(-5,50.2,1509.2,1510.7,330,560)-bx(48.7,50.2,1509.2,1577,330,560))           # flap beside it: cut in front and toward the driver, hinged at the back
    c=one(c-poly([(60.5,1652.5),(-66.,1652.5),(-67.,1795),(-34.,1839.5),(28.,1839.5),(71.5,1792),(71.5,1752)],[3,7,40,42,42,40,30])); say('cut',c.is_valid)      # over the handbrake
    out('tunnel_carpet',[c]); out('tunnel_carpet_shifter_panel',[panel])
