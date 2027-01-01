"every lamp part into place: left and right STL and STEP, plus the parts list"
import csv,os,shutil,trimesh,sys; sys.path.insert(0,'work/w')
from parts import *
from concurrent.futures import ProcessPoolExecutor
O='work/w/hand'; R=[[-1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1]]; MID={n for n,_,_ in HIGH}
BIG='headlight_housing headlight_housing_rear headlight_cover headlight_cover_roof headlight_cover_floor headlight_cover_seal headlight_reflector headlight_beam_lens_low headlight_beam_lens_low_right headlight_beam_lens_high headlight_turn_lens high_brake_lens_red'.split()
def one(n):
    s=f'work/w/out/{n}'; step=lambda q:os.path.exists(q+'.step') and os.path.basename(q) not in BIG and os.path.getmtime(q+'.step')>os.path.getmtime(q+'.stl')-5
    l=n if n in MID else n+'_left'; shutil.copy(s+'.stl',f'{O}/car/{l}.stl'); no=not step(s)
    if not no: shutil.copy(s+'.step',f'{O}/car/{l}.step')
    if n in MID: return n,trimesh.load(s+'.stl').is_watertight,no
    q=s+'_right' if n in OWN else s; m=trimesh.load(q+'.stl')
    m.apply_transform(R)
    if m.volume<0: m.invert()
    f=f'{O}/car/{n}_right.stl'; m.export(f); ok=trimesh.load(f).is_watertight
    if not ok:
        from lib import M,T; T(M(m).simplify(.002)).export(f); ok=trimesh.load(f).is_watertight
    if step(q):
        import cadquery as cq; v=cq.importers.importStep(q+'.step').val().mirror('YZ'); cq.exporters.export(cq.Workplane(obj=v),f'{O}/car/{n}_right.step')
    return n,ok and trimesh.load(s+'.stl').is_watertight,no
if __name__=='__main__':
    shutil.rmtree(O,ignore_errors=True); os.makedirs(O+'/car'); L=HEAD+TAIL+SMALL+HIGH
    with ProcessPoolExecutor(4) as p: r=list(p.map(one,[n for n,_,_ in L]))
    print('open',[n for n,ok,_ in r if not ok]); print('no STEP',[n for n,_,s in r if s]); print(len(os.listdir(O+'/car')))
    w=csv.writer(open(O+'/parts.csv','w')); w.writerow('name,title,lamp,side,color,material,detail,version,source,note'.split(','))
    seen='lens cover mount_screw beam_ring housing clip level adjusting_wheel adjusting_drive seal_ pivot turn_socket gasket'.split()
    for n,t,c in L:
        l=[v for k,v in (('headlight','headlight'),('taillight','taillight'),('side_marker','side marker'),('side_repeater','side turn signal'),('plate','plate light'),('high','high brake light')) if n.startswith(k)][0]
        small=l not in('headlight','taillight'); d='detailed, outline from photos' if (any(k in n for k in('lens','gasket')) if small or l=='taillight' else any(k in n for k in seen)) else 'approximate'
        w.writerow([n,t,l,'middle' if n in MID else 'left and its own right' if n in OWN else 'left with a mirrored right',B[c],MAT[c][0],d,'draft 1' if n in MID else 'draft 1.1' if small else 'draft 3.1' if l=='taillight' else 'draft 3.2','photos with matched cameras, BMW part drawings'+(', scan of the rear for the pattern' if l=='taillight' else ''),'low beam pattern faces the same way on both sides' if n in OWN else ''])
