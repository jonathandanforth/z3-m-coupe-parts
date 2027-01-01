import csv,os,shutil,trimesh,sys
sys.path.insert(0,'work/w')
from parts import *
from concurrent.futures import ProcessPoolExecutor
O='work/w/hand'; shutil.rmtree(O,ignore_errors=True); os.makedirs(O+'/car')
def right(n):
    src=f'work/w/out/{n}_right' if os.path.exists(f'work/w/out/{n}_right.stl') else f'work/w/out/{n}'
    m=trimesh.load(src+'.stl'); m.apply_transform([[-1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1]]); 
    if m.volume<0: m.invert()
    m.export(f'{O}/car/{n}_right.stl'); ok=trimesh.load(f'{O}/car/{n}_right.stl').is_watertight
    if not ok:
        from lib import M,T; T(M(m).simplify(.002)).export(f'{O}/car/{n}_right.stl'); ok=trimesh.load(f'{O}/car/{n}_right.stl').is_watertight
    if os.path.getsize(src+'.step')<5e6:
        import cadquery as cq; s=cq.importers.importStep(src+'.step').val().mirror('YZ'); cq.exporters.export(cq.Workplane(obj=s),f'{O}/car/{n}_right.step')
    return n,ok
R=[('headlight_lens','headlamp'),('headlight_housing','lamp_housing, bay headlight-housing'),('headlight_bezel','lamp_bezel'),('taillight_housing','tail_housing'),('taillight_lens_red','tail_lamp and its colored insides'),]
if __name__=='__main__':
    names=[a for a,_,_ in {'head':HEAD,'tail':TAIL}[sys.argv[1]]]  # head or tail
    for n in names:
        for e in ('stl','step'): shutil.copy(f'work/w/out/{n}.{e}',f'{O}/car/{n}_left.{e}')
    with ProcessPoolExecutor(4) as p: bad=[n for n,ok in p.map(right,names) if not ok]
    print('open right meshes',bad)
    w=csv.writer(open(O+'/parts.csv','w')); w.writerow('name,title,lamp,side,color,material,detail,version,source,note'.split(','))
    for L,l in ((HEAD,'headlight'),(TAIL,'taillight')):
        for n,t,c in L:
            own=n in OWN; rough=(any(k in n for k in('contact','stud','spacer','gasket','housing')) if l=='taillight' else not any(k in n for k in('cover','beam_lens','beam_ring','turn_lens','housing','clip','level','adjusting_wheel','adjusting_drive')))
            w.writerow([n,t,l,'left and its own right' if own else 'left with a mirrored right',B[c],MAT[c][0],'approximate' if rough else 'detailed','draft 2.1' if l=='headlight' else 'draft 2','photos of real lamps, BMW parts drawings, body opening in the master'+(', measured panel behind the lamp' if l=='taillight' else ''),"low beam faces the same way on both sides" if own else ''])
