"""draft 4.1: cut the seat of one part into the part that carries it, STL and STEP alike.  Starts from the draft 4 files in d3keep41."""
import sys,os,shutil,numpy as np,trimesh,manifold3d as M,cadquery as cq
D='/home/user/w/d3/';K='/home/user/w/d3keep41/'
# host : parts cut out of it
CUT={'air-meter-elbow':['air-meter-plug'],'rear-plug-boot':['engine-loom'],'front-round-plug':['fuse-box'],'brake-master-cylinder':['brake-reservoir'],
# plain bores and steps where the other part's own outline would leave slivers: ('cyl',x,z,r,y0,y1) along the car, ('box',x0,x1,y0,y1,z0,z1)
'engine-fan':[('cyl',-10.45,518.5,16.45,-281.3,-255.)],'engine-block':[('cyl',-10.5,513.6,42.,-160.,-143.7)],
'steering-pump-bracket':[('box',90,132.5,-215,-197.6,320,361.)],
'ac-compressor-bracket':[('box',-222,-189.5,-227.3,-201.1,388,424),('box',-198.5,-167,-235.8,-209.5,269,303),('box',-121.8,-80,-216,-200.8,300,440)]}   # name@x,y,z: moved a little, for clearance
def man(f):
    m=trimesh.load(f);q=M.Mesh(np.asarray(m.vertices,'f4'),np.asarray(m.faces,'u4'));q.merge();return M.Manifold(q)
def one(h):
    for a,e in(('stl','stl'),('step','step'),('light','stl')):
        if not os.path.exists(f'{K}{a}/{h}.{e}'):shutil.copy(f'{D}{a}/{h}.{e}',f'{K}{a}/{h}.{e}')
    def tool(n,a,e):return f'{K if os.path.exists(f"{K}{a}/{n}.{e}") and n not in CUT else D}{a}/{n}.{e}'
    A=man(f'{K}stl/{h}.stl');v0=A.volume();S=cq.importers.importStep(f'{K}step/{h}.step').val()
    for t in CUT[h]:
        if isinstance(t,tuple):
            if t[0]=='cyl':_,x,z,r,y0,y1=t;w=cq.Solid.makeCylinder(r,y1-y0,cq.Vector(x,y0,z),cq.Vector(0,1,0));c=M.Manifold.cylinder(y1-y0,r,r,96).rotate((-90,0,0)).translate((x,y0,z))
            else:_,x0,x1,y0,y1,z0,z1=t;w=cq.Solid.makeBox(x1-x0,y1-y0,z1-z0,cq.Vector(x0,y0,z0));c=M.Manifold.cube((x1-x0,y1-y0,z1-z0)).translate((x0,y0,z0))
            A=A-c;S=S.cut(w);continue
        A=A-man(tool(t,'stl','stl'));S=S.cut(cq.importers.importStep(tool(t,'step','step')).val())
    ps=A.decompose();big=max(p.volume() for p in ps);ps=[p for p in ps if p.volume()>.1*big];A=M.Manifold.batch_boolean(ps,M.OpType.Add) if len(ps)>1 else ps[0];A=A.simplify(.01)
    so=S.Solids();big=max(s.Volume() for s in so);so=[s for s in so if s.Volume()>.1*big];S=so[0] if len(so)==1 else cq.Compound.makeCompound(so)
    g=A.to_mesh();m=trimesh.Trimesh(g.vert_properties[:,:3],g.tri_verts);os.makedirs('out41',exist_ok=True)
    m.export(f'out41/{h}.stl');cq.exporters.export(cq.Workplane(obj=S),f'out41/{h}.step',opt={'write_pcurves':False})
    print(h,'tight',m.is_watertight,'tri',len(m.faces),'pieces',len(ps),len(so),'valid',S.isValid(),'removed %.2f cm3'%((v0-A.volume())/1e3),'mesh/step %.3f'%(A.volume()/S.Volume()),flush=True)
if __name__=='__main__':
    for h in sys.argv[1:]:
        try:one(h)
        except Exception as e:print(h,'FAILED',e,flush=True)
