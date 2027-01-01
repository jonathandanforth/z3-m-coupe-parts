import numpy as np
from fit import ray,L
f=lambda x,y:(1275-75+(x-1280)*150/640,540-75+(y-640)*150/640)
bl,tl=f(1345,1065),f(1362,800)
br=f(1775,1190);tr=f(1858,940);bf=f(1410,785);btl=f(1420,727);btr=f(1850,850)
B=ray(L,bl,0);print('BL',B)
for z in (8,9,10,10.4,11,12,13): print(z,ray(L,tl,z)-B, 'backleaf-far corner',ray(L,btl,z)-B)
print('bottom strap',ray(L,br,0)-B,np.linalg.norm(ray(L,br,0)-B))
for z in(9,10,11,12): print('top strap',z,ray(L,tr,z)-B, 'rim',ray(L,btr,z)-B)
d=np.array([.887,-.461]);n=np.array([.461,.887])
print('---')
def onplane(p,q=0):
    a=ray(L,f(*p),0)-B;b=ray(L,f(*p),10)-B;t=(q-a[:2]@n)/((b-a)[:2]@n);r=a+t*(b-a);return round(r[:2]@d,2),round(r[2],2)
for nm,p,q in[('boss c',(1543,948),0),('boss L',(1345+(222-95)/1.26,948),0),('boss R',(1345+(470-95)/1.26,948),0),('hole c, raised 1',(1571,980),-1),('hole c',(1571,980),0),('flare line',(1410,785),0),('slot edge top',(1755,975),0),('slot edge bottom',(1748,1085),0),('strap top near',(1775,905),0),('strap far',(1865,880),2.5),('bot strap far',(1835,1130),2.5)]: print(nm,onplane(p,q))
