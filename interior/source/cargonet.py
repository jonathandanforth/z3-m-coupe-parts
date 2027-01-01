# cargonet.py: luggage net behind the seats, pulled up (BMW "netted blind" 51478400139). An option: the car model shows it rolled up in the case.
from base import *
S1="photo of another M Coupe's cargo area, camera matched; checked on a second car's photo with the net up"
P0,P1=(2178.,858.),(2151.,1172.)           # plane (Y,Z): slot of the case, bar at the headliner hooks
a=math.degrees(math.atan2(P0[0]-P1[0],P1[1]-P0[1])); L=math.hypot(P1[0]-P0[0],P1[1]-P0[1])
F=Plane(origin=(0,P0[0],P0[1]),x_dir=(1,0,0),z_dir=(0,math.cos(math.radians(a)),math.sin(math.radians(a))))
w=lambda v:520-.214*v                      # half width at height v on the net, outer edge of the side bands
up=1 if (F.y_dir.Z>0) else -1
B=lambda x,v,dx,dv,dn,n0=0:F*(Pos(x,up*v,n0)*Box(dx,dv,dn))
Q=[]
for i in range(-20,21):                    # upright cords: pairs 4.4 mm apart, every 25.3 mm
    for d in(-2.2,2.2):
        x=7.3+25.3*i+d; t=min(L,(520-24-abs(x))/.214) if abs(x)>520-24-.214*L else L
        if t>40: Q.append(B(x,t/2,1.1,t,.8,.4))
for k in range(12):                        # cross cords: pairs 4.2 mm apart, every 26.4 mm
    for d in(-2.1,2.1):
        v=11+26.4*k+d; Q.append(B(0,v,2*(w(v)-22),1.1,.8,-.45))
band=[F*extrude(Polygon((s*w(0),0),(s*w(L),up*L),(s*(w(L)-24),up*L),(s*(w(0)-24),0),align=None),1.8,both=True) for s in(1,-1)]
hem=F*(Pos(0,up*(L-8),0)*Box(2*w(L)-50,16,3.4))
add('cargo_net','Luggage net, pulled up',CA if 'CA' in globals() else 'Cargo area',Q,'#141516','polyester cord','detailed',S1)
add('cargo_net_bands','Luggage net, side bands and top hem',CA if 'CA' in globals() else 'Cargo area',[one(b) for b in band]+[one(hem)],'#1f2022','woven band','detailed',S1)
