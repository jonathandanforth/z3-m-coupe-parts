import numpy as np, trimesh, shapely, doorfield as F
D='work/w/nt/doorstl/'; out={}
ys=np.arange(922,1290,16.); zs=np.arange(712,384,-16.); G=np.array([(560.,y,z) for z in zs for y in ys])
# card frame -> car (interior axes) -> stretched -> car model's axes
def toM(Q): P=F.tocar(Q); P[:,1]=1820+1.0147*(P[:,1]-1820); return P+np.c_[0*P[:,0],11+9*(P[:,1]-904)/930,0*P[:,0]+4]
o=toM(G); e=toM(G+[1,0,0])-o
best=np.full(len(G),np.inf)
for n in('door_shell','door_sealant','door_loom','door_insulation','door_impact_beam','door_front_cap','door_spot_welds'):
    t=trimesh.load(D+n+'.stl'); l,i,_=t.ray.intersects_location(o,e,multiple_hits=True)
    for p,k in zip(l,i): best[k]=min(best[k],(p-o[k])@e[k])
S=(560+best-668).reshape(len(zs),len(ys)); from scipy.interpolate import RegularGridInterpolator as RG
B=RG((F.YS,F.ZS),F.BACKF-668)(G[:,1:]).reshape(S.shape); W=RG((F.YS,F.ZS),F.PWALL+2-668)(G[:,1:]).reshape(S.shape)
TB=F.rnd(shapely.unary_union([F.OPEN.buffer(3),F.SP([(980,518),(995,402.5),(1264,402.5),(1270,476),(1273,518)])]),7); pt=shapely.contains(TB.buffer(2.2),shapely.points(G[:,1:])).reshape(S.shape)
d=np.where(pt,np.maximum(W,np.where(G[:,2].reshape(S.shape)>515,B,0)),B); gap=S-d
print('steel behind the flat face, mm'); print('z\\y',*(f'{int(y):4d}' for y in ys)); [print(int(z),*(f'{v:4.0f}' if v<90 else '   .' for v in r)) for z,r in zip(zs,S)]
print('gap between the panel/pocket and the steel'); [print(int(z),*(f'{v:4.0f}' if v<90 else '   .' for v in r)) for z,r in zip(zs,gap)]; print('least',np.nanmin(gap).round(1))
