import sys;sys.argv=['x'];sys.path.insert(0,'work')
from ov5 import *
from ef2 import W
def P(n,pts,ax_,vs):
    print(n)
    for p in pts:
        for v in vs:
            l=on5(p,ax_,v);print('  ',p,ax_,v,'loc',l.round(0).astype(int).tolist(),'car',np.ravel(W(*l)).round(0).astype(int).tolist())
P('far wall foot at the front (c5L 200,380)->(105,1290)',[(105,1290),(180,1290)],'q',(-70,-85,-100))
P('front wall foot left of sprocket (20,1400)',[(40,1395)],'u',(225,215))
P('far wall mid (430,1195) top of floor?',[(430,1200),(700,1240)],'q',(-80,-95,-105))
P('front bulge bottom outer (190,1570),(300,1573)',[(190,1560),(300,1573)],'q',(125,115,100))
