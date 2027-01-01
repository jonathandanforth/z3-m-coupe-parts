import sys;sys.argv=['x'];sys.path.insert(0,'work')
from ov5 import *
A={'floor corner left front (863,1876)':(863,1876),'bottom left (900,1908)':(900,1908),'bottom mid (1140,1930)':(1140,1930),'bottom r (1255,1905)':(1255,1905),'right low (1322,1808)':(1322,1808),'right (1332,1700)':(1332,1700)}
for n,a in A.items():print(n,'h-256',on5(a,'h',-256.).round(0)[:2],'h-240',on5(a,'h',-240.).round(0)[:2],'q190',on5(a,'q',190.).round(0)[[0,2]],'q170',on5(a,'q',170.).round(0)[[0,2]],'q150',on5(a,'q',150.).round(0)[[0,2]])
print('level sensor hole',[ (q,on5((1037,1707),'q',q).round(0).tolist()) for q in(130,150,170,190)])
