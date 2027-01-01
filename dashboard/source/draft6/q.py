from geo import *
np.set_printoptions(suppress=True,precision=0)
zb=lambda x:np.interp(np.abs(x),[0,150,300,450,560,620,665],[894,892,886,872,852,838,823])
def onz(uv,f):
    z=np.full(len(uv),880.)
    for _ in range(20): P=on(uv,z=z); z=f(P[:,0]) if f.__code__.co_argcount==1 else f(P[:,0],P[:,1])
    return P
for n,b in(('L',BACK_L),('R',BACK_R)): print('back',n,onz(np.array(b,float),zb).round().tolist())
print('rim/top at y', [ (y,on((600,577),y=y).round().tolist(),on((600,765),y=y).round().tolist()) for y in(1040,1070,1100)])
print('rim L/R', [(y,on((345,705),y=y).round().tolist(),on((868,682),y=y).round().tolist()) for y in(1040,1070,1100)])
print('crest', [(y,on((600,545),y=y).round().tolist()) for y in(900,950,1000,1040)])
print('fascia low L',[on(p,y=y).round().tolist() for p,y in(((185,862),910),((300,872),965),((480,862),1035),((700,808),1075),((800,820),1085))])
print('pass low',[on(p,y=y).round().tolist() for p,y in(((1768,767),910),((1680,766),945),((1600,770),975),((1500,779),1005),((1400,789),1035),((1300,803),1070))])
print('lid bot',[on(p,z=z).round().tolist() for p,z in(((1345,682),800),((1500,672),800),((1660,662),795),((1345,682),815),((1500,672),815),((1660,662),805))])
print('lid top',[on(p,z=z).round().tolist() for p,z in(((1340,538),885),((1460,531),885),((1590,545),870),((1340,538),900),((1460,531),900))])
print('nose',[on(p,y=y).round().tolist() for p,y in(((1350,715),1080),((1500,710),1050),((1650,700),1000))])
