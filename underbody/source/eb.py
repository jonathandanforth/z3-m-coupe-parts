import trimesh,manifold3d as m3,json,glob,os
P=json.load(open('out/meta.json')); mf=lambda m:(m.merge_vertices(digits_vertex=4),m3.Manifold(m3.Mesh(m.vertices.astype('f4'),m.faces.astype('u4'))))[1]
E={}
for f in glob.glob('engine-bay/stl/*.stl'):
    m=trimesh.load(f); n=os.path.basename(f)[:-4]
    if any(k in n for k in('camber','strut','tower','apron','rail')): print(n,m.bounds.round().astype(int).tolist())
    E[n]=(m,m.bounds)
for n in('coilover_front','spring_front','frame_rail_front','steering_knuckle','sway_bar_front'):
    a=trimesh.load(f'out/{n}.stl')
    for s in(1,-1):
        b=a.copy(); 
        if s<0: b.vertices[:,0]*=-1; b.invert()
        A=mf(b)
        for k,(m,B) in E.items():
            if (b.bounds[0]<B[1]).all() and (B[0]<b.bounds[1]).all():
                try: v=(A^mf(m.copy())).volume()/1e3
                except Exception: continue
                if v>.5: print(n,s,k,round(v,1))
