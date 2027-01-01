from sv import *
import trimesh
v=np.load('v1.npy');R=Ro.from_rotvec(v[:3]).as_matrix();C=-R.T@v[3:6];f=v[6]*1000
def ray(u,w): d=R.T@np.array([(u-W/2)/f,(w-H/2)/f,1]);return d/np.linalg.norm(d)
def on(u,w,ax,val): d=ray(u,w);return (C+d*(val-C[ax])/d[ax]).round(0).tolist()
m=trimesh.load('trim-parts/car/trim_luggage_cover_lip.stl');print('lip',m.bounds.round(0).tolist())
sec=m.section([1,0,0],[300,0,0]);print(sec.bounds.round(0).tolist())
L=lambda x,y:(x/3+500,y/3+240);RR=lambda x,y:(x/3+1000,y/3+240)
print('pull edge at Z 816')
for n,p in dict(Ltop=L(530,262),L1=L(545,300),L2=L(575,340),L3=L(640,368),L4=L(760,398),L5=L(1000,425),Rtop=RR(1080,340),R1=RR(1060,390),R2=RR(1000,415),R3=RR(880,440),R4=RR(700,460),mid=RR(100,460)).items(): print(n,on(*p,2,816))
from trimesh.ray.ray_triangle import RayMeshIntersector
vv=m.vertices
for x in (0,100,200,300,350,400,440,461):
    s=vv[(abs(vv[:,0]-x)<8)];print('model lip X',x,'rear Y',s[:,1].max().round(0) if len(s) else None)
print('steel tab ends Z816: L',on(*L(465,250),2,816),'R',on(*RR(1137,342),2,816))
print('--- side trim lower inner edge (right car side) by assumed Z')
for z in (735,755,775,795):
    print(z,[on(*p,2,z)[:2] for p in ((1440,427),(1505,480),(1568,532))])
print('left inner shade edge',[on(*p,2,795)[:2] for p in ((578,335),(540,372),(480,420),(430,450))])
print('model Padded R nearest'); m=trimesh.load('m/Padded_side_trim_behind_the_door_right__Padded_side_trim_behind_the_door_right_0.stl');V=m.vertices
for y in (2300,2400,2450,2500,2550,2600,2700):
    s=m.section([0,1,0],[0,y,0])
    if s is not None:
        q=s.vertices;q=q[q[:,2]>600];i=q[:,0].argmax();print(y,'innermost',q[i].round(0).tolist(),'lowest',q[q[:,2].argmin()].round(0).tolist(),'top',q[q[:,2].argmax()].round(0).tolist())
print('seam R',[ (z,on(1600,480,2,z)[:2],on(1572,528,2,z)[:2]) for z in (780,810,840)])
import glob
w=trimesh.util.concatenate([trimesh.load(f) for f in glob.glob('m/Rear_side_carpet_right*')+glob.glob('m/Cargo_side_wall_right*')+glob.glob('m/Side_carpet_service_flap_right*')])
from trimesh.ray.ray_triangle import RayMeshIntersector
r=RayMeshIntersector(w)
def hit(u,v_):
    l,i,_=r.intersects_location([C],[ray(u,v_)]);
    return l[np.linalg.norm(l-C,axis=1).argmin()].round(0).tolist() if len(l) else None
print('flap knobs',hit(1500,636),hit(1445,747))
print('flap outline',[(p,hit(*p)) for p in ((1420,760),(1475,650),(1510,590),(1570,545),(1605,570),(1630,620),(1635,690))])
print('label',[hit(*p) for p in ((1520,655),(1575,715),(1512,670),(1560,732))])
print('loops master at Y',2626,'photo loop L/R on walls',hit(1378,690))
print('sill marks at Y3092 Z616:',[ (n,on(u,y,2,z)) for n,u,y,z in (('mid cap L',844,973,616),('mid cap R',1200,980,616),('sq L',992,947,636),('sq R',1050,948,636),('slot1',663,960,623),('slot6',805,975,623),('outer cap L',461,842,689),('outer cap R',1575,868,689))])
print('=== holder')
for y in (2800,2850,2872,2900,2950,3000): print(y,'L screw',on(381,534,1,y),'R low dot',on(1655+0,580,1,y),'R up dot',on(1656,567,1,y),'L tip bottom',on(378,574,1,y))
