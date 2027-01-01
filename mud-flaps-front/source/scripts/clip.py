import numpy as np,trimesh,manifold3d as m3
from shapely.geometry import LineString,box,Polygon
T=4.4
def ex(P,h,z0): 
    P=P.simplify(.01); q=m3.CrossSection([np.array(P.exterior.coords)[:-1][::1 if P.exterior.is_ccw else -1]]).extrude(h).translate([0,0,z0]); return q
def out(q,n):
    r=q.to_mesh(); M=trimesh.Trimesh(r.vert_properties[:,:3],r.tri_verts); print(n,M.is_watertight,M.extents.round(1),round(M.volume/1000,2)); M.export(n+'.stl')
# local axes: X outward from the window's outer third, Y rearward (0 = middle of the web), Z up the flap
a=np.linspace(np.pi/2,3*np.pi/2,40)
yp=-T/2-2.4; yb=T/2+.75; r=(yb-yp)/2; cy=(yb+yp)/2
arc=np.c_[-6+r*np.cos(a),cy-r*np.sin(a)]          # pad side round to the back
line=np.r_[[[10,yp]],arc[:1]*0+[[-6,yp]],arc[1:-1],[[-6,yb],[4,yb],[7,yb+.35],[9,yb-.1]]]
st=LineString(line).buffer(.4,cap_style=2,join_style=1)
sp=ex(st,18,-9)-m3.Manifold.cube([24.,14,3]).translate([-14.8,-8,-1.5])
out(sp,'clip_spring')
# pad: rounded block with a slot for the strip
def rbox(x0,x1,y0,y1,h,r=2.2):
    P=box(x0,y0,x1,y1).buffer(-r).buffer(r,quad_segs=16); q=ex(P,h,-h/2); 
    R=ex(Polygon([(x0-1,-h/2),(x1+1,-h/2),(x1+1,h/2),(x0-1,h/2)]).buffer(-4).buffer(3,quad_segs=16),30,-15).rotate([90,0,0]).translate([0,0,0]); return q^R
pad=rbox(-6,13.5,-T/2-6.2,-T/2-.25,25)
slot=ex(LineString([(-7,yp),(11,yp)]).buffer(.65,cap_style=2),18.6,-9.3)
out(pad-slot,'clip_pad')
