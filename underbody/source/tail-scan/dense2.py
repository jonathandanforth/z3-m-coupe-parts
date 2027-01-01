import trimesh,numpy as np,glob,sys
sys.argv=['x'];exec(open('project/s/reg.py').read().split("Q=[]")[0])
MR=np.load('project/w/scan/MR.npy')
for n,i in(('R','d0334af9'),('W','984a12fe')):
    s=trimesh.load(glob.glob(f'*{i}*')[0],file_type='glb');P=[];K=[];V=[];F=[];o=0
    for g in s.graph.nodes_geometry:
        T0,k=s.graph[g];m=s.geometry[k].copy();m.apply_transform(T0);v=np.asarray(m.vertices)
        v=v@MR[:3,:3].T+MR[:3,3] if n=='R' else sc.to_car(v)
        c=v[m.faces].mean(1);f=np.where((c[:,1]>1500)&(c[:,1]<3330)&(np.abs(c[:,0])<1000)&(c[:,2]<1100)&(c[:,2]>-60))[0]
        q=trimesh.Trimesh(v,m.faces[f],process=False);p,fi=trimesh.sample.sample_surface(q,1500000,seed=0);b=trimesh.triangles.points_to_barycentric(q.triangles[fi],p);uv=(m.visual.uv[q.faces[fi]]*b[:,:,None]).sum(1)
        t=np.asarray(m.visual.material.baseColorTexture.convert('RGB'));K.append(t[((1-uv[:,1])%1*(t.shape[0]-1)).astype(int),(uv[:,0]%1*(t.shape[1]-1)).astype(int)]);P.append(p);V.append(v);F.append(q.faces+o);o+=len(v)
        print(n,g,len(f),'edge mm',np.median(q.edges_unique_length))
    np.savez(f'project/w/scan/{n}e.npz',P=np.vstack(P).astype('f4'),C=np.vstack(K));q=trimesh.Trimesh(np.vstack(V),np.vstack(F),process=False);q.remove_unreferenced_vertices();q.export(f'project/w/scan/{n}e.ply')
