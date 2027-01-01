"""draft 4.2: cut the seat of a new part into an older part whose own script is in another folder, STL and STEP alike.
Hosts come from d3 (their first copy is kept in d3keep42), tools from out/. Result goes to out/."""
import sys,os,shutil,numpy as np,trimesh,manifold3d as M,cadquery as cq
D='/home/user/w/d3/';K='/home/user/w/d3keep42/';O='/home/user/w/cad3/out/'
CUT={'oil-filter-housing':['oil-pressure-switch','oil-temperature-sensor'],'cylinder-head':['_thbore'],'thermostat-housing':['_threc']}
def man(f):
    m=trimesh.load(f);q=M.Mesh(np.asarray(m.vertices,'f4'),np.asarray(m.faces,'u4'));q.merge();return M.Manifold(q)
def one(h):
    for a,e in(('stl','stl'),('step','step'),('light','stl')):
        if not os.path.exists(f'{K}{a}/{h}.{e}'):shutil.copy(f'{D}{a}/{h}.{e}',f'{K}{a}/{h}.{e}')
    A=man(f'{K}stl/{h}.stl');v0=A.volume();S=cq.importers.importStep(f'{K}step/{h}.step').val()
    for t in CUT[h]:A=A-man(f'{O}{t}.stl');S=S.cut(cq.importers.importStep(f'{O}{t}.step').val())
    ps=A.decompose();b=max(p.volume() for p in ps);ps=[p for p in ps if p.volume()>.1*b];A=(M.Manifold.batch_boolean(ps,M.OpType.Add) if len(ps)>1 else ps[0]).simplify(.01)
    so=S.Solids();b=max(s.Volume() for s in so);so=[s for s in so if s.Volume()>.1*b];S=so[0] if len(so)==1 else cq.Compound.makeCompound(so)
    g=A.to_mesh();m=trimesh.Trimesh(g.vert_properties[:,:3],g.tri_verts);m.export(f'{O}{h}.stl');cq.exporters.export(cq.Workplane(obj=S),f'{O}{h}.step',opt={'write_pcurves':False})
    print(h,'tight',m.is_watertight,'tri',len(m.faces),'pieces',len(ps),len(so),'valid',S.isValid(),'removed %.2f cm3'%((v0-A.volume())/1e3),'mesh/step %.3f'%(A.volume()/S.Volume()),flush=True)
if __name__=='__main__':
    for h in sys.argv[1:] or CUT:one(h)
