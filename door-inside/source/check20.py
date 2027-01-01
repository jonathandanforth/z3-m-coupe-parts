import trimesh,numpy as np,manifold3d as mf,glob,os,sys
def man(m):
    try:
        m.merge_vertices(); m.update_faces(m.nondegenerate_faces()); m.remove_unreferenced_vertices(); q=mf.Manifold(mf.Mesh(np.asarray(m.vertices,np.float32),np.asarray(m.faces,np.uint32))); return q
    except Exception: return None
A={os.path.basename(f)[:-4]:man(trimesh.load(f)) for f in glob.glob('work/w/out/stl/*.stl')}
skip='Door_post Door_inner_shell Door_hinges Door_hinge_pins Door_hinge_bolts Door_hinge_nuts Door_check Door_latch_left Door_latch_screws Door_striker Striker_lock Window_lifter Door_sound Side_airbag_ Central_locking Rear_window_guide'.split()
B={}
for f in glob.glob('work/w/m/*.stl')+glob.glob('work/w/n/*.stl')+glob.glob('work/w/post/*.stl'):
    b=os.path.basename(f)[:-4]
    if any(b.startswith(s) for s in skip) or b in('door_wiring_boot','door_handle_bezel','door_handle_inner'): continue
    m=trimesh.load(f)
    if m.bounds[1][0]<600 : continue
    k=man(m); B[b]=k
    if k is None: print('open mesh, not checked:',b)
print('bad mine',[k for k,v in A.items() if v is None])
if __name__!='__main__': N0=0
out=[]
N=list(A)
for i,a in enumerate(N):
    for b in N[i+1:]:
        v=(A[a]^A[b]).volume()/1e3
        if v>.02: out.append((round(v,2),a,b))
    for b,k in B.items():
        if k is None: continue
        v=(A[a]^k).volume()/1e3
        if v>.05: out.append((round(v,2),a,'* '+b))
for o in sorted(out,reverse=True): print(o)
