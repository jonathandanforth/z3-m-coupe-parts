import trimesh,glob,os,manifold3d as mf,numpy as np
def M(f):
    m=trimesh.load(f);m.merge_vertices()
    try: return mf.Manifold(mf.Mesh(np.asarray(m.vertices,np.float32),np.asarray(m.faces,np.uint32)))
    except Exception: print('hull',f[-50:]); return mf.Manifold.hull_points(np.asarray(m.vertices,np.float32))
A={os.path.basename(f)[:-4].replace('cargo_cover_case','c'):M(f) for f in glob.glob('out/*.stl')}
T='trim-parts/car/'
B={os.path.basename(f)[:-4]:M(f) for f in [T+'trim_luggage_'+n+'.stl' for n in('cover_lip','cover_lip_bar','net_bar')]+[T+'trim_amplifier_cover.stl',T+'trim_subwoofer_cover.stl']+glob.glob(os.path.expanduser('~/w/r/m/Partition*'))+glob.glob(os.path.expanduser('~/w/r/m/Rear_storage*'))+glob.glob(os.path.expanduser('~/w/r/m/B_pillar*'))+glob.glob(os.path.expanduser('~/w/r/m/Rear_side_glass*'))+glob.glob(os.path.expanduser('~/w/r/m/Cargo_side*'))+glob.glob(os.path.expanduser('~/w/r/m/Padded_side_trim*'))}
NB=B.pop('trim_luggage_net_bar').translate((0,0,0));B['netbar moved']=NB
k=list(A.items())
for i,(a,x) in enumerate(k):
    for b,y in k[i+1:]+list(B.items()):
        v=x^y
        if v.volume()>1: print(f'{v.volume():9.0f} mm3 {a} | {b[:50]} {[round(q) for q in v.bounding_box()]}')
