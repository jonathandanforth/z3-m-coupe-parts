"""White gauge cups behind the three center gauges, and the corner of the passenger cover that runs down to the console."""
from build123d import *
import numpy as np,trimesh,json,sys
sys.path[:0]=['project/dash/gbx']
n=np.array([0,.9,.44]); n/=np.linalg.norm(n); m=np.array([0,1138.8+26,565.1-4])-n*24.2
one=lambda s:max(s.solids(),key=lambda q:q.volume)
def cup():   # local z = toward the driver, y up
    def body(o):
        rr=RectangleRounded(2*(25.4-o),2*(25.4-o),24.6-o); a=extrude(rr,-13) if o==0 else Pos(0,0,.5)*extrude(rr,-13.5)
        l=loft([Pos(0,0,-13)*rr,Pos(0,-3,-27)*RectangleRounded(44-2*o,42-2*o,14-o),Pos(0,-6,-44+o)*RectangleRounded(37-2*o,30-2*o,5-o/2)]); return one(a+l)
    s=one(body(0)-body(1.5))
    s=one(s+(Circle(26.6)-Circle(25)).face().thicken(1) if False else s+Pos(0,0,-1.2)*(Cylinder(26.6,1.6)-Cylinder(24.5,3)))
    for x in(-1,1): s=one(s-Pos(x*42.2,2,-34)*Rot(0,x*-8,0)*Cylinder(24,40,rotation=(90,0,0)))     # scooped flanks
    s=one(s-Pos(11,-9,-46)*Cylinder(4.6,12)-Pos(-7,-6,-46)*Box(17,8.5,12))                 # bulb hole, plug opening
    for x in(-14.2,.2): s=one(s+Pos(x,-6,-41.)*Box(1.2,9,5))
    for y in(17,): s=one(s+Pos(0,24.6,-9)*Box(7,2.6,9))
    return s
def sock():
    b=Pos(11,-9,-39)*Cylinder(4.5,11)+Pos(11,-9,-45)*Cylinder(6.4,1.6)+Pos(11,-9,-47)*Box(11,3,3)+Pos(11,-9,-32)*Cylinder(2.4,6); return one(b)
R={'center_gauge_bodies':([],'f0efe9'),'center_gauge_bulb_holders':([],'17181a')}
c,s=cup(),sock(); print('cup',c.is_valid(),c.volume,'solids',len(c.solids()))
for X in(-65.2,0,65.2):
    P=Plane(origin=(X,m[1],m[2]),x_dir=(1,0,0),z_dir=tuple(n)); R['center_gauge_bodies'][0].append(P*c); R['center_gauge_bulb_holders'][0].append(P*s)
# --- corner of the cover: from the lower lip of the pad down to the end piece's curved edge
import consoleside as CS
cs=Pos(0,26,-4)*CS.beside(-1)
import re
src=open('gbx/gbox6.py').read(); pre=src[src.index('edge=lambda'):src.index('R={}')]; exec(pre)
pc=trimesh.load('w6/dash_passenger_cover.stl'); W=[]; T=3.
arc=np.array([(-217,5.),(-200,6.),(-186,9.),(-173,15.),(-158,27.),(-140,46.),(-120,64.)])
for x in np.linspace(-224,-122,9):
    q=pc.section([1,0,0],[x,0,0]).vertices; q=q[q[:,1]>980]; a=q[q[:,2].argmin(),1:]; d=np.interp(x,arc[:,0],arc[:,1]); f=face(x,0.); b=np.array([np.interp(d-8+8,-(f[:,1]-edge(x)[1]),f[:,0])-.4,edge(x)[1]-d]); a=a+(-3.,2.5); k=(b-a)/np.linalg.norm(b-a); nn=np.array([-k[1],k[0]]); nn=nn if nn[0]>0 else -nn; mid=(a+b)/2+nn*2.5
    u=[Vector(x,*a),Vector(x,*mid),Vector(x,*b)]; v=[Vector(x,*(b-nn*T)),Vector(x,*(mid-nn*T)),Vector(x,*(a-nn*T))]; W.append(Wire([Edge.make_spline(u),Edge.make_line(u[-1],v[0]),Edge.make_spline(v),Edge.make_line(v[-1],u[0])])); print(round(x),a.round(0),b.round(0))
cc=one(one(Solid.make_loft(W,False))-cs); print('corner',cc.is_valid(),cc.volume)
R['cover_corner']=([cc],'232528')
col={}
for k,(L,c_) in R.items():
    C=Compound(L); export_step(C,f'g6/{k}.step'); 
    from OCP.BRepTools import BRepTools
    for t_,a_ in((.05,.2),(.03,.25),(.08,.3),(.02,.15),(.1,.35)):
        M=[]
        for z in L: BRepTools.Clean_s(z.wrapped); export_stl(z,'work/z.stl',tolerance=t_,angular_tolerance=a_); q=trimesh.load('work/z.stl'); q.merge_vertices(digits_vertex=4); q.update_faces(q.nondegenerate_faces()); q.fill_holes(); M.append(q)
        if all(q.is_watertight for q in M): break
    trimesh.util.concatenate(M).export(f'n6/{k}.stl'); q=trimesh.load(f'n6/{k}.stl'); print(k,len(L),q.is_watertight,q.bounds.round(0).tolist()); col[k]=c_
json.dump(col,open('g6/col.json','w'))
