import sys; W=sys.argv[1:]
import cadquery as cq, numpy as np, trimesh, pickle
from mtest import M
V=cq.Vector; rd=lambda n:cq.Shape.importBrep(n+'.brep')
def write(name,s,tol=(.03,.12)):
    for side,q in(('left',s),('right',s.mirror('YZ'))):
        m=M(q,*tol); bad=not m.is_watertight
        if m.volume<0: m.invert()
        m.export(f'out/trim_{name}_{side}.stl'); cq.exporters.export(cq.Workplane(obj=q),f'out/trim_{name}_{side}.step')
        r=cq.importers.importStep(f'out/trim_{name}_{side}.step').val(); mr=M(r,*tol); print(name,side,'closed',not bad,'tris',len(m.faces),'vol',round(m.volume,1),'step valid',r.isValid(),'solids',len(r.Solids()),'step vol',round(mr.volume,1),'box',m.bounds.round(1).tolist(),flush=True)
if 'body' in W: write('side_gill_body',rd('body').Solids()[0])
if 'chrome' in W: write('side_gill_chrome',rd('insert').Solids()[0].moved(cq.Location(V(.12,0,0))),(.06,.3))
if 'small' in W:
    write('side_gill_black',cq.Compound.makeCompound(rd('black').Solids()),(.01,.1)); write('side_gill_clips',cq.Compound.makeCompound([rd(f'clip_{k}').Solids()[0] for k in('U1','U2','U3','L1','L2','L3')]))
if 'badge' in W:
    exec(open('build.py').read().split("# ---------- the chrome bar")[0]); PT=d['pt'][14:18]; bp=PT[[0,1,3,2]][:,1:] # TL BL BR TR
    c=bp.mean(0); e=[]; 
    w=cq.Workplane('YZ').polyline([tuple(p) for p in bp]).close().offset2D(-.3).extrude(200,both=True).val() if 0 else cq.Solid.extrudeLinear(cq.Wire.makePolygon([V(740,*(c+(p-c)*.985)) for p in bp],close=True),[],V(120,0,0))
    write('side_gill_badge_plate',w.intersect(slab(d['F']+.7,d['F']-1.05)[0]).Solids()[0])
