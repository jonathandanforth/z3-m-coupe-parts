from tl_dims import *
s5=lambda u:(lambda u:u**3*(10-15*u+6*u*u))(np.clip(u,0,1))
dY=lambda x,z:27*s5((np.abs(x)-490)/190)*(1-s5((np.abs(x)-705)/135))*s5((z-425)/165)*(1-s5((z-735)/90))
sh=lambda x,z:3007.8-.452*(x-520)+.035*(z-640)
print('pt x z oldY newY sheet gap(new-sheet) slope')
for n,x,z in [(q[3],q[0],q[1]) for q in TB]+[('stud',*q) for q in TS]+[('edge',385,650),('edge',715,650),('edge',700,590),('top',560,752)]:
    x,z=float(x),float(z); print(n,x,z,round(float(TL.y(x,z))),round(float(TL.y(x,z)+dY(x,z))),round(sh(x,z)),round(float(TL.y(x,z)+dY(x,z)-sh(x,z))),[round(float(g),2) for g in TL.grad(x,z)])
R='m-coupe-master/for-lights-2026-12-29/'
for n in ('quarter','rear_bumper','tail_lamp_gasket'):
    m=trimesh.load(R+n+'.stl'); print(n,m.is_watertight,m.bounds.round(1).tolist(),len(m.faces))
g=trimesh.load(R+'tail_lamp_gasket.stl'); v=g.vertices; e=v[:,1]-(TL.y(v[:,0],v[:,2])+dY(v[:,0],v[:,2])); print('gasket minus new skin',np.percentile(e,[0,5,50,95,100]).round(2)); e0=v[:,1]-TL.y(v[:,0],v[:,2]); print('minus old',np.percentile(e0,[0,50,100]).round(2))
