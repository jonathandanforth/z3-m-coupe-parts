import sys;sys.argv=['x'];sys.path.insert(0,'work')
from ov5 import *
from ef2 import W
for n,p in(('step low',(421,1416)),('step up',(447,1343)),('fold A',(500,1405)),('fold B',(647,1364)),('fold C',(710,1322)),('fold D wall',(745,1240)),('hump hi',(674,1410)),('hump lo',(558,1451)),('hump tip',(495,1437)),('arc near rim',(714,1468)),('arc top',(660,1432)),('deep edge far',(822,1235)),('deep edge near',(825,1475)),('sprocket c',(88,1335)),('foot front hole',(44,1378)),('foot rear hole',(339,1396)),('foot far hole',(206,1136)),('big hole outlet',(226,1390)),('pickup flange',(290,1290))):
    print(n,p,[tuple(on5(p,'h',h).round(0).astype(int).tolist()) for h in(-40,-60,-80,-100,-120,-140)])
for n in('oil-pump','oil-pickup','oil-pump-shaft','oil-pump-bolts','oil-pump-sprocket','oil-pump-nut'):
    import os
    for f in(f'work/n45/{n}.stl',f'project/w/d3/stl/{n}.stl'):
        if os.path.exists(f):
            m=trimesh.load(f);from ef2 import loc;v=loc(m.vertices);print(n,f[:8],v.min(0).round(1),v.max(0).round(1));break
