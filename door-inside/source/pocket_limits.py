import trimesh,numpy as np
I='interior/draft13/stl/'
foam=trimesh.load('out/stl/door_insulation.stl'); print('foam',foam.is_watertight,foam.bounds.round(1).tolist(),round(foam.volume/1e3,1),'was',round(trimesh.load('ins_old.stl').volume/1e3,1))
ps=('door_shell','door_insulation','lifter_nuts','door_lower_clips','lifter_plate','door_airbag_lead','door_loom','lifter_leg','lifter_motor','door_sealant')
ys=np.arange(975,1281,15.);zs=np.arange(405,533,8.); A,B=np.meshgrid(ys,zs,indexing='ij'); X=np.full((len(ps),A.size),9e9)
for i,n in enumerate(ps):
    m=trimesh.load(f'out/stl/{n}.stl')
    O=np.c_[np.full(A.size,672.),A.ravel()+.1,B.ravel()+.1]; l,r,_=m.ray.intersects_location(O,np.tile([1.,0,0],(len(O),1)),multiple_hits=False)
    if len(r): X[i,r]=l[:,0]
x=X.min(0).reshape(A.shape); w=X.argmin(0).reshape(A.shape)
print('      '+' '.join(f'{y:5.0f}' for y in ys))
for j in range(len(zs))[::-1]: print(f'{zs[j]:4.0f}',' '.join(f'{x[i,j]:5.0f}'[:5]+'sfncpalgmb'[w[i,j]] if x[i,j]<1e9 else '   -  ' for i in range(len(ys))))
