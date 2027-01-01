"""4.5, steering pump after the photo from below of the same type of car: mounting plane right behind the pulley, turned 27 degrees,
pressure fitting low on its outer side, long cast tubes for the bolts"""
import sys;sys.path.insert(0,'project/w/cad3/sheets')
from brk45 import *
from p3_zq import tb
PS=PSn;PA=27.;PB=(PA+75,PA+195,PA+315);B.PB=PB;LUG=[(-34,33),(34,33),(34,-33),(-26,-36)];pr=B.pr;ph=lambda x,y:B.ph(x,y)+np.array((-6.,14.));M0=-31.
def LR(x,y):return rot(PS,[(x,y)],PA)[0]
def sq(a,h0,h1,r,x0=None):
    p=[(-a,-a),(a,-a),(a,a),(-a,a)] if x0 is None else x0;return cq.Workplane(fr(PS,h0,PA)).polyline(rnd(p,r)).close().extrude(h1-h0)
BL=(101.,361.)
def pump():
    b=rv(PS,[(0,M0-6),(31,M0-6),(31,M0+.6),(24,M0+4),(19.5,-20),(19,-12),(17,-10),(17,-6),(0,-6)])
    b=fuse(b,cq.Workplane(fr(PS,-6)).circle(17).extrude(8),rv(PS,[(0,-6),(8.7,-6),(8.7,7.4),(8,8),(0,8)]))
    k=[at(PS,23.6,a,0) for a in PB];m=[(float((q-PP(*PS))@L),float((q-PP(*PS))@U)) for q in k];b=fuse(b,cq.Workplane(fr(PS,-1.8)).polyline(m).close().offset2D(8.4,'arc').extrude(5.8))
    fl=sq(40,M0-9,M0,13);body=fil(sq(36.5,M0-52,M0-7,15).union(cq.Workplane(fr(PS,M0-52,PA)).circle(38).extrude(45)),1.6);rear=fil(sq(38.5,M0-78,M0-52.6,16),2.2);step=sq(35,M0-54,M0-50,13)
    lid=fil(rv(PS,[(0,M0-86),(24,M0-86),(27,M0-83),(27,M0-76),(0,M0-76)]),1.)
    tubes=[]
    for i,q in enumerate(LUG):
        if i==0:tubes.append(cyl(PP(*LR(*q),M0-9),F,9,10.4));continue
        if i in(1,2):tubes.append(cyl(PP(*LR(*q),M0-13),F,13,10.4));continue
        tubes.append(cyl(PP(*LR(*q),M0-60),F,60,10.4));tubes.append(cyl(PP(*LR(*q),M0-74),F,16,8.6))
    # pressure side: a cast shoulder and a round boss, level, toward the wheel
    X_=np.array((1.,0,0));pc=inv(np.array((168.,-199.,298.)));ps=rev(pc,X_,[(0,0),(17.4,0),(17.4,50),(16,51.6),(12.4,51.6),(12.4,53),(0,53)]);sh=pr([LR(6,-37),LR(48,-37),LR(50,-22),LR(46,8),LR(30,26),LR(6,20)],M0-46,M0-8,5)
    top_=L*math.cos(math.radians(PA+90))+U*math.sin(math.radians(PA+90));c0=PP(*PS,M0-64);sup=rev(c0+top_*30,top_,[(0,0),(14.6,0),(14.6,14),(11,17),(10,18),(10,24),(11,25),(11,27),(9.4,29),(9.4,42),(10.4,43),(10.4,45),(9.4,47),(0,47)])
    rib=[pr([LR(*p) for p in q],M0-46,M0-3,.6) for q in(((-30,-40.5),(30,-40.5),(30,-37),(-30,-37)),((-40.5,-24),(-37,-24),(-37,24),(-40.5,24)))]
    b=fuse(b,fl,body,step,rear,lid,*tubes,ps,sh,sup,*rib)
    ct=[cyl(pc+X_*36,X_,20,7.),cyl(c0+top_*40,top_,60,7.2)]+[cyl(PP(*LR(*q),M0-80),F,90,4.2) for q in LUG]+[cyl(PP(*LR(*q),M0-80),F,13,6.8) for q in(LUG[3],)]+[cyl(q-F*5,F,14,3.3) for q in k]
    return big(scut(b,*ct))
def pump_bolts():
    return compound([fuse(hexb(at(PS,23.6,a,6.7),F,13,7.5,fl=17,flh=1.8),cyl(at(PS,23.6,a,-3.9),F,11,3.9)) for a in PB]+[fuse(hexb(PP(*LR(*q),M0+12.1),F,13,7.5,fl=16.5,flh=1.8),cyl(PP(*LR(*q),M0-(60 if i else 8.4)),F,72.5 if i else 20.9,3.9)) for i,q in enumerate(LUG)])
