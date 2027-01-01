"""overlap of given parts with every other part of the bay: ovq.py names [min cm3]"""
import sys,os,glob,csv,numpy as np,trimesh,manifold3d as M
N='work/n51/fine/';D='project/w/d3/stl/';R=[r for r in csv.DictReader(open('work/ex45/parts.csv'))];lim=float(sys.argv[2]) if len(sys.argv)>2 else .01
def ld(n):
    f=next(x for x in(N+n+'.stl','work/n51/'+n+'.stl',D+n+'.stl') if os.path.exists(x));m=trimesh.load(f);return m
def mn(m):return M.Manifold(M.Mesh(np.asarray(m.vertices,np.float32),np.asarray(m.faces,np.uint32)))
B={}
for r in R:
    m=ld(r['name']);B[r['name']]=(m,m.bounds)
for a in sys.argv[1].split(','):
    m,b=B[a];x=mn(m);o=[]
    if x.status()!=M.Error.NoError:print(a,x.status());continue
    for n,(q,c) in B.items():
        if n==a or (b[0]>c[1]).any() or (b[1]<c[0]).any():continue
        y=mn(q)
        if y.status()!=M.Error.NoError:print('  ',n,'not solid');continue
        v=(x^y)
        if v.volume()>lim*1e3:o.append((round(v.volume()/1e3,2),n,np.round(v.bounding_box()).astype(int).tolist()))
    print(a,sorted(o,reverse=True))
