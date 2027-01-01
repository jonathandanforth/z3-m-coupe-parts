import sys,json,numpy as np,trimesh,manifold3d as MF,os
D='project/w/d3/light/';R=json.load(open('work/R466.json'))
def M(f,mir=False):
    m=trimesh.load(f);v=np.asarray(m.vertices);fc=np.asarray(m.faces)
    if mir:v=v*[-1,1,1];fc=fc[:,::-1]
    q=MF.Mesh(v.astype('f4'),fc.astype('u4'));q.merge();return MF.Manifold(q)
new=M(sys.argv[1]);old=M(D+'firewall.stl');bb=new.bounding_box()
def box(f):d=np.fromfile(f,dtype=np.uint8)[84:].reshape(-1,50)[:,12:48].copy().view('<f4').reshape(-1,3);return d.min(0),d.max(0)
o=[]
for n in R:
    if n=='firewall':continue
    f=D+n+'.stl';g='work/n467/light/'+n+'.stl'
    if not os.path.exists(f):continue
    a,b=box(f)
    for mir in((False,True) if R[n].get('side')=='left' else (False,)):
        lo,hi=(a*[1,1,1],b) if not mir else (np.array([-b[0],a[1],a[2]]),np.array([-a[0],b[1],b[2]]))
        if (hi<np.array(bb[:3])).any() or (lo>np.array(bb[3:])).any():continue
        k=M(f,mir);x=(M(g) if os.path.exists(g) else k)^new;v=x.volume();w=(k^old).volume()
        if v>1 or w>1:o.append((v-w,n+('*' if mir else ''),round(v,1),round(w,1),np.round(x.bounding_box(),0).tolist() if v>1 else ''))
for q in sorted(o,key=lambda q:-q[0]):print(round(q[0],1),*q[1:])