def pump_bracket():
    o=[ph(*q) for q in((872,622),(1000,604),(1128,652),(1128,770),(1098,770),(1090,700),(985,664),(890,690),(884,770),(862,770))]
    b=fil(pr(o,-58,-16,3),1.4);w=pr([ph(*q) for q in((880,618),(1120,650),(1120,672),(880,642))],-58,-16);b=fuse(b,w)
    pk=[pr([ph(*q) for q in p],-30,-10,2) for p in(((948,622),(978,626),(978,650),(948,646)),((990,628),(1020,632),(1020,656),(990,652)),((1032,634),(1062,638),(1062,660),(1032,656)))]
    bo=[cyl(PP(*ph(*q),-60),F,42,9.5) for q in((910,640),(1085,662))]
    pl=cq.Workplane(fr(PS,M0+.2,PA)).polyline(rnd([(-46,-44),(46,-44),(46,46),(30,58),(-30,58),(-46,46)],12)).close().extrude(11.6)
    # thinner between the ears, as cast
    th=cq.Workplane(fr(PS,M0+6.4,PA)).polyline(rnd([(-22,-50),(22,-50),(22,-38),(-22,-38)],3)).close().extrude(10)
    leg=pr([(90,374),(150,398),(154,356),(132,330),(92,340)],M0+.2,M0+17,5);leg2=pr([(90,374),(114,384),(114,340),(92,340)],-61.6,M0+4,4)
    b=fuse(b,cut(pl,cyl(PP(*PS,M0-4),F,20,32.6)),leg,leg2,*bo);return big(scut(b,th,cyl(PP(*PS,M0-4),F,24,32.6),*pk,*[cyl(PP(*ph(*q),-70),F,70,4.4) for q in((910,640),(1085,662))],*[cyl(PP(*LR(*q),-70),F,60,4.4) for q in LUG],cyl(PP(*BL,-70),F,60,4.4),*[cyl(PP(*LR(*q),M0+12),F,30,9.6) for q in LUG]))
def bracket_bolts():return compound([fuse(hexb(PP(*q,h+.1),F,13,8,fl=18,flh=2),cyl(PP(*q,-78),F,h+78.5,3.9)) for q,h in((ph(910,640),-18),(ph(1085,662),-18),(BL,M0+17))])
def banjo():
    """ring fitting with hollow bolt at the pump and the first stretch of the steel pipe (the hose to the rack belongs to the underbody)"""
    X_=np.array((1.,0,0));p=np.array((221.4,-199.,298.));q=lambda t:p+X_*t
    ring=rev(q(1.5),X_,[(0,0),(12.4,0),(12.4,11),(0,11)]);w=[rev(q(t),X_,[(7.4,0),(11,0),(11,1.4),(7.4,1.4)]) for t in(0.02,12.58)]
    bolt=fuse(hexb(q(14.05),X_,19,7.5,fl=21,flh=2),cyl(q(-14),X_,28.6,6.8));e=np.array((227.,-199.,287.))
    P=np.array(((227.,-199.,288.4),(227.2,-199.2,262.),(222.,-205.,216.),(231.,-227.,205.)));pipe=tb([tuple(x) for x in P],4.,26);nut=cyl(P[-1],unit(P[-1]-P[-2]),15,7.4)
    ring=cut(ring,cyl(q(-1),X_,20,6.95));return ring,w,bolt,pipe,nut
def pressure_union():
    r,w,b,p,n=banjo();return big(r.union(p).union(n).cut(cyl(np.array((220.,-199.,298.)),np.array((1.,0,0)),14.9,6.95)))
def pressure_bolt():
    r,w,b,p,n=banjo();return compound([b,*w])
sys.path.append('work')
from ef2 import W as _W,Fw as _F,Q as _Q,H as _H
def clear(w,pts,u1):
    """room for the oil pan: cut everything behind u1 inside the outline (q,h)"""
    pl=cq.Plane(origin=tuple(_W(100.,0,0)),xDir=tuple(_Q),normal=tuple(_F));return cut(w,cq.Workplane(pl).polyline(pts).close().extrude(u1-100.))
def pump2():return big(clear(tocar(pump()),[(60,-40),(124.4,-40),(124.4,-70.5),(119.8,-74),(119.8,-104),(111,-117),(60,-117)],246.3))
def bracket2():return big(clear(tocar(pump_bracket()),[(60,-10),(120,-10),(120,-58),(124.4,-60.4),(124.4,-100),(60,-100)],245.4))
DONE|={'steering-pump','steering-pump-bracket'}
FN.update({'steering-pump':pump2,'steering-pump-bolts':pump_bolts,'steering-pump-bracket':bracket2,'steering-bracket-bolts':bracket_bolts,'steering-pressure-pipe':pressure_union,'steering-pressure-bolt':pressure_bolt})
DONE|={'steering-pressure-pipe','steering-pressure-bolt'}
if __name__=='__main__':
    for n in sys.argv[1:]:
        f=FN.get(n) or R[n]['fn'];w=f();w=w if hasattr(w,'vals') else cq.Workplane(obj=w);out(n,w if n in DONE else tocar(w))
