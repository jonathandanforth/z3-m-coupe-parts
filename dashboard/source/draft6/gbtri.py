import sys; sys.argv=['x']
from ov6 import *
from scipy.optimize import least_squares
T=dict(qx=lambda u,v:(121.1+u*.9083,499.4+(v-444)*.9083), sj=lambda u,v:(181.65+u*.8352,420.2+v*.8352), ff=lambda u,v:(750.8+u*.3967,243+(v-984)*.3967))
P=dict(TL=dict(qx=(232,487),sj=(312,30),ff=(462,1180)),TR=dict(qx=(905,520),sj=(920,37)),BL=dict(qx=(230,570),sj=(312,108),ff=(462,1312)),BR=dict(qx=(903,650),sj=(922,112)),
 HTL=dict(qx=(463,543),sj=(537,70),ff=(870,1240)),HTR=dict(qx=(632,553),sj=(695,78)),HBR=dict(qx=(645,613),sj=(706,128)),HBL=dict(qx=(467,600),sj=(530,124)),LOCK=dict(qx=(547,570),sj=(618,93),ff=(1008,1278)),CAP=dict(qx=(180,510),sj=(258,60),ff=(368,1228)),
 LT=dict(qx=(218,480),sj=(297,28),ff=(428,1168)),RT=dict(qx=(920,520),sj=(932,37)))

R={}
for n,d in P.items():
    f=lambda X:np.concatenate([proj(C[k],X)[0]-T[k](*d[k]) for k in d])
    r=least_squares(f,[-300,1040,680]); R[n]=r.x; print(n,np.round(r.x,1),'px',np.round(np.linalg.norm(f(r.x).reshape(-1,2),axis=1),1))
pickle.dump(R,open('work/ov/gb_pts.pkl','wb'))
for n in('glove_box','lower_end','lower_end_outer','glove_box_frame','lower_closing','passenger_cover'):
    m=trimesh.load(f'w6/dash_{n}.stl'); print(n,m.bounds.round(0).tolist())
for n in('glove_box_handle','glove_box_lock','dash_lower_end_button'):
    m=trimesh.load(f'dashboard/stl/{n}.stl'); print(n,m.bounds.round(0).tolist())
# cover lower edge (rear-lower) profile vs X
m=trimesh.load('w6/dash_passenger_cover.stl'); lid=trimesh.load('w6/dash_glove_box.stl')
for x in(-250,-350,-450,-550,-620):
    s=m.section([1,0,0],[x,0,0]); v=s.vertices; i=v[(v[:,2]<760)&(v[:,1]>900)]; j=i[i[:,2].argmin()]; b=i[i[:,1].argmax()]
    l=lid.section([1,0,0],[x,0,0]); print(x,'cover low',j.round(0),'lid',None if l is None else (l.vertices[:,1:].min(0).round(0),l.vertices[:,1:].max(0).round(0)))
def at(k,uv,x):
    d=ray(C[k],np.array(T[k](*uv),float)); 
    o=C[k][3:6]; d=np.ravel(d[1] if isinstance(d,tuple) else d); s=(x-o[0])/d[0]; return (o+d*s).round(1)
print('qx right end of lid', [at('qx',(905,v),-561) for v in(520,560,600,640,650)]); print('sj', [at('sj',(921,v),-561) for v in(37,60,90,112,130)])
print('outer piece left edge qx',[at('qx',(918,v),-568) for v in(520,560,600,650)]); print('outer lower right', at('qx',(1055,635),-630),at('qx',(1000,658),-600),at('qx',(1068,530),-635))
print('left end of lid qx',[at('qx',(231,v),-224) for v in(487,530,560,580)],'ff',[at('ff',(462,v),-224) for v in(1180,1240,1290,1312)])
print('strip rail left tip',at('qx',(98,530),-165),at('ff',(297,1205),-165))
