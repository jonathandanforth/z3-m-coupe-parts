import numpy as np,trimesh,csv
from scipy.spatial import cKDTree as T
S={n:np.load(f'project/w/scan/{n}g.npz')['P'].astype(float) for n in 'RW'}
R={'muffler (underside)':('muffler',lambda P:(np.abs(P[:,0])>140)&(np.abs(P[:,0])<425)&(P[:,1]>2640)&(P[:,1]<3030)&(P[:,2]>120)&(P[:,2]<230)),
'trunk_well bottom':('trunk_well',lambda P:(np.abs(P[:,0])<95)&(P[:,1]>2730)&(P[:,1]<2990)&(P[:,2]>215)&(P[:,2]<275)),
'scoop underside':('differential_cover',lambda P:(np.abs(P[:,0])<130)&(P[:,1]>2495)&(P[:,1]<2575)&(P[:,2]>90)&(P[:,2]<150)),
'tips underside':('tips',lambda P:(np.abs(P[:,0])>255)&(np.abs(P[:,0])<380)&(P[:,1]>3070)&(P[:,1]<3185)&(P[:,2]>170)&(P[:,2]<228))}
def sam(n,base):
    F=['exhaust_tip_inner','exhaust_tip_outer'] if n=='tips' else [n];q=[]
    if n=='tips' and base!='project/ub/out/': return None
    for f in F:
        p=trimesh.sample.sample_surface(trimesh.load(base+f+'.stl'),200000,seed=0)[0];q+=[p,p*[-1,1,1]]
    return T(np.vstack(q))
for k,(n,f) in R.items():
    for base,l in(('underbody/stl/','before'),('project/ub/out/','now')):
        t=sam(n,base)
        if t is None: continue
        for s,P in S.items():
            p=P[f(P)];p=p[::max(1,len(p)//20000)];e=t.query(p)[0];print(f'{k:22s}{l:7s}{"rear" if s=="R" else "whole"} scan median {np.median(e):5.1f} 90% {np.percentile(e,90):5.1f} mm n={len(p)}')
# bumper underside behind the wheels
rows=[]
for y in range(2820,3101,20):
    for x in range(420,801,20):
        z=[]
        for s,P in S.items():
            for g in(1,-1):
                k=(np.abs(P[:,0]*g-x)<9)&(np.abs(P[:,1]-y)<9)&(P[:,2]>150)&(P[:,2]<330)
                if k.sum()>25:
                    v=np.percentile(P[k,2],8)
                    if v<230: z.append(v)
        if len(z)>=2 and np.ptp(z)<30: rows.append((x,y,round(float(np.median(z)),1),len(z),round(float(np.ptp(z)),1)))
w=csv.writer(open('project/ub/bumper_underside_rear.csv','w'));w.writerow('x_from_center_mm y_mm z_lowest_mm readings spread_mm'.split());w.writerows(rows);print(len(rows),rows[::12])
for y in range(2820,3061,40):
    r=[q for q in rows if q[1]==y];print(y,[(q[0],q[2]) for q in r][:2],'..',[(q[0],q[2]) for q in r][-1:])
