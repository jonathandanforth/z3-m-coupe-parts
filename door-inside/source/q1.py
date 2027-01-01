import sys; sys.path[:0]=['work/w/src','work/w']; import os; os.chdir('work/w')
from remap import *; from remap import _n,_z
def at(cam,uv,x,cc):
    c,d=ray(_z[cam],np.array([uv],float)-cc); f=x(560) if callable(x) else x
    for _ in range(5): k=(f-c[0])/d[0,0]; Q=c+d[0]*k; f=x(Q[2]) if callable(x) else x
    return Q.round().astype(int).tolist()
CA=(768,1024);CB=(1024,682.5)
print('notch in a on face:',at('a',(835,1676),face,CA),at('a',(866,1673),face,CA),'far edge',at('a',(834,1705),face,CA),at('a',(875,1698),face,CA))
print('opening in b on face:',[at('b',q,face,CB) for q in((238,726),(251,790),(188,738),(195,797))])
print('opening in c on face:',[at('c',(2048-u,v),face,CB) for u,v in((1828,743),(1812,807),(1868,757),(1872,811))])
raw=lambda y,z:new([[691.,962+(y-962)*(691+352)/1058,601+(z-601)*1043/1058]])[0].round().astype(int).tolist()
for q in((1893,710),(1823,545),(1833,609),(1857,583),(924,554),(937,411),(960,730),(903,745),(1325,406.6),(1480,407),(1627,410.5),(1605,413),(1484,711),(1761,675),(1750,603),(1176,747)): print(q,raw(*q))
# card edge in the yellow photos (displayed px*1.024), on face
for n,L in dict(b=[(210,440),(255,600),(300,745),(345,860),(460,970),(680,1072),(1190,1064),(1750,1045)],).items(): print('card edge',n,[at(n,(u*1.024,v*1.024),lambda z:face(z)-4,CB) for u,v in L])
print('card edge c',[at('c',(2048-u*1.024,v*1.024),lambda z:face(z)-4,CB) for u,v in((1820,460),(1770,640),(1700,800),(1620,900),(1310,1073),(815,1060),(230,1035))])
print('----')
nl=lambda p:new([p],lean=False)[0].round().astype(int).tolist()
for n,p in dict(strap_pin=(746,816,627),strap_wall=(746,890,627),boot=(742,890,505),beamF=(784,1250,493),beamR=(784,1700,493),bracket=(768,1752,511),frontwall=(691,890,500),frontwall2=(740,884,500),cap=(678,870,785)).items(): print(n,p,nl(p))
CDm=(768,1024)
for n,(u,v) in dict(h1=(849,1059),h2=(1294,907),h3=(1483,819),pin=(782,1088)).items(): print(n,[at('d',(1536-u,v),x,CDm) for x in(735,745,755)])
print('front wall from b/c card front edge',at('b',(1890*1.024,600*1.024),face,CB))
b=np.array([(208,862),(250,895),(290,930),(312,960),(318,1000),(325,1080),(345,1140),(370,1180),(400,1200),(490,1205),(1000,1185),(1500,1163),(1750,1152),(1800,1125),(1840,1080)])
print('raised outline',[at('b',q,690,CB)[1:] for q in b])
print('slots',[at('b',q,768,CB)[1:] for q in((362,1188),(385,1193),(1866,1130),(1882,1130))])
import trimesh
for f in ('m/Side_airbag_case_left.stl','m/Door_striker_left.stl','m/Door_latch_left.stl','m/Side_window_part_inside_the_door_left.stl','m/Door_sound_insulation_left.stl'):
    try: print(f,trimesh.load(f).bounds.round().tolist())
    except Exception as e: print(f,e)
s=trimesh.load('m/Door_striker_left.stl')
for q in s.split(): print('striker body',q.bounds.round(1).tolist())
l=trimesh.load('m/Door_latch_left.stl')
for q in l.split(): print('latch body',q.bounds.round(1).tolist())
