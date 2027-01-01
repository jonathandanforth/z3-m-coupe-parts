import json,os,numpy as np,trimesh;from firewall467 import man,M
D='project/w/d3/light/';N='work/n467/light/';R=json.load(open('work/R466.json'))
ch=[f[:-4] for f in os.listdir(N)];B={}
def box(f):d=np.fromfile(f,dtype=np.uint8)[84:].reshape(-1,50)[:,12:48].copy().view('<f4').reshape(-1,3);return np.r_[d.min(0),d.max(0)]
for n in R:B[n]=box(D+n+'.stl')
C={};P={}
def get(f,mir):
    if (f,mir) not in C:
        m=trimesh.load(f)
        if mir:m.apply_transform(np.diag([-1,1,1,1.]))
        C[f,mir]=man(m)
    return C[f,mir]
o=[]
for n in ch:
    b=box(N+n+'.stl')
    for q in R:
        if q in(n,'firewall'):continue
        for mir in((False,True) if R[q].get('side')=='left' else (False,)):
            c=B[q] if not mir else np.r_[-B[q][3],B[q][1:3],-B[q][0],B[q][4:]]
            if (b[:3]>c[3:]).any() or (b[3:]<c[:3]).any():continue
            f=N+q+'.stl' if q in ch else D+q+'.stl'
            v=(get(N+n+'.stl',False)^get(f,mir)).volume();w=(get(D+n+'.stl',False)^get(D+q+'.stl',mir)).volume()
            if v>w+3:o.append((round(v-w,1),n,q,round(v,1),round(w,1)))
for q in sorted(set(o),reverse=True)[:40]:print(*q)
