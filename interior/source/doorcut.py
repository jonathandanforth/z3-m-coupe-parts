"""Opening in the card behind the upper end of the grab handle, from the straight close-up, scaled on two melted studs and the drilled hole (15.9 px/mm)."""
import numpy as np, shapely
HD=np.array([15.6,6.2])          # upper end of the handle on the card: photo camera of 30 Dec against the loose card laid flat
from shapely.geometry import Polygon as SP
S=np.array([[210,116],[526,874],[689,426]],float); T=np.array([[1185.8,705.],[1234.6,709.6],[1214.6,686.5]])+HD
# similarity with mirror allowed, least squares
from itertools import product
best=None
for m in(1,-1):
    A=[];b=[]
    for (u,v),(y,z) in zip(S,T): A+=[[u,-m*v,1,0],[v,m*u,0,1]] if 0 else [[u,v*m,1,0],[-v if 0 else 0,0,0,0]]
    s=S*[1,m]; c=s-s.mean(0); d=T-T.mean(0); H=c.T@d; a=np.arctan2(H[0,1]-H[1,0],H[0,0]+H[1,1]); R=np.array([[np.cos(a),np.sin(a)],[-np.sin(a),np.cos(a)]]); k=(np.sum((c@R)*d))/np.sum(c*c); e=np.linalg.norm((c@R)*k-d,axis=1).max()
    if best is None or e<best[0]: best=(e,m,R,k,s.mean(0),T.mean(0))
E_,M_,R_,K_,S0,T0=best
def Q(P): P=np.array(P,float)/.95; return ((P*[1,M_]-S0)@R_)*K_+T0
P_=[(875,235),(960,245),(1100,295),(1240,370),(1280,400),(1297,440),(1290,600),(1270,740),(1245,860),(1190,1000),(1120,1110),(1060,1160),(1000,1175),(940,1160),(870,1110),(790,1040),(740,980),(700,880),(640,740),(570,590),(563,570),(590,555),(640,553),(770,570),(805,560),(822,510),(840,420),(862,260)]
CUT=SP(Q(P_)).buffer(-.8).buffer(1.6).buffer(-.8)
FOOT=SP(Q([(795,730),(870,728),(1000,775),(1250,838),(1235,880),(1190,950),(1130,1010),(1080,1045),(980,1062),(900,1035),(830,985),(770,920),(760,890),(825,835)])).buffer(-.4).buffer(.8).buffer(-.4)
HOLE=tuple(Q([(1065,915)])[0]); RIBS=[[tuple(p) for p in Q([(870,835),(940,910)])],[tuple(p) for p in Q([(765,900),(880,840)])],[tuple(p) for p in Q([(830,985),(945,910)])]]; MARK=tuple(Q([(962,815)])[0]); DRILL=tuple(Q([(655,405)])[0])
if __name__=='__main__': print('fit',round(E_,1),'mm mirror',M_,'px/mm',round(1/K_,2)); print(np.round(CUT.bounds,1),np.round(np.array(CUT.exterior.coords)[::6],1).tolist()); print('hole',np.round(HOLE,1),'drill',np.round(DRILL,1))
