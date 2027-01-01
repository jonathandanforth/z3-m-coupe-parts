import sys;sys.path.insert(0,'/tmp')
from dq import *
g=lambda x,y:(1130+x/2.1,360+y/2.1)
P=dict(l0=(140,190),l1=(155,290),l2=(185,370),l3=(250,415),l4=(330,432),a1=(520,430),b0=(562,405),b1=(735,382),c0=(765,370),c1=(900,358),c2=(1020,352),c3=(1075,310),c4=(1108,250),r5=(1105,190))
for n,p in P.items():print(n,[(y,aty(g(*p),y)[0][[0,2]].round(0).tolist()) for y in(-150,-180,-200,-206)])
print('steps top')
Z=lambda x,y,z:atz(g(x,y),z)[0].round(0).tolist()
for n,p in dict(s1=(505,80),s1b=(550,370),s2=(705,80),s2m=(715,180),s2b=(750,350),fl0=(735,195),fl1=(828,185),fl2=(828,272),fl3=(735,275),bo0=(880,165),bo1=(978,230),bo2=(890,332),bo3=(830,270),bo4=(960,290),boR=(925,190)).items():print(n,[Z(*p,z) for z in(230,240,250)])
print('bolts',[(q,aty(g(*q),-196)[0].round(0).tolist()) for q in((1125,120),(1060,370))])
