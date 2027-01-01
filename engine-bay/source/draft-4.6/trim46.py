"""4.6: parts that touch after the move get a pocket, so that no two parts share space. Default: the larger part is cut by the smaller one.
trim46.py min_extra ; works on d3/stl and d3/light, reads ov46.json (all pairs now) and ov451.json (before)"""
import json,sys,os,trimesh,numpy as np,manifold3d as M,fnmatch
D='project/w/d3/';A={(x[0],x[1]):x[2] for x in json.load(open('work/ov451.json'))};B={(x[0],x[1]):x[2] for x in json.load(open('work/ov46.json'))}
SOFT='cowl-pads cowl-panel firewall-insulation insulation-* plug-holder-* control-loom-bellows-* duct-bellows duct-hose rear-plug-boot intake-boot front-wall-center-strut valve-cover control-box-seal front-cable-cover-* cruise-bracket jump-start-base airbox-dome* growl-leg stock-airbox-leg blower-housing ac-suction-pipe-bracket woven-hose-clamp cowl-grille* cowl-pattern-* ac-firewall-plate radiator-lower-outlet brake-pipe-* firewall fender-side-wall* front-apron* warning-label'.split()
HARD='cable-holder-* cowl-seal cowl-cover intake-manifold throttle-body washer-tank-cap washer-level-* oil-filler-cap engine-loom engine-cover-right-x'.split()
FIX={('right-headlight-plug','washer-tank'):'right-headlight-plug',('engine-cover-right','secondary-air-elbow'):'engine-cover-right',('engine-cover-left','intake-manifold'):'engine-cover-left',('cowl-panel','firewall'):'cowl-panel',('cowl-pads','firewall'):'cowl-pads'}
hit=lambda n,L:next((i for i,p in enumerate(L) if fnmatch.fnmatch(n,p)),None)
def load(p):
    m=trimesh.load(p);return M.Manifold(M.Mesh(np.asarray(m.vertices,'f4'),np.asarray(m.faces,'u4'))),m
def grow(k,e=.12):
    """thin clearance: union of six small shifts"""
    return M.Manifold.batch_boolean([k]+[k.translate(tuple(e*np.array(d))) for d in((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1))],M.OpType.Add)
vol={};J={}
for p,v in B.items():
    if v-A.get(p,0)<float(sys.argv[1]):continue
    a,b=p
    for n in p:
        if n not in vol:vol[n]=abs(trimesh.load(D+f'stl/{n}.stl').volume)
    if p in FIX:c=FIX[p]
    elif 'intake-manifold' in p:c='intake-manifold'
    else:
        ha,hb=hit(a,HARD),hit(b,HARD)
        if ha is not None and hb is not None:ha,hb=(None,hb) if ha<hb else (ha,None)
        sa,sb=hit(a,SOFT),hit(b,SOFT)
        if ha is not None and hb is None:c=b
        elif hb is not None and ha is None:c=a
        elif sa is not None and (sb is None or sa<sb):c=a
        elif sb is not None:c=b
        else:c=a if vol[a]>vol[b] else b
    J.setdefault(c,[]).append(b if c==a else a)
SKIP={('thermostat-housing','lower-radiator-hose')}
def work(it):
    c,L=it
    o=[]
    for f in('stl/','light/'):
        k,m=load(D+f+c+'.stl')
        if k.status()!=M.Error.NoError:o.append(f+'not closed');continue
        v0=k.volume();n0=len(k.decompose())
        for q in L:
            t,_=load(D+f+q+'.stl')
            if t.status()!=M.Error.NoError:t,_=load(D+'stl/'+q+'.stl')
            k=k-grow(t)
        ds=k.decompose()
        if len(ds)>n0:                                                       # drop crumbs
            ds=sorted(ds,key=lambda d:-d.volume());keep=ds[:n0] if n0<4 else [d for d in ds if d.volume()>max(20,.004*v0)];o.append(f'{len(ds)-len(keep)} crumbs, {len(keep)} left of {n0}');k=M.Manifold.batch_boolean(keep,M.OpType.Add)
        k=k.simplify(.004);g=k.to_mesh();r=trimesh.Trimesh(g.vert_properties[:,:3],g.tri_verts);cap=19000 if f=='stl/' else 10**7;e=.01
        while len(r.faces)>cap and e<.2:g=k.simplify(e).to_mesh();r=trimesh.Trimesh(g.vert_properties[:,:3],g.tri_verts);e*=1.6
        if not len(r.faces):o.append(f+'NOTHING LEFT, kept as it was');continue
        r.export(D+f+c+'.stl');w=trimesh.load(D+f+c+'.stl')
        for e in(.006,.009,.013,.02,.03,.045,.06,.09,.13):                                   # rounding on export can open a needle triangle
            if w.is_watertight:break
            g=k.simplify(e).to_mesh();r=trimesh.Trimesh(g.vert_properties[:,:3],g.tri_verts)
            if len(r.faces)>cap:continue
            r.export(D+f+c+'.stl');w=trimesh.load(D+f+c+'.stl')
        o.append(f'{(v0-k.volume())/1e3:.2f} cm3 {len(w.faces)} {"closed" if w.is_watertight else "OPEN"}')
    return f'{c} <- {L} {o}'
def glass():
    w=trimesh.load('work/body/windshield.stl');w.vertices=w.vertices+[0,0,10];g=grow(M.Manifold(M.Mesh(np.asarray(w.vertices,'f4'),np.asarray(w.faces,'u4'))),.3)
    for c in('cowl-glass-lip','cowl-flange','cowl-cover'):
        for f in('stl/','light/'):
            k,_=load(D+f+c+'.stl');v=k.volume();k=(k-g).decompose();k=max(k,key=lambda d:d.volume()).simplify(.004);q=k.to_mesh();trimesh.Trimesh(q.vert_properties[:,:3],q.tri_verts).export(D+f+c+'.stl');print(c,f,round(v-k.volume()),k.num_tri())
def hood():
    w=trimesh.load('work/body/hood.stl');w.vertices=w.vertices+[0,0,10];h=M.Manifold(M.Mesh(np.asarray(w.vertices,'f4'),np.asarray(w.faces,'u4')))
    h=h^M.Manifold.cube([1500,160,120],False).translate([-750,730,780]);g=M.Manifold.batch_boolean([h.translate(t) for t in((0,0,0),(0,0,-1.5),(0,0,-3),(0,3,-1.5),(0,3,0))],M.OpType.Add)
    c='cowl-cover'
    for f in('stl/','light/'):
        k,_=load(D+f+c+'.stl');v=k.volume();k=(k-g).decompose();k=max(k,key=lambda d:d.volume()).simplify(.004);q=k.to_mesh();r=trimesh.Trimesh(q.vert_properties[:,:3],q.tri_verts);r.export(D+f+c+'.stl');print(c,'hood',f,round(v-k.volume()),k.num_tri(),trimesh.load(D+f+c+'.stl').is_watertight)
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(3) as p:
        for r in p.imap_unordered(work,list(J.items())):print(r,flush=True)

    glass();hood()
