"""wheel meshes: fine triangulation, folded pairs removed, thinned evenly to the triangle limit. Right-hand wheels are the left ones turned."""
import sys,trimesh,time,json,pymeshlab as ml,manifold3d as m3
from build import *
from wheels import CAMBER
def wm(k,N=19400,fine='fine'):
    s=cq.Shape.importBrep(f'out/wheel_{k}.brep').Solids()[0]; R={}
    for t,a in((.15,.2),(.12,.15),(.1,.2),(.2,.2),(.08,.15)):
        m=tri(s,t,a)
        if not even(m): print(k,t,a,'open',flush=True); continue
        q=m3.Manifold(m3.Mesh(m.vertices.astype('f4'),m.faces.astype('u4')))
        if q.status()!=m3.Error.NoError: print(k,t,q.status()); continue
        z=q.simplify(.01).to_mesh(); m=trimesh.Trimesh(z.vert_properties[:,:3],z.tri_verts,process=False)
        m=max(m.split(),key=lambda x:len(x.faces))      # specks of four triangles
        if fine:
            os.makedirs('out/fine',exist_ok=True); mf=tri(s,.1,.1); z=m3.Manifold(m3.Mesh(mf.vertices.astype('f4'),mf.faces.astype('u4'))); z=(z if z.status()==m3.Error.NoError else q).simplify(.03).to_mesh(); o=trimesh.Trimesh(z.vert_properties[:,:3],z.tri_verts,process=False); o=max(o.split(),key=lambda x:len(x.faces)); print(len(o.faces)); print('fine',o.is_watertight); o.export(f'out/fine/wheel_{k}.stl'); T=np.diag([-1.,-1,1,1]); T[1,3]=0. if k=='front' else 4918.; o.apply_transform(T); o.export(f'out/fine/wheel_{k}_right.stl')
        # triangles go first to what is seen from outside: face, lip and barrel wall
        cx=711. if k=='front' else 746.; cy=0. if k=='front' else 2459.; cz=317. if k=='front' else 314.; L=(m.vertices-[cx,cy,cz]); 
        if k=='front': a=np.radians(CAMBER['front']); L=m.vertices-[711,0,0]; L=np.c_[L[:,0]*np.cos(a)+L[:,2]*np.sin(a),L[:,1],-L[:,0]*np.sin(a)+L[:,2]*np.cos(a)-317]
        r=np.hypot(L[:,1],L[:,2]); xf=L[:,0]-(25. if k=='front' else 0.); vn=m.vertex_normals; vx=vn[:,0]; vr=(vn[:,1]*L[:,1]+vn[:,2]*L[:,2])/np.maximum(r,1)
        see=((vx>.05)&(xf>14))|((vr<-.3)&(xf>14)&(r>150)); w_=np.where(see,1.,.06); w_[(~see)&(xf<45)&(r>76)&(r<182)]=.02
        S=ml.MeshSet(); S.add_mesh(ml.Mesh(m.vertices,m.faces,v_scalar_array=w_)); S.meshing_decimation_quadric_edge_collapse(targetfacenum=N,preservetopology=True,preservenormal=True,qualitythr=.3,qualityweight=True,optimalplacement=True,planarquadric=True,planarweight=.001)
        c=S.current_mesh(); o=trimesh.Trimesh(c.vertex_matrix(),c.face_matrix(),process=False); print(k,t,a,len(m.faces),len(o.faces),o.is_watertight,o.volume/m.volume,flush=True)
        if o.is_watertight and abs(o.volume/m.volume-1)<.003: break
    else: raise SystemExit('no mesh '+k)
    n=f'wheel_{k}'; o.export(f'out/{n}.stl'); y=(0. if k=='front' else 2459.); r=s.rotate(V(0,y,0),V(0,y,1),180); r.exportBrep(f'out/{n}_right.brep')
    T=np.diag([-1.,-1,1,1]); T[1,3]=2*y; p=o.copy(); p.apply_transform(T); p.export(f'out/{n}_right.stl')
    bb=r.BoundingBox(); print(p.bounds.round(1).tolist(),[round(x,1) for x in(bb.xmin,bb.ymin,bb.zmin,bb.xmax,bb.ymax,bb.zmax)])
    for nn,mm,ss in((n,o,s),(n+'_right',p,r)): R[nn]=dict(ok=bool(ss.isValid() and trimesh.load(f'out/{nn}.stl').is_watertight),tri=len(mm.faces),vol=round(mm.volume/1e3,1),b=mm.bounds.round().astype(int).tolist())
    return R
if __name__=='__main__':
    with ProcessPoolExecutor(2) as ex: Q=list(ex.map(wm,('front','rear')))
    R=json.load(open('out/r.json')); [R.update(q) for q in Q]; json.dump(R,open('out/r.json','w')); print({k:v['ok'] for q in Q for k,v in q.items()})
