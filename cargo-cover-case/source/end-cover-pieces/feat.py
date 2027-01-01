import numpy as np
from loc import f,px,F
from ed import hs
from asm import lift
np.set_printoptions(precision=1,suppress=True)
def top(n,p,H):   # photo pick on the top of something H above the skin
    p=np.array(p,float);z=np.full(len(p),5.)
    for _ in range(40): z=.5*z+.5*(F[n](px(p,z))+H)
    q=px(p,z);b=F[n](q);return f(n,np.c_[q,b])
for nm,n,p,H in (('long rib low','E',[(147.5,110),(143.6,113),(142.8,122),(143.2,131),(145.4,134)],4),('long rib tall','E',[(145.4,134),(147,150),(149,166.5)],10),('long rib foot','E',[(149,172.5)],1),
 ('L left','E',[(143.6,85.5),(147.7,108.7)],8),('L right a','E',[(154,86),(156,91.5)],8),('L right b','E',[(154.8,97),(153.6,113.5)],3),('L web edge','E',[(147,97.8),(154,97.5)],4),('L bar','E',[(147,110.5),(153.5,111)],3),
 ('R left','E',[(189.7,99),(193,112),(191.7,130)],9),('R right','E',[(201.3,103),(207.8,127)],9),('R web edge','E',[(194,116),(203,115.5)],6),
 ('diag','E',[(197.5,131),(201,148.5)],1),('diagC','C',[(132.3,38),(142.7,52)],0),('gusset','E',[(207.8,127),(212.8,127)],2),
 ('tab','E',[(164.8,161),(185.8,158.5),(168.8,170.5),(183.5,169)],3),
 ('stubA','A',[(82.5,68.5),(96,76)],3)):
    print(nm);print(top(n,p,H))
# flange of the front piece
q=np.array([(33,11),(40,15),(50,19.6),(62,23.4),(80,24.7),(97.5,24.3)],float);print('flange base');print(f('A',np.c_[px(q,2.),np.full(6,2.)]))
q=np.array([(32.5,6),(40,10),(50,14.2),(62,17.5),(80,20.3),(98,21.5)],float);z=np.array([11.5,11.5,11.5,10.5,9.5,8.5]);print('flange top');print(f('A',np.c_[px(q,z),z]))
print('scan rib heights')
for x,y in ((144.5,105),(147.4,159),(147,150),(193,108),(200.5,122),(153,90),(170,160)):
    d=[(hs(x+i,y+j)) for i in np.arange(-2,2.1,.5) for j in (-1,0,1)];print((x,y),'top %.1f skin %.1f'%(max(d),F['E'](np.array([[x,y]]))[0]))
