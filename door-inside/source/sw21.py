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
AX=np.array([-2.,2.,239.]); AX/=np.linalg.norm(AX); P0=np.array([772.,853.,441.])
def turn(a,ax=AX,p=P0):
    r=R.from_rotvec(-np.radians(a)*ax).as_matrix(); return np.c_[r,p-r@p]
for a in [float(x) for x in sys.argv[1:]] or (0,2,5,10,20,30,40,48,55,62,67,68):
    g=lambda k:0 if k in BODY or k[0]=='*' else 2 if k=='door_check_strap' else 1
    T=turn(a); T2=turn(a*.96,AX,np.array([724,879,625.])); B={k:(v if g(k)==0 else v.transform(T2 if g(k)==2 else T)) for k,v in {**A,**F}.items()}; r=[]; N=list(B)
    for i,x in enumerate(N):
        for y in N[i+1:]:
            if g(x)!=g(y):
                q=B[x]^B[y]; v=q.volume()/1e3
                if v>.005: r.append((round(v,3),x,y,[round(t) for t in q.bounding_box()]))
    gap=min((B['door_skin'].min_gap(k,30),n) for n,k in F.items()); print(a,'skin to fender gap',round(gap[0],1),gap[1],'|',sorted(r,reverse=True)[:8],flush=True)
