"""Fuel pump cover, lock ring and lead on the sloped steel wall behind the passenger seat (underbody draft of 29 December: tank drawing and repair manual R16 0113 to 0115)."""
from base import *
PF=''
A2='Cabin lining'
def step(p): return import_step(PF+p+'.step').solids()
WS=np.array([0,.6477,1.]); WS/=np.linalg.norm(WS); WN=np.array([0,-1.,.6477]); WN/=np.linalg.norm(WN)     # up the wall, and out of it into the cabin
wall=lambda z:1842+.6477*(z-232)
def on_wall(p,x,off): return Plane(origin=Vector(*(np.array(p,float)+WN*off)),x_dir=Vector(*x),z_dir=Vector(*WN)).location
for n,t in(('fuel_pump_ring','Fuel pump lock ring'),):
    q=scale(Rot(0,0,90)*(Rot(-90,0,0)*(Location((324,-2084,-478))*step('m-coupe-master/photographed-parts/'+n)[0])),.911); _b=q.bounding_box(); q=Pos(-_b.center().X,-_b.center().Y,-_b.min.Z)*q; q=on_wall((-300,1972,405),(1,0,0),-7.9)*q; add(n,t,A2,q,'#3a3c40','ABS','approximate','the owner\'s photo of the loose part; place from the underbody model')

# fuel pump access cover: stepped oval pan with a grommet, screw eyes and the plug on its lead
JF='traced from the owner\'s photo of the loose part, scaled from the floor tiles (307 mm, set from the door triangle), about 4%'
fx=lambda px,py,z=0:((640-py)*.417,(px-265)*.417,z); FL_=on_wall((-300,wall(425),425),tuple(WS),1.)
def egg(a,b,z,h,e=2.5): return Pos(0,0,z)*extrude(make_face(Spline(*[(a*np.sign(math.cos(t))*abs(math.cos(t))**(2/e),b*np.sign(math.sin(t))*abs(math.sin(t))**(2/e)) for t in np.linspace(0,2*np.pi,40,endpoint=False)],periodic=True)),h)
fc=egg(121.2,100.2,0,3)+egg(116.6,95.7,0,8)-egg(113.0,92.0,5.6,9)-egg(106.6,85.6,3.4,9); fc+=egg(98.4,77.4,0,4.6)-egg(94.7,73.8,3.4,5)
gx=fx(200,725); fc+=Pos(gx[0],gx[1],0)*(Cylinder(30,9.5,align=(Align.CENTER,Align.CENTER,Align.MIN))-Pos(0,0,3.4)*Cone(23,27,8,align=(Align.CENTER,Align.CENTER,Align.MIN))+Cylinder(9,8,align=(Align.CENTER,Align.CENTER,Align.MIN)))
for p in((515,752),(18,560)): q=fx(*p); q=(q[0],q[1]*1.0,0); fc+=Pos(*q)*Cylinder(7,3,align=(Align.CENTER,Align.CENTER,Align.MIN))+bx(q[0]-6,q[0]+6,min(q[1],q[1]-np.sign(q[1])*14),max(q[1],q[1]-np.sign(q[1])*14),0,3); fc-=Pos(*q)*Cylinder(3.2,12)
pq=fx(385,590); fc+=Pos(pq[0],pq[1],3)*Rot(0,0,12)*extrude(SlotOverall(46,24),1.8)
fc=one(fc); q0=fx(110,445); pg=Pos(q0[0],q0[1],10)*Rot(0,0,18)*(Box(26,46,13)-Pos(9,0,3)*Box(12,38,3)+Pos(-14,-6,0)*Box(4,20,8)); ld_=tube([(gx[0],gx[1],7.6),(gx[0]+8,gx[1]-8,13),(fx(95,650)[0],fx(95,650)[1],7),(fx(120,560)[0],fx(120,560)[1],7.4),(q0[0]-9,q0[1]+5,10)],2.4); pg=one(pg+ld_)
add('fuel_pump_cover','Fuel pump access cover',A2,FL_*one(fc),'#2c2e31','steel, painted','detailed',JF)
add('fuel_pump_lead','Fuel pump plug and lead',A2,FL_*one(pg-fc),'#17181a','ABS and rubber','detailed',JF)
