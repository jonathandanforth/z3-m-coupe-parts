"""Carrier behind the tweeter cavity, the piece the door triangle clips into. Traced from the owner's photo of the loose left-hand part.
Scale from the triangle itself: its three tabs and three clips fall on the carrier's slots and notches (46.6 mm apart)."""
from triangle import *
import numpy as _n
O_=_n.array([1431.,320.]); e_=_n.array([478.,-98.]); e_/=_n.linalg.norm(e_); n_=_n.array([-e_[1],e_[0]]); K_=91.9/488
def P(*pts): return [(36-float((_n.array(p)-O_)@e_)*K_, float((_n.array(p)-O_)@n_)*K_) for p in pts]
def arc(a,b,c,n=14):   # through three points
    a,b,c=map(_n.array,(a,b,c)); A=2*_n.array([b-a,c-a]); m=_n.linalg.solve(A,[b@b-a@a,c@c-a@a]); r=_n.linalg.norm(a-m); t0,t1,t2=[math.atan2(*(q-m)[::-1]) for q in(a,b,c)]
    t1=t0+(t1-t0+math.pi)%(2*math.pi)-math.pi; t2=t1+(t2-t1+math.pi)%(2*math.pi)-math.pi; return [tuple(m+r*_n.array([math.cos(t),math.sin(t)])) for t in _n.linspace(t0,t2,n)]
UP=P((1640,235),(1612,287),(1460,520),(1442,540),(1418,550),(1240,547),(1040,548),(860,545),(560,556),(270,580),(98,602))     # upstanding wall, along its top edge
UP=[(u,max(v,0)) for u,v in UP]; UEND=UP[-1][0]
FL=P((1643,232),(1630,150),(1128,240))+P(*arc((1128,240),(1010,328),(905,292)))[1:]+P((808,310))+P(*arc((808,310),(695,404),(597,370)))[1:]+P((142,483),(140,494),(75,510),(92,600))
c21,s21=math.cos(ph),math.sin(ph)
FP=Plane(origin=(0,0,-1.9),x_dir=(1,0,0),z_dir=(0,-s21,c21)).location            # flange plane: straight down in the car, y up
def carrier(g=0.):
    wall=SP([(UP[0][0],-.5)]+UP+[(UEND,-.5)]).buffer(0); w=Pos(0,0,-1.9)*extrude(fc(wall),-2.5)
    rear=wall.difference(SP(OUT).buffer(.5).union(SP([(-60,-9),(149,-9),(150.4,19),(149,60),(-60,60)]))); rear=max(getattr(rear,'geoms',[rear]),key=lambda q:q.area)
    w+=Pos(0,0,-2)*extrude(fc(rear),2.0)                                          # full-height rear part, flush with the triangle's face
    r=SP(RIB).buffer(-1.5,join_style=2).buffer(1.5,quad_segs=6); w+=Pos(0,0,-2.1)*extrude(fc(r.buffer(2.2,quad_segs=6)),-7.4)
    fl=SP([(u,v/c21) for u,v in FL]+[(UP[-1][0],.6),(UP[0][0],.6)]).buffer(0); w+=FP*extrude(fc(fl),-2.4)
    if g: return w
    w-=extrude(fc(r.buffer(.7,quad_segs=6)),-7.7)                                 # pocket for the triangle's rib
    for u in(36,82.1,127.9): w-=Pos(u,-.3,-3.4)*Box(8.2,4.6,5.4)
    for u,v,a in((27.2,24.4,133.5),(74.8,30.4,79.5),(120.4,20.7,80.5)):
        L=Pos(u,v,0)*Rot(0,0,a); k=L*Pos(2.4,0,-6.4)*Box(2.2,8,4.0); w+=k&(Pos(0,0,-9)*extrude(fc(wall),9)); w-=L*Pos(.05,0,-6)*Box(2.5,7.8,14)
    hu,hv=P((174,540))[0]; w-=FP*Pos(hu,hv/c21,0)*Cylinder(2.7,12); qu,qv=P((1428,415))[0]; w-=Pos(qu,qv,-8)*Cylinder(1.2,8)
    return w
if __name__=='__main__':
    k=carrier(); print(len(k.solids()),[round(s.volume/1e3,2) for s in k.solids()],k.is_valid,k.bounding_box().size, UP[0],UEND)
