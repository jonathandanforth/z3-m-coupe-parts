"""Draft 13.10: trim on the inside of the door sill. Top 3 mm lower (Z 359.5), rear end at Y 1640, and from Y 1440 back the inner shoulder draws in by 5 mm and down by 3, read from an open-door photo with a solved camera (link in the README)."""
import sys; sys.path[:0]=['work/w/build']
from base import *; import bspl
from scipy.interpolate import CubicSpline,PchipInterpolator as PI
q=np.array([(645,308),(646.2,314),(648.4,322),(653,335),(659,349),(662,353.6),(665.6,357),(669,358.8),(672,359.5),(681,359.5),(684,358.4),(685.2,356),(685.4,344)],float)
def sm(t): t=np.clip(t,0,1); return t*t*(3-2*t)
def prof(y,n=61):
    w=sm((q[:,1]-312)/24)*sm((681.5-q[:,0])/9)*sm((y-1440)/135); p=q+np.c_[5*w,-3*w]; s=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]; f=PI(s,p); d=np.linspace(0,s[-1],n); P=f(d); T=np.gradient(P,d,axis=0)
    for _ in range(2): P[1:-1]=(P[:-2]+2*P[1:-1]+P[2:])/4      # round the corners left by the few points
    T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; N=np.c_[T[:,1],-T[:,0]]; return P,P+N*2.2
def wire(y):
    A,B=prof(y,31); V=lambda P:[Vector(float(a),y,float(b)) for a,b in P]; e=Edge.make_spline(V(A)); f=Edge.make_spline(V(B)[::-1]); return Wire([e,Edge.make_line(e@1,f@0),f,Edge.make_line(f@1,e@0)])
fx=lambda s:s if s.volume>0 else -s
s=[fx(Solid.extrude(Face(wire(976.6)),Vector(0,1440-976.6,0))),fx(Solid.make_loft([wire(float(y)) for y in np.linspace(1440,1575,10)],False)),fx(Solid.extrude(Face(wire(1575.)),Vector(0,65,0)))]; print([(q.is_valid,round(q.volume/1e3,1)) for q in s])
s=one(s[0]+s[1]+s[2])
for y in(1029,1169,1309,1449,1579):      # clip ribs behind, a guess
    w=5*sm((y-1440)/135)*.6; s=one(s+(bx(656+w,658.4+w,y-9,y+9,318,343)&prx([(900,300),(1700,300),(1700,342),(900,342)],650,667)))
print(s.is_valid,len(s.faces())); export_step(s,'sill_inner_trim.step')
