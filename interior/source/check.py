import trimesh,json,glob,numpy as np,manifold3d as mf,sys,os
from concurrent.futures import ProcessPoolExecutor as P
from itertools import combinations
def M(m): return mf.Manifold(mf.Mesh(np.asarray(m.vertices,np.float32),np.asarray(m.faces,np.uint32)))
own={}; opt={}; U='underbody/stl/'
for f in glob.glob('work/w/out/*.json'):
    for r in json.load(open(f)): own[r['name']]=f"work/w/out/{r['name']}.stl"; opt[r['name']]=r['option']
oth={'car '+os.path.basename(f)[:-4]:f for f in glob.glob('work/w/car/*.stl') if not any(k in f for k in('Rear_quarter','Roof_edge','Door_','Body_side','Rear_side_glass','Roof_panel','Windshield','Hood','Front_bumper','Rear_bumper','Front_fender'))}|{'body '+os.path.basename(f)[:-4]:f for d in('body-update-2026-12-27',) for f in glob.glob('m-coupe-master/'+d+'/*.stl')}|{'glass '+os.path.basename(f)[:-4]:f for f in glob.glob('work/w/mb/*.stl') if 'left' in f or 'Windshield' in f}|{'dash '+os.path.basename(f)[:-4]:f for f in glob.glob('dashboard/stl/*.stl')}|{'trim '+os.path.basename(f)[:-4]:f for f in glob.glob('trim-parts/car/*.stl')}|{'under '+n:U+n+'.stl' for n in('floor_pan','fuel_tank','floor_rail','frame_rail_front','brake_fuel_lines','driveshaft_front','driveshaft_rear','driveshaft_bearing','exhaust_front_inner','exhaust_front_outer','gearbox','catalyst_left','catalyst_right','heat_shield_tunnel_left','tank_strap')}
for f in glob.glob('work/w/out/*.json'):
    for r in json.load(open(f)):
        if r['side']=='left': own['~'+r['name']]=own[r['name']]; opt['~'+r['name']]=r['option']
def ld(n):
    m=trimesh.load({**own,**oth}[n])
    if n[0]=='~': m.vertices=m.vertices*[-1,1,1]; m.invert()
    return m
B={}; 
for n,f in {**own,**oth}.items(): B[n]=ld(n).bounds
prs=[(a,b) for a,b in list(combinations(own,2))+[(a,b) for a in own for b in oth] if np.all(np.minimum(B[a][1],B[b][1])-np.maximum(B[a][0],B[b][0])>.5) and not(a[0]=='~' and b[0]=='~') and not(a[0]=='~' and b in own and '~'+b in own) and not(b[0]=='~' and '~'+a in own and b[1:]!=a) and not(b[0]=='~' and a not in('console_body','headliner')) and not(opt.get(a) and opt.get(b) and opt[a]!=opt[b])]
_c={}
def g(n):
    if n not in _c:
        try: m=M(ld(n)); _c[n]=m if m.status()==mf.Error.NoError else None
        except Exception: _c[n]=None
    return _c[n]
def f(p):
    a,b=g(p[0]),g(p[1])
    if a is None or b is None: return p,None,None
    i=a^b; v=i.volume()/1e3; return p,v,(np.array(i.bounding_box()).round() if v>0 else None)
if __name__=='__main__':
    print(len(prs)); bad=set()
    with P(4) as ex:
        R=list(ex.map(f,sorted(prs),chunksize=12))
    for p,v,b in sorted(R,key=lambda r:-(r[1] or 0)):
        if v is None: bad|={q for q in p if g(q) is None}
        elif v>.4: print(f'{v:8.1f} cc',p,b.tolist())
    print('open meshes',bad)
