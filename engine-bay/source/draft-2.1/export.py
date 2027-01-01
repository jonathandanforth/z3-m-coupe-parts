"""write the hand-over folder: STL + STEP per part, parts.csv, print files are made only on request (python3 export.py copy 3mf)"""
import csv,os,shutil,sys,numpy as np,trimesh,preg,run,itertools
D='engine-bay/';[os.makedirs(D+k,exist_ok=True) for k in('stl','step','light-stl','source','pictures')]
CAT={'coil-cover':('coil-cover','11121404466'),'fan-shroud':('fan-shroud','17111723031'),'radiator-latch':('radiator-bracket','17111723337 17111723341'),'fuse-box-lid':('fuse-box-cover','61131387613'),'relay-cover':('relay-cover','12631735752'),'aux-fan-grille':('aux-fan-grille','64542228434'),'washer-tank-cap':('washer-tank-cap','61667467951 61667264145'),'hood-stop':('hood-stop-buffer',''),'jump-start-cover':('jump-post-cover','12421730712 12421433236'),'control-unit-box':('e-box-bottom','12901433118'),'intake-boot':('intake-suction-tube','13711405831'),'air-duct':('underhood-air-duct','51718397357')}
def orient(m):
    P=m.convex_hull;N=[-n for n,a in zip(P.facets_normal,P.facets_area) if a>25] if len(P.facets) else []
    N+=[np.array(v,float) for v in((0,0,1),(0,0,-1),(0,1,0),(0,-1,0),(1,0,0),(-1,0,0))];best=None
    for n in N[:80]:
        up=n/np.linalg.norm(n);h=m.triangles_center@up;z0=(m.vertices@up).min();k=m.face_normals@up;bed=(h-z0<.3)&(k<-.95);s=m.area_faces[(k<-.72)&~bed].sum()-.6*m.area_faces[bed].sum()+.02*np.ptp(m.vertices@up)*10
        if best is None or s<best[0]:best=(s,up)
    T=trimesh.geometry.align_vectors(best[1],[0,0,1]);q=m.copy();q.apply_transform(T)
    A=trimesh.bounds.oriented_bounds_2D(q.vertices[:,:2])[0];R=np.eye(4);R[:2,:2]=A[:2,:2];q.apply_transform(R);q.apply_translation([-q.bounds[:,0].mean(),-q.bounds[:,1].mean(),-q.bounds[0,2]]);return q
rows=[]
for n,p in preg.R.items():
    if 'copy' in sys.argv:shutil.copy(f'car/{n}.stl',D+f'stl/{n}.stl');shutil.copy(f'car/{n}.step',D+f'step/{n}.step');shutil.copy(f'carlight/{n}.stl',D+f'light-stl/{n}.stl')
    pr=''
    if p['printable']:
        if p['group']:pr='see the airbox project for print plates'
        else:
            q=orient(trimesh.load(f'car/{n}.stl'));e=np.sort(q.extents[:2]);fits=e[1]<=250 and q.extents[2]<=250;pr='not made yet; fits a 256 mm bed' if fits else 'not made yet; too large for a 256 mm bed in one piece'
            if fits and '3mf' in sys.argv:
                os.makedirs(D+'print',exist_ok=True);pr=f'print/{n}.3mf'
                q.visual=trimesh.visual.ColorVisuals(q);q.export(D+f'print/{n}.3mf')
    c=CAT.get(n,('',''));rows.append(dict(name=n,title=p['title'],area='Engine bay: '+p['area'],side='left with mirrored right' if p['side']=='left' else 'one',color=p['color'],material=p['material'],detail='detailed' if p['level']=='detailed' else 'approximate',source=p['source'],option_group=p['group'].split(':')[0],option=p['group'].split(': ')[-1],replaces=c[0],bmw_number_likely=c[1],print_file=pr,note=p['note']))
with open(D+'parts.csv','w',newline='') as f:w=csv.DictWriter(f,rows[0].keys());w.writeheader();w.writerows(rows)
print(len(rows),sum(r['detail']=='detailed' for r in rows),[r['name'] for r in rows if 'too large' in r['print_file']],sum('fits' in r['print_file'] for r in rows))
