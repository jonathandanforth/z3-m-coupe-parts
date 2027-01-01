import trimesh,numpy as np,glob,os,sys
from scipy.spatial import cKDTree
lo=np.array((-520,-230,470.));hi=np.array((-200,300,840.));P=[];N=[];nm=[]
for f in sorted(glob.glob('project/w/d3/stl/*.stl')):
    n=os.path.basename(f)[:-4]
    if n.startswith(('washer-hose','growl')) or n in():continue
    m=trimesh.load(f);
    if (m.bounds[0]>hi).any() or (m.bounds[1]<lo).any():continue
    k=min(60000,max(2000,int(m.area/12)));p,_=trimesh.sample.sample_surface(m,k,seed=1);s=((p>lo)&(p<hi)).all(1);P.append(p[s]);N+= [len(nm)]*s.sum();nm.append(n)
P=np.concatenate(P);np.savez('work/clr.npz',P=P,N=np.array(N),nm=np.array(nm));print(len(P),len(nm))
