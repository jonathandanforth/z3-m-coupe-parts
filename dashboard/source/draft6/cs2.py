import trimesh,glob,os,numpy as np
for f in sorted(glob.glob('m-coupe-master/body-current-2026-12-29/*.stl')):
    m=trimesh.load(f); P=m.sample(200000)
    for z in(730,790,840):
        r=[]
        for y in(800,860,920,980,1040,1100):
            q=P[(abs(P[:,1]-y)<12)&(abs(P[:,2]-z)<12)&(P[:,0]>450)]
            r.append((round(q[:,0].min()),round(q[:,0].max())) if len(q) else '-')
        if any(x!='-' for x in r): print(os.path.basename(f),z,r)
