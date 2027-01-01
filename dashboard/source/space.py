"""Everything around the dash as solids, for fit checks of new parts."""
import trimesh,glob,os,manifold3d as m3
def mf(m): m.merge_vertices(digits_vertex=4); return m3.Manifold(m3.Mesh(m.vertices.astype('f4'),m.faces.astype('u4')))
def load():
    D={}
    for d,t in(('interior/stl','int'),('engine-bay/light-stl','eng'),('fin','dash'),('gout','gap')):
        for f in sorted(glob.glob(d+'/*.stl')):
            n=os.path.basename(f)[:-4]
            if t=='gap' and('blower' in n or 'heater_housing' in n): continue
            m=trimesh.load(f)
            if not len(m.faces): continue
            b=m.bounds
            if b[1][1]<555 or b[0][1]>1200 or b[1][2]<430 or b[0][2]>980: continue
            if any(k in n for k in('mat','belt','door_','seat')) and t=='int': continue
            if t=='eng': m.apply_translation([0,0,-10])
            D[f'{t}/{n}']=(mf(m),m.bounds)
    return D
def clash(x,D,lim=5,skip=()):
    b=x.bounding_box(); o=[]
    for n,(y,c) in D.items():
        if n in skip or any(b[i+3]<c[0][i] or b[i]>c[1][i] for i in range(3)) or y.volume()<=0: continue
        q=x^y; v=q.volume()
        if v>lim: o.append((n,round(v/1e3,2),[round(t) for t in q.bounding_box()]))
    return o
