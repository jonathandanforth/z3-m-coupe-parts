from wcad import *; from OCP.StlAPI import StlAPI_Writer; import trimesh
s=rd('m-coupe-master/step/glass.step'); BRepMesh_IncrementalMesh(s,.6,False,.3,True); StlAPI_Writer().Write(s,'work/glass.stl'); g=trimesh.load('work/glass.stl')
for d in('n7','n8'):
    for n in('dash_body','passenger_cover','driver_cover','window_outlet_left','window_outlet_right','window_duct_right','cover_flange','defrost_strip_center'):
        m=trimesh.load(f'{d}/{n}.stl'); v=m.vertices[np.random.default_rng(0).permutation(len(m.vertices))[:6000]]; v=v[v[:,1]<1000]
        l,r,_=g.ray.intersects_location(v-[0,0,30],np.tile([0,0,1.],(len(v),1))); z=np.full(len(v),1e9)
        if len(r): np.minimum.at(z,r,l[:,2]); k=z<1e8; c=(z-v[:,2])[k]; print(d,n,'height under the glass, least %.1f mm'%c.min(),'at',v[k][c.argmin()].round())
