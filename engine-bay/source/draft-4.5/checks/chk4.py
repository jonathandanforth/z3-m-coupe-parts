import sys,numpy as np,trimesh
sys.path[:0]=['work/cad3p'];sys.path.append('work')
import p3_zo as Z
from p3_zo import *
from p3_zq import ef
import ef2
print('COIL',COIL,'VQ VH VT CQ CH',VQ,VH,VT,CQ,CH,'CK',CK_,'PZ',PZ)
D='project/w/d3/light/'
for n in('crankshaft','pistons','connecting-rods','piston-pins','camshaft-intake','camshaft-exhaust','valves-intake','valves-exhaust','engine-block','cylinder-head'):
    m=trimesh.load(D+n+'.stl');v=np.array(ef(*m.vertices));l=ef2.loc(m.vertices)
    print(n,'EN lo',v.min(0).round(1),'hi',v.max(0).round(1),'| W q',l[:,1].min().round(1),l[:,1].max().round(1),'h',l[:,2].min().round(1),l[:,2].max().round(1),'u',l[:,0].min().round(1),l[:,0].max().round(1))
    if n in('pistons','piston-pins'):print('   u centers',sorted(round(float(np.array(ef(*c.vertices))[:,2].mean()),1) for c in m.split(only_watertight=False) if len(c.faces)>50)[:12])
# axis of the crank in the EN frame
P=np.array([(-6,y,333-.0396*(y-75)) for y in(-200,0,200,350)]);print('crank line in EN',np.array(ef(*P)).round(2).tolist())
print('bores up in EN',np.array(ef(*(P[1]+100*ef2.H*np.ones((1,3)),))).round(2)-np.array(ef(P[1])).round(2))
