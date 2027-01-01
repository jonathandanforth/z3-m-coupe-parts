"""draft 3.1: clearance cuts in parts kept from draft 2.1, made on the untouched copies in d3keep.  cut31.py"""
import sys,os,shutil;sys.path.insert(0,'/home/user/w/cad3');sys.path.insert(0,'/home/user/w/s2');os.chdir('/home/user/w/cad3')
import cadquery as cq,trimesh,light,numpy as np,manifold3d as M
D='/home/user/w/d3/';K='/home/user/w/d3keep/'
JOB={'intake-boot':('air-meter air-meter-plate air-meter-lid','keep'),'stock-airbox-sensor-socket':('air-meter','moved'),'stock-airbox-filter-cover':('stock-airbox-back-half stock-airbox-front-half','new'),
'engine-cover-right':('valve-cover engine-loom-right-bellows secondary-air-elbow timing-cover','new'),'engine-cover-left':('valve-cover oil-filler-cap timing-cover fuel-rail-bracket fuel-damper','new'),
'valve-cover':('oil-filler-cap','new'),'coil-loom-channel':('valve-cover','new'),'injector-loom-channel':('valve-cover','new'),'exhaust-manifold':('valve-cover','new'),'secondary-air-elbow':('valve-cover','new'),'timing-cover':('expansion-tank','new')}
S=lambda f:cq.Workplane(obj=cq.importers.importStep(f).val())
def go(n):
    t,how=JOB[n]
    for o in('stl','light','step') if how=='keep' else ():
        f=f'{o}/{n}.'+('step' if o=='step' else 'stl')
        if not os.path.exists(K+f):os.makedirs(K+o,exist_ok=True);shutil.copy(D+f,K+f)
    w=S((K if how=='keep' else D)+f'step/{n}.step')
    for q in t.split():w=w.cut(S(D+f'step/{q}.step'))
    s=max(w.solids().vals(),key=lambda x:x.Volume());print(n,'solids',[round(x.Volume()/1e3,2) for x in w.solids().vals()],s.isValid())
    cq.exporters.export(cq.Workplane(obj=s),D+f'step/{n}.step',opt={'write_pcurves':False})
    def mf(f):
        m=trimesh.load(f);q=M.Mesh(np.asarray(m.vertices,'f4'),np.asarray(m.faces,'u4'));q.merge();return M.Manifold(q)
    k=mf((K if how=='keep' else D)+f'stl/{n}.stl')
    for q in t.split():k-=mf(D+f'stl/{q}.stl')
    k=max(k.decompose(),key=lambda x:x.volume())
    for e in(.004,.01,.02,.03,.05):
        g=k.simplify(e).to_mesh();m=trimesh.Trimesh(g.vert_properties[:,:3],g.tri_verts);m.export(f'out/{n}.stl');m=trimesh.load(f'out/{n}.stl')
        if m.is_watertight and len(m.faces)<19900:break
    print('  mesh/step',round(m.volume/s.Volume(),3),len(m.faces),m.is_watertight);assert m.is_watertight and abs(m.volume/s.Volume()-1)<.03
    shutil.copy(f'out/{n}.stl',D+f'stl/{n}.stl');print(light.one(n));shutil.copy(f'light/{n}.stl',D+f'light/{n}.stl')
for n in sys.argv[1:] or JOB:go(n)
