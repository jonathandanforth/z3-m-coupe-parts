import json,csv,os,shutil,sys
import cadquery as cq, trimesh
import wheels,brakes,chassis,kw,susp,drive,drive2,body,lines,small,steel,trans,fuel2,hardw,line
from lib import PARTS,NSET
from concurrent.futures import ProcessPoolExecutor
D='underbody/'; R=json.load(open('out/r.json'))
json.dump({k:{a:b for a,b in v.items() if a!='fn'} for k,v in PARTS.items()},open('out/meta.json','w'),indent=0)
def one(n):
    s=cq.Shape.importBrep(f'out/{n}.brep'); S=s.Solids(); s=S[0] if len(S)==1 else cq.Compound.makeCompound(S); os.makedirs('ex/step',exist_ok=True)
    f=f'ex/step/{n}.step'
    if not os.path.exists(f) or os.path.getmtime(f)<os.path.getmtime(f'out/{n}.brep'): cq.exporters.export(cq.Workplane(obj=s),f)
    r=cq.importers.importStep(f'ex/step/{n}.step').val()
    r=r if NSET.get(n,1)==1 else cq.Compound.makeCompound(r.Solids()) if hasattr(r,'Solids') else r
    ok=len(r.Solids())==NSET.get(n,1) and r.isValid() and abs(r.Volume()-s.Volume())<.001*s.Volume(); m=trimesh.load(f'out/{n}.stl')
    return n,ok,os.path.getsize(f'ex/step/{n}.step'),m.is_watertight,len(m.faces),abs(m.volume-s.Volume())/s.Volume()
if __name__=='__main__':
    with ProcessPoolExecutor(4) as ex: Q=list(ex.map(one,PARTS))
    print('parts',len(Q),'step ok',sum(q[1] for q in Q),'watertight',sum(q[3] for q in Q),'max tri',max(q[4] for q in Q),'MB',sum(q[2] for q in Q)/1e6,'worst mesh volume error',max((q[5],q[0]) for q in Q)); print([q for q in Q if not(q[1] and q[3])])
    for d in('stl','step','source','pictures'): os.makedirs(D+d,exist_ok=True)
    for n in PARTS:
        shutil.copyfile(f'out/{n}.stl',D+f'stl/{n}.stl'); shutil.copyfile(f'ex/step/{n}.step',D+f'step/{n}.step')
    with open(D+'parts.csv','w',newline='') as f:
        w=csv.writer(f); w.writerow('name title area side color material detail source replaces'.split())
        for n,p in PARTS.items(): w.writerow([n,p['title'],p['area'],p['side'],p['color'],p['material'],p['level'],p['source'],p['replaces']])
    for f in('lib','wheels','wheels2','wheel3','brakes','chassis','kw','susp','drive','drive2','body','lines','small','steel','trans','fuel2','hardw','line','tunnel','tunnel3d13','cabin_height','nk','quilt','build','export'): shutil.copyfile(f+'.py',D+f'source/{f}.py')
    shutil.copyfile('spoke_relief.npz',D+'source/spoke_relief.npz'); shutil.copyfile('arch_edge_rear.csv',D+'arch_edge_rear.csv')
    shutil.copyfile('bumper_underside_rear.csv',D+'bumper_underside_rear.csv')
