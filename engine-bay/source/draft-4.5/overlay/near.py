import trimesh,numpy as np,glob,os,sys
from scipy.spatial import cKDTree
D='project/w/d3/stl/';a=sys.argv[1:];S={}
for f in glob.glob(D+'*.stl'):S[os.path.basename(f)[:-4]]=trimesh.load(f)
for n in a:
    m=S[n];p=m.sample(20000);t=cKDTree(p);o=[]
    for k,q in S.items():
        if k==n or (q.bounds[0]>m.bounds[1]+4).any() or (q.bounds[1]<m.bounds[0]-4).any():continue
        s=q.sample(12000);d,_=t.query(s);c=(d<3).sum()
        if c:o.append((round(float(d.min()),1),k,int(c)))
    print(n,m.bounds.round(0).tolist());print('   ',sorted(o,key=lambda x:-x[2])[:16])
