"""which part shows at a photo pixel: pick.py R 265,752 270,760 ..."""
import sys,os,csv;A=sys.argv[1:];from abx import *
o,_=ray(A[0],(0,0));px=np.array([tuple(map(float,a.split(','))) for a in A[1:]]);_,d=ray(A[0],px);D='project/w/d3/stl/';N='work/n51/';B=[[] for _ in px]
for r in csv.DictReader(open('work/ex45/parts.csv')):
    if r['option_group'] and not(r['option'] in('stock','on') or 'cover' in r['option_group']):continue
    f=next(x for x in(N+r['name']+'.stl',D+r['name']+'.stl') if os.path.exists(x));m=trimesh.load(f)
    for s in((1,1,1),)+(((-1,1,1),) if 'mirrored' in r['side'] else ()):
        s=np.array(s);lo,hi=np.sort(m.bounds*s,axis=0);t=np.sort(np.stack([(lo-o)/d,(hi-o)/d]),axis=0);h=t[0].max(1)<=t[1].min(1)
        if not h.any():continue
        T=m.triangles*s;a,b,c=T[:,0],T[:,1]-T[:,0],T[:,2]-T[:,0]
        for i in np.where(h)[0]:
            p=np.cross(d[i],c);e=np.einsum('ij,ij->i',b,p);e[abs(e)<1e-12]=1e-12;q=o-a;u=np.einsum('ij,ij->i',q,p)/e;w=np.cross(q,b);v=w@d[i]/e;k=np.einsum('ij,ij->i',c,w)/e;g=(u>=0)&(v>=0)&(u+v<=1)&(k>0)
            if g.any():B[i].append((k[g].min(),r['name']))
for p,b,i in zip(px,B,range(99)):b.sort();print(p,[(n,(o+d[i]*k).round(0).astype(int).tolist()) for k,n in b[:3]])
