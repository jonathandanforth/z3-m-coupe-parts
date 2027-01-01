import trimesh,numpy as np,manifold3d as mf,json
from scipy.spatial.transform import Rotation as R
D='m-coupe-master/for-other-threads-2027-01-01/door-post/'
def man(f): m=trimesh.load(f); m.merge_vertices(digits_vertex=4); return mf.Manifold(mf.Mesh(np.asarray(m.vertices,np.float32),np.asarray(m.faces,np.uint32)))
A={n:man(f'work/w/out/stl/{n}.stl') for n in('door_latch','door_latch_claw','door_latch_screws','door_shell','handle_rod_end','window_rail_rear','window_rail_felt','lock_motor_rod','door_sealant','door_insulation')}
B={n:man(D+n+'.stl') for n in('f_striker','f_striker_pin','f_striker_screws','f_latch_post','f_door_seal18')}
def T(a,ax,p): r=R.from_rotvec(np.radians(a)*np.array(ax)).as_matrix(); return np.c_[r,np.array(p)-r@np.array(p)]
ax=np.array([-2.,2,239]);ax/=np.linalg.norm(ax); J=json.load(open('work/w/out/claw.json'))
N=list(A)
for i,a in enumerate(N):
    for b in N[i+1:]:
        v=(A[a]^A[b]).volume()
        if v>3 and ('latch' in a or 'latch' in b): print('door',a,b,round(v),np.round((A[a]^A[b]).bounding_box()).tolist())
for d in(0,.5,1,2,3,4,5,8,20,68):
    M=T(-d,ax,(772,853,441)); cl=T(-d*J['open']/68,J['axis'],J['pivot']); r=[]
    for a in A:
        m=A[a].transform(cl) if a=='door_latch_claw' else A[a]; m=m.transform(M)
        for b in B:
            v=(m^B[b]).volume()
            if v>3: r.append((a,b,round(v)))
    print(d,r, 'claw/latch',round((A['door_latch_claw'].transform(cl)^A['door_latch']).volume()))
for k in (A['door_shell']^B['f_striker']).decompose(): print(round(k.volume()),np.round(k.bounding_box(),1).tolist())
s=A['door_shell'].trim_by_plane((0,1,0),1860)
inv=lambda M:np.c_[M[:,:3].T,-M[:,:3].T@M[:,3]]
for d in(0,1,1.5,2,2.5,3,4):
    M=T(-d,ax,(772,853,441)); st=(B['f_striker']+B['f_striker_pin']).transform(inv(M)); print(d,'gap',round(s.min_gap(st,5),2),[np.round(k.bounding_box(),1).tolist() for k in (s^st).decompose()])
    for dz in(-1.5,1.5): print('   shifted z',dz,[np.round(k.bounding_box(),1).tolist() for k in (s^st.translate((0,0,dz))).decompose()][:3])
