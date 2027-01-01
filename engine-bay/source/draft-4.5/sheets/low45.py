"""4.5, lower front of the engine after a photo from below of the same type of car (camera solved together with two more photos of the axle carrier,
the belt and the crankshaft as known sizes): steering pump, compressor, belts, vibration damper with its toothed wheel"""
import sys,os,math;sys.path[:0]=['project/w/cad3','project/w/cad3/sheets','project/w/s2'];os.chdir('project/w/cad3')
import numpy as np,cadquery as cq
A_=math.radians(4-2.27);PV=np.array([0,75.,690.]);M_=np.array([[1,0,0],[0,math.cos(A_),-math.sin(A_)],[0,math.sin(A_),math.cos(A_)]]);SH=np.array([0,-3.,-.7])
def fwd(q):return (np.asarray(q,float)-PV)@M_.T+PV+SH          # frame of the older belt drive drawing to the car
def inv(q):return (np.asarray(q,float)-PV-SH)@M_+PV
def tocar(w):return w.translate(tuple(-PV)).rotate((0,0,0),(1,0,0),math.degrees(A_)).translate(tuple(PV+SH))
import p3_za as A
def old(x,z,h=0):
    """center in the older drawing for a place x,z of the finished car on the belt plane"""
    zz=z
    for _ in range(6):zz+=z-fwd(A.PP(x,zz,h))[2]
    return float(x),float(zz)
def oldz(c,h=0):return fwd(A.PP(*c,h))
from scipy.optimize import brentq
PSn=old(175.5,327);ACn=old(-228,347,24.6)
def blen(W):
    c_=A.c_;lo=lambda c:np.array((c[0],A.P0[2]+(c[1]-A.P0[2])/c_));W=[(lo(c),r,s) for c,r,s in W];T=[A.tangent(*W[i],*W[(i+1)%len(W)]) for i in range(len(W))];o=0
    for i,(c,r,s) in enumerate(W):
        a=T[i-1][1]-c;b=T[i][0]-c;d=(math.atan2(b[1],b[0])-math.atan2(a[1],a[0]))%(2*math.pi)
        if s<0:d-=2*math.pi
        o+=abs(d)*r+np.linalg.norm(T[i][1]-T[i][0])
    return o
def on(piv,r,a):return (piv[0]+r*math.cos(a),piv[1]+r*math.sin(a))
main=lambda te:[(A.CR,68,1),(PSn,67,1),(A.AL,A.R6['al'],1),(A.ID,42.6,-1),(A.WP,A.R6['wp'],1),(te,37.6,-1)]
acb=lambda at:[(A.CR,63,1),(ACn,62,1),(at,37.6,-1)]
A.AP=(-124.,285.);A.TE=on(A.TP,math.dist(A.TP,A.TE),brentq(lambda a:blen(main(on(A.TP,59.2558,a)))-1555,math.radians(-65),math.radians(-40)))
_r=54.2;A.AT=on(A.AP,_r,math.radians(86));A.PS=PSn;A.AC=ACn
A.MAIN=main(A.TE);A.ACB=acb(A.AT)
import p3_zb as B
from p3_za import *
from p3_za import _safe
for m in(B,):
    for k in('PS','AC','TE','AT','AP'):setattr(m,k,getattr(A,k))
PS,AC,TE,AT,AP=A.PS,A.AC,A.TE,A.AT,A.AP
import runpy
G=None
def out(n,w,**k):
    global G
    if G is None:
        sys.argv=['front45.py','none'];G=runpy.run_path('project/w/cad3/sheets/front45.py',run_name='x')
    G['out'](n,w,**k)
def crank_pulley():
    """belt grooves in front, the rubber damped ring behind them: its rear half is smooth, its front half carries 58 teeth, two are left out for the sensor"""
    RT=96.5;RB=91.5
    p=[(23,-12),(23,-3),(26,-1),(50,-1),(54.5,3),(55,HA+13),(57,HA+15.5),(62,HA+15.5),(64.4,HA+13.6),(64.4,HA+11.2)]+grooves(63,5,HA)[::-1]+[(64.4,HA-10.6),(68.8,13.4)]+grooves(68,6,0)[::-1]+[(69.6,-11.6),(69.6,-14.4),(75,-14.4),(75,-13.2),(RT-.8,-13.2),(RT,-14),(RT,-21),(RT-.6,-21.6),(RB,-21.6),(RB,-36.6),(RB-1.4,-38),(77,-38),(77,-36.4),(73.5,-36.4),(73.5,-39.6),(72.3,-40.6),(62,-40.6),(60.5,-39),(60,-14),(56,-12)]
    b=rv(CR,p);N_=60;cu=[]
    for i in range(N_):
        if i in(20,21):continue
        a=6*i+3;cu.append(cyl(at(CR,RT+.6,a,-24),F,12,2.75))
    a0,a1=6*20-3+90*0,6*21+3
    gap=cq.Workplane(fr(CR,-24)).polyline([(( RB+0)*math.cos(math.radians(t)),(RB+0)*math.sin(math.radians(t))) for t in np.linspace(6*20-1.4,6*21+7.4,12)]+[(110*math.cos(math.radians(t)),110*math.sin(math.radians(t))) for t in np.linspace(6*21+7.4,6*20-1.4,6)]).close().extrude(12)
    b=scut(b,*cu,gap)
    b=cut(b,*[cyl(at(CR,34,60*i+30,-20),F,30,4.3) for i in range(6)],cyl(at(CR,34,0,-20),F,30,3.05),*[cyl(at(CR,83,a,-44),F,60,3.4) for a in(208,222,31)],cq.Workplane(fr(CR,-40)).center(0,91).rect(2,3).extrude(17))
    return big(b)
import inspect
exec(inspect.getsource(A.tensioner).replace('def tensioner','def tens2').replace('(15,f-12)','(14.4,f-12)'),{**vars(A)},globals())
tens2.__globals__.update(vars(A))
FN={'crank-pulley':crank_pulley,'ac-tensioner':lambda:tens2(AP,AT,HA,-34,27)}
if __name__=='__main__':
    for n in sys.argv[1:]:
        f=FN.get(n) or R[n]['fn'];w=f();w=w if hasattr(w,'vals') else cq.Workplane(obj=w);out(n,tocar(w))
