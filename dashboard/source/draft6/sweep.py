import trimesh,json,glob,numpy as np,manifold3d as m3
man=json.load(open('fin/parts.json')); D=[]
for n in('driver_cover','passenger_cover','defrost_strip_left','defrost_strip_center','defrost_strip_right','dash_body','cover_flange','side_vent_left','side_vent_right'):
    for i in range(man[n]['n']): D.append((n,trimesh.load(f'fin/{n}.{i}.stl')))
def mf(v,f): return m3.Manifold(m3.Mesh(v.astype('f4'),f.astype('u4')))
for _,m in D: m.merge_vertices(digits_vertex=4)
A=[]
for f in glob.glob('car/*.stl'):
    c=trimesh.load(f); c.merge_vertices(digits_vertex=4)
    if (c.bounds[0]<[760,1200,980]).all() and (c.bounds[1]>[-760,600,620]).all():
        try: x=mf(c.vertices,c.faces); A.append((f[4:-4],x)) if x.status()==m3.Error.NoError else print('open',f)
        except Exception as e: print('bad',f)
for s in(1.0,1.03,1.05,1.07,1.09):
  for an in((0,655,885),(0,655,885-0)):pass
  o=[];g=[]
  for n,m in D:
    v=(m.vertices-[0,655,885])*s+[0,655,885]; x=mf(v,m.faces)
    for c,y in A:
        q=(x^y).volume()/1e3
        if q>.01: o.append((n,c,round(q,1)))
        elif s==1.05 or s==1.07:
            d=x.min_gap(y,60); 
            if d<25: g.append((n,c,round(d,1)))
  print(s,o,'GAPS',g)
