import sys;sys.path[:0]=['work/w/src'];import trimesh,numpy as np,glob,os
import manifold3d as mf
def man(m): m.merge_vertices(); m.update_faces(m.nondegenerate_faces()); m.remove_unreferenced_vertices(); return mf.Manifold(mf.Mesh(np.asarray(m.vertices,np.float32),np.asarray(m.faces,np.uint32)))
A={os.path.basename(f)[:-4]:man(trimesh.load(f)) for f in glob.glob('work/w/out/stl/*.stl')}
A['door_skin']=man(trimesh.load('work/w/m/Door_left.stl'))
BODY={'door_hinge_post_half','door_hinge_post_bolts','door_check_bracket','door_check_cover','door_connector','door_connector_insert','door_striker','striker_gasket','striker_plate','door_hinge_pins','door_check_pin','door_loom_boot'}
rot=lambda m,p,a:m.translate((-p[0],-p[1],0)).rotate((0,0,-a)).translate((*p,0))
for a in (0,5,10,20,30,35,40,48,55,62,67):
    B={k:(v if k in BODY else rot(v,(724,879),a) if k=='door_check_strap' else rot(v,(755,846),a)) for k,v in A.items()}
    g=lambda k:0 if k in BODY else 2 if k=='door_check_strap' else 1
    r=[]
    N=list(B)
    for i,x in enumerate(N):
        for y in N[i+1:]:
            if g(x)!=g(y):
                v=(B[x]^B[y]).volume()/1e3
                if v>.005:
                    b=(B[x]^B[y]).bounding_box(); r.append((round(v,3),x,y,[round(q) for q in b]))
    print(a,sorted(r,reverse=True)[:8])
