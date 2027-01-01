import sys;sys.path.insert(0,'work')
from fr123 import *
c1=lambda x,y:np.array((180+x/3,560+y/3));c2=lambda x,y:np.array((380+x/1.8,180+y/1.8))
T=lambda n,a,b:print('%-22s'%n,tri((c1(*a),v1),(c2(*b),v2))[0].round(1),tri((c1(*a),v1),(c2(*b),v2))[1])
T('lip pad mark',(768,775),(978,662));T('lattice low front',(640,950),(788,885));T('port1 front end',(582,1083),(672,1062));T('port1 rear end',(873,1083),(862,1010));T('port2 rear',(1362,1083),(1108,915))
T('port1 top mid',(727,1018),(762,960));T('port1 bottom mid',(727,1150),(745,1112))
T('pocket 1-2 top',(970,985),(890,890));T('sensor hex',(885,1310),(915,1200))
T('step corner',(600,1265),(775,1215));T('duct ridge rear',(520,1275),(760,1215))
T('bolt boss front',(490,590),(480,590))
for q in(80,83,85,88):
    a=onpl([c1(727,1018),c1(727,1150),c1(582,1083),c1(873,1083),c1(727,1262),c1(727,1380),c1(727,968)],(0,q,0),(0,1,0));print(q,a[:,[0,2]].round(1).tolist())
