"""Back of the grab handle's upper end, from a photo of a loose left handle, scaled on its locating post and screw ear (same places as the drilled hole and the ear's hole seen through the card)."""
import numpy as np
from shapely.geometry import Polygon as SP
import doorcut as DC
_a=np.array([1240.,533.]); _b=np.array([1458.,795.]); A=np.array(DC.DRILL); B=np.array(DC.HOLE)
_z=lambda v:complex(v[0],-v[1]); _k=complex(B[0]-A[0],B[1]-A[1])/_z(_b-_a)
def Q(P): return [(A[0]+(_k*_z(np.array(p,float)-_a)).real,A[1]+(_k*_z(np.array(p,float)-_a)).imag) for p in P]
RIM=SP(Q([(1212,440),(1270,455),(1370,510),(1460,590),(1530,670),(1562,730),(1562,800),(1545,860),(1510,915),(1460,950),(1390,967),(1290,962),(1190,940),(1120,900),(1080,840),(1055,760),(1048,690),(1060,640),(1080,600),(1110,530),(1160,465)])).buffer(-3).buffer(6).buffer(-3)
FOAM=SP(Q([(1215,480),(1262,492),(1345,545),(1405,610),(1480,665),(1520,745),(1520,830),(1490,885),(1430,915),(1300,915),(1200,895),(1130,850),(1100,780),(1092,700),(1100,640),(1130,570),(1165,505)])).buffer(-2).buffer(4).buffer(-2)
BOX=SP(Q([(1160,668),(1398,668),(1396,900),(1232,890),(1135,845),(1135,720)]))
EAR=SP(Q([(1405,615),(1455,690),(1505,760),(1510,815),(1480,865),(1430,905),(1390,905),(1398,760)])).buffer(-1).buffer(2).buffer(-1)
SWH=SP(Q([(1318,712),(1385,702),(1396,740),(1390,900),(1340,870),(1308,800),(1303,745)]))
SCALE=1/abs(_k)
if __name__=='__main__':
    import doorbase as d; print('px/mm',SCALE,'rot',np.degrees(np.angle(_k))); f=lambda p:np.round(p.bounds,1).tolist(); print('RIM',f(RIM),'CUT',f(DC.CUT),'HSP',f(d.HSP),'SWP',f(d.SWP),'EAR',f(EAR),'FOOT',f(DC.FOOT),'BOX',f(BOX),'SWH',f(SWH)); print('CUT outside RIM mm2',DC.CUT.difference(RIM).area,'HSP-RIM',d.HSP.difference(RIM).area,'RIM-HSP',RIM.difference(d.HSP).area,RIM.area); print(np.round(d.YZ[[0,3,8,13,18,22,25]],1).tolist(),np.round(d.Q[[0,3,8,13,18,22,25],2:],1).tolist())
