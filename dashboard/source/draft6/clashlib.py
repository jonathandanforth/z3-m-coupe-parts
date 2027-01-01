import trimesh,manifold3d as m3
def mf(m,n=''):
    m=m.copy(); m.merge_vertices(digits_vertex=4)
    try: return m3.Manifold(m3.Mesh(m.vertices.astype('f4'),m.faces.astype('u4')))
    except Exception: pass
    P=[]
    for q in m.split(only_watertight=False):
        q.merge_vertices(digits_vertex=3); q.update_faces(q.nondegenerate_faces()); q.fill_holes()
        try: P.append(m3.Manifold(m3.Mesh(q.vertices.astype('f4'),q.faces.astype('u4'))))
        except Exception: print('piece left out',n)
    return m3.Manifold.batch_boolean(P,m3.OpType.Add) if P else m3.Manifold()
