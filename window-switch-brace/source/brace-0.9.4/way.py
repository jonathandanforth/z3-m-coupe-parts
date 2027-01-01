import trimesh,numpy as np,manifold3d as m3
LOW=11.
D='project/work2/31bc1967/x/'
def mf(m): m=m.copy();m.merge_vertices();return m3.Manifold(m3.Mesh(np.asarray(m.vertices,np.float32),np.asarray(m.faces,np.uint32)))
trim=trimesh.load(D+'trim.stl');T=mf(trim);print('trim ok',T.status(),round(T.volume()))
M=trimesh.transformations.euler_matrix(0,0,np.radians(-2.7));M[:3,3]=[71,46.5,0]
def tr(m,A): return m.transform(np.asarray(A[:3,:4],float))
# trim variants at the passenger hole: front wall torn too
box=m3.Manifold.cube([19.5,5.6,12]).translate([-9.6,16.7,-14.8]);Tf=T-tr(box,M)
ov=lambda a,b:round((a^b).volume(),2)
for v in('v_brace','v_brace_torn','v_brace_front','v_brace_both'):
    B=tr(mf(trimesh.load(D+v+'.stl')),M);R=Tf if v in('v_brace_front','v_brace_both') else T
    bad=[]
    def pose(r1,r2,r3):
        z=75*(1-r1)-LOW*r1*(1-r3);x=-71*(1-r2);y=19.5*(1-r2);o=ov(B.translate([x,y,z]),R)
        if o>0.02: bad.append((r1,r2,r3,o))
    for t in np.linspace(0,1,16): pose(t,0,0)
    for t in np.linspace(0,1,16): pose(1,t,0)
    for t in np.linspace(0,1,13): pose(1,1,t)
    print(v,'path clear' if not bad else bad[:6], 'gap to trim at rest',round(B.min_gap(R,3.0),2))
