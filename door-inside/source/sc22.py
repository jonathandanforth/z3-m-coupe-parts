# swings the door about the leaning hinge line; also against the car model's fender parts
import sys;sys.path[:0]=['work/w/src'];import trimesh,numpy as np,glob,os
import manifold3d as mf; from scipy.spatial.transform import Rotation as R
def man(m): m.merge_vertices(); m.update_faces(m.nondegenerate_faces()); m.remove_unreferenced_vertices(); return mf.Manifold(mf.Mesh(np.asarray(m.vertices,np.float32),np.asarray(m.faces,np.uint32)))
A={os.path.basename(f)[:-4]:man(trimesh.load(f)) for f in glob.glob('work/w/out/stl/*.stl')}; A['door_skin']=man(trimesh.load('work/w/m/Door_left.stl'))
BODY={'door_hinge_post_half','door_hinge_post_bolts','door_check_bracket','door_check_cover','door_connector','door_connector_insert','door_striker','striker_gasket','striker_plate','door_hinge_pins','door_check_pin','door_loom_boot'}
F={}
def man2(m,f):
    m=m.slice_plane([600,0,0],[1,0,0]).slice_plane([0,650,0],[0,1,0]).slice_plane([0,0,250],[0,0,1]); out=mf.Manifold()
    M=mf.Mesh(np.asarray(m.vertices,np.float32),np.asarray(m.faces,np.uint32)); M.merge()
    m=trimesh.load(f'm-coupe-master/stage-2027-01-01-doors-and-gill-flank/stl/{f}.stl')
    for d in(4,3,2):
        k=m.copy(); k.merge_vertices(digits_vertex=d); k.update_faces(k.nondegenerate_faces()); k.update_faces(k.unique_faces()); k.remove_unreferenced_vertices()
        M=mf.Mesh(np.asarray(k.vertices,np.float32),np.asarray(k.faces,np.uint32)); M.merge()
        try: return mf.Manifold(M)
        except Exception: pass
    L=[]
    for q in k.split(only_watertight=False):
        if q.bounds[1][1]<650 or q.bounds[1][0]<600: continue
        try: L.append(man(q))
        except Exception: print('open piece',f,len(q.faces),q.bounds.round().tolist())
    return sum(L[1:],L[0]) if L else out

for f in('side_panel','hood','gill'):
    m=trimesh.load(f'm-coupe-master/stage-2027-01-01-doors-and-gill-flank/stl/{f}.stl'); k=man2(m,f); print(f,k.status(),round(k.volume()/1e3)); F['* '+f]=k.trim_by_plane((1,0,0),600).trim_by_plane((0,1,0),600).trim_by_plane((0,-1,0),-1000) if k.status()==mf.Error.NoError else None
F={k:v for k,v in F.items() if v is not None}
import itertools
def turn(a,ax,p):
    r=R.from_rotvec(-np.radians(a)*ax).as_matrix(); return np.c_[r,p-r@p]
S=A['door_skin']; H=A['door_hem']; X=S+H; ffs=[v for v in F.values()]; X=X.trim_by_plane((0,-1,0),-1000)
def go(lo,up,angs):
    p=np.array([*lo,441.]); d=np.array([*up,680.])-p; d/=np.linalg.norm(d); o=[]
    for a in angs:
        Q=X.transform(turn(a,d,p)); g=min(Q.min_gap(k,12) for k in ffs); v=sum((Q^k).volume() for k in ffs)/1e3; o.append(f'{a}:{g:.1f}/{v:.2f}')
    print(lo,up,*o,flush=True)
AN=(3,4,5,7,10,62,65,68)
for lo,up in(((770.5,852.5),(768,853.5)),((771.5,853),(769,854)),((772,853),(770,854)),((772,853),(770,855)),((771,854),(768,855)),((772.5,853.5),(771,854.5))): go(lo,up,AN)
# check strap: which strap angles clear the box
p=np.array([772,853,441.]);d=np.array([770,855,680.])-p;d/=np.linalg.norm(d)
for a in(0,20,40,55,62,65,68):
    D=[A[k].transform(turn(a,d,p)) for k in('door_check_box','door_check_gasket','door_shell')]
    print(a,[(da,round(sum((A['door_check_strap'].transform(turn(a+da,d,np.array([724,879,625.])))^q).volume() for q in D)/1e3,3)) for da in(-4,-3,-2,-1,0,1,2)],flush=True)
