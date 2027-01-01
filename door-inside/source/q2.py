exec(open('work/w/q1.py').read().split("print('notch")[0])
import trimesh
T=[(355,1050),(372,1032),(400,1035),(480,1083),(560,1130),(573,1145),(560,1165),(480,1172),(430,1165),(400,1145),(370,1100)]
print('pressing',[at('b',q,lambda z:face(z)+3,CB)[1:] for q in T])
print('groove',[at('b',q,lambda z:face(z)+3,CB)[1:] for q in((1420,1103),(800,1124),(1700,1090),(560,1085),(470,1030))])
print('rear steel edge',[at('b',q,680,CB)[1:] for q in((180,720),(188,738),(196,800),(203,850))])
s=trimesh.load('m/Door_striker_left.stl'); 
for y in(1912,1925,1933): 
    c=s.section([0,1,0],[0,y,0]); print(y,[ (e.min(0).round(1).tolist(),e.max(0).round(1).tolist()) for e in c.discrete])
l=trimesh.load('m/Door_latch_left.stl')
for y in(1915,1931): print('latch',y,[(e.min(0)[[0,2]].round().tolist(),e.max(0)[[0,2]].round().tolist()) for e in l.section([0,1,0],[0,y,0]).discrete])
