"""Shared outlines and depth fields of the door panel, used by doors.py (panel, pocket, molding) and doors2.py (everything mounted on it)."""
from base import *
from hf import surf,behind,off
import doorfield as F
from doorfield import D,M,SP,LS,rnd,curve,YS,ZS,unary_union
from stitch import stitches
A='Door trim'; PH='straight-on photos of both doors of a stock 1999 M Coupe and a close-up of a second one (listings, links in the README), BMW repair manual photos R51 0658, 0659 and 1742 and photos of the loose panel, front and back; cameras of five door photos solved together; depth from BMW\'s hip room (54.1 in) and shoulder room (51.7 in), about 1 cm'
from build123d.topology.shape_core import SkipClean; SkipClean.clean=False
_C={}
import time as _tm; _T=[_tm.time()]
def tick(n): print(f'   {n} {_tm.time()-_T[0]:.0f}s',flush=True)
def bh(k,X=None,t=0.):                     # everything outward of a depth field, moved outward by t
    if (k,t) not in _C: _C[k,t]=behind(off(X,YS,ZS,t) if t else X,YS,ZS,120)
    return _C[k,t]
def pz(g,x0,x1):                           # prism from a shapely outline
    o=None
    for q in (g.geoms if hasattr(g,'geoms') else [g]):
        q=q.simplify(.1)
        if q.geom_type!='Polygon' or q.is_empty or q.area<.3: continue
        f=Face(Wire.make_polygon([Vector(x0,a,b) for a,b in np.array(q.exterior.coords)[:-1]],close=True),[Wire.make_polygon([Vector(x0,a,b) for a,b in np.array(r.coords)[:-1]],close=True) for r in q.interiors]); s=Solid.extrude(f,Vector(x1-x0,0,0)); s=s if s.volume>0 else Solid.extrude(-f,Vector(x1-x0,0,0)); o=s if o is None else o+s
    return o
main_=bh('m',F.MAIN); mi=bh('m',F.MAIN,3.2)
fl0=bh('f',F.FLOOR); fl1=bh('f0',F.FLOOR+2.5)
# outlines used by the lower panel
BZ=[(610,371),(613,366),(619,364.3),(698,363.6),(711,366.5),(717,376),(715.6,428),(711,435.5),(701,438.6),(619,440.6),(612.5,438.5),(610,433)]
BZP=rnd(SP(M(F.soft(BZ),664)),5); INSH=BZP.buffer(-4.5)
HS=[(783.5,376),(785,365),(791,357),(800,352.6),(816,351.4),(836,353),(852,355.8),(861,361.5),(863,372),(853,389),(838,405),(812,412),(799,404),(789,391)]
HSP=rnd(SP(M(F.soft(HS),656)),6); SWP=rnd(SP(M(F.soft([(788,366),(793,359.8),(801,357),(818,359),(829,362.5),(831,369),(825,379),(815,389),(806,392),(799,387),(791,377)]),644)),4)
def rs(P,n):
    P=np.array(P,float); from scipy.interpolate import PchipInterpolator as CS; t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P[:,:2],axis=0),axis=1))]; return CS(t,P)(np.linspace(0,t[-1],n))
#      u     v    half height, front x, back x
GH=np.array([(650.6,493,16.6,610.4,633),(668,493,16.6,609.6,633.5),(692,490.5,16.8,608.6,635),(735,475,17,609.6,638.5),(780,441.5,17,613.8,643),(812,412,16.4,618.6,648),(834,389,15.4,623.5,655),(845,371.5,14.2,630.5,661),(849,363,11.8,634.5,663),(851,358.6,8.2,638.5,664),(852,356.4,4.,643,665)],float)
Q=np.vstack([rs(GH[:9],22),GH[9:],]) if 0 else rs(GH,26); YZ=np.array([D(q[0],q[1],(q[3]+q[4])/2) for q in Q]); T_=np.gradient(YZ,axis=0); T_/=np.linalg.norm(T_,axis=1)[:,None]; N_=np.c_[-T_[:,1],T_[:,0]]; N_*=np.sign(N_[:,1])[:,None]
def ghs(k,n=26,g=0.):
    h=Q[k,2]+g; x0,x1=Q[k,3]-g,Q[k,4]+g; o=[]
    for a in np.linspace(0,2*np.pi,n,endpoint=False):
        c,q=math.cos(a),math.sin(a); e=.62 if c<0 else .4; X=(x0+x1)/2+(x1-x0)/2*np.sign(c)*abs(c)**e; H=h*np.sign(q)*abs(q)**(.72 if c<0 else .5); o.append((X,YZ[k,0]+N_[k,0]*H,YZ[k,1]+N_[k,1]*H))
    return o
import math
gh=one(loops([ghs(k) for k in range(26)]))
zone=SP([tuple(p) for p in np.r_[YZ[:9]+N_[:9]*17.3,(YZ[:9]-N_[:9]*17.3)[::-1]]]).buffer(0); zone=zone.union(SP([(YZ[0,0]+.35,YZ[0,1]-17.3),(YZ[0,0]+.35,YZ[0,1]+17.3),(YZ[2,0],YZ[2,1]+17.3),(YZ[2,0],YZ[2,1]-17.3)])).buffer(.3).difference(F.INS.buffer(4.2))
CP=[(937,554),(950,412),(1331,402),(1481,402),(1623,404),(1793,543),(1844,689)]        # clips, on foam pads: middle between BMW picture R51 1743 laid over the card's outline and the holes in the bare door (door-inside); the two sources differ by up to 18 mm in height
PADS=unary_union([SP([(y-17,z-11),(y+17,z-11),(y+17,z+11),(y-17,z+11)]).buffer(3) for y,z in CP]).intersection(F.OUT)
def CAR(s,mirrored=False): k=-1 if mirrored else 1; return Pos(k*F.X0,0,560)*Rot(0,-k*math.degrees(F._th),0)*Pos(-k*668,0,-560)*s
def CARD(s): return Pos(668,0,560)*Rot(0,math.degrees(F._th),0)*Pos(-F.X0,0,-560)*s          # car to card frame
def shift(keep=(),mirrored=()):            # finished parts into the car's axes
    for r in REG:
        if r['name'] not in keep: r['sol']=CAR(r['sol'],r['name'] in mirrored)
BACK=676.8; EB=lambda y:float(F.E(y))      # back of the card's rim and clip pads, 1.2 mm in front of the steel's raised face
