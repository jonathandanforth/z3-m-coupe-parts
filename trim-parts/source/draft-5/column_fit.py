"""covers in the car: clearance to their neighbours"""
import glob,numpy as np,trimesh,sys; from cf import *
s=split(np.load('u5.npy'))[0]; o=C0+XL*s.cx+AX*(U0+s.cu)+YU*(V0+s.cv); q=car(s,np.array([[0,0,0],[1,0,0],[0,1,0],[0,0,1.]]))+3.*YU;  # raised 3 mm to clear the column tube and the contact ring
o=q[0]; M=np.eye(4); M[:3,0]=q[1]-o; M[:3,1]=q[2]-o; M[:3,2]=q[3]-o; M[:3,3]=o; np.save('place.npy',M); print('place',o.round(2)); B=M[:3,:3].T
cov={k:trimesh.load(f'loc_{k}.stl') for k in('upper','lower')}
import manifold3d as md
def mf(m): return md.Manifold(md.Mesh(np.asarray(m.vertices,np.float32),np.asarray(m.faces,np.uint32)))
C={k:mf(v) for k,v in cov.items()}; print({k:(str(v.status()),round(v.volume())) for k,v in C.items()}, 'with each other',round((C['upper']^C['lower']).volume(),1))
fs=[f for d in('interior/draft13/stl/','interior/stl/','dashboard/stl/') for f in sorted(glob.glob(d+'*.stl')) if any(k in f.split('/')[-1] for k in('column','stalk','lock','key','steering','ignition','driver_cover','cluster','instrument','dash_body','knee')) and 'block' not in f]
seen=set()
for f in fs:
    n=f.split('/')[-1]
    if n in seen: continue
    seen.add(n); m=trimesh.load(f,force='mesh'); m.merge_vertices(); p=(m.vertices-o)@B.T; lo,hi=p.min(0),p.max(0)
    if lo[0]>76 or hi[0]<-82 or lo[1]>124 or hi[1]<-38 or lo[2]>76 or hi[2]<-64: continue
    q=mf(trimesh.Trimesh(p,m.faces,process=False)); r=[]
    for k in C:
        x=C[k]^q
        if x.volume()>1: bb=x.bounding_box(); r.append(f'{k} {x.volume():.0f} mm3 at '+str([round(float(a)) for a in bb]))
    print(f"{'/'.join(f.split('/')[-3:])} x {lo[0]:.0f}..{hi[0]:.0f} u {lo[1]:.0f}..{hi[1]:.0f} v {lo[2]:.0f}..{hi[2]:.0f} ok={q.status()==md.Error.NoError} | "+('; '.join(r) or 'free'))
