import pymeshlab as ml,sys
def si(f):
    q=ml.MeshSet();q.load_new_mesh(f);q.meshing_merge_close_vertices(threshold=ml.PureValue(1e-5));q.compute_selection_by_self_intersections_per_face();return q.current_mesh().face_number(),q.current_mesh().selected_face_number()
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(3) as p:
        for f,r in zip(sys.argv[1:],p.map(si,sys.argv[1:])):print(f.split('/')[-2:],r)
