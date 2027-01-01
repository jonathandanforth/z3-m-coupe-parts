"""swap the taillights on the 3D page's project for draft 4"""
import os,re,csv,glob,json,shutil,sys
from lib import M,T; import trimesh
P='work/w/art2/project/'; L='work/p9live/'; I='work/w/imp4/'; shutil.rmtree(I,ignore_errors=True); os.makedirs(I)
for f in os.listdir(P): os.remove(P+f)
for f in os.listdir(L):
    if not f.startswith('taillight_'): shutil.copy(L+f,P+f)
a=[l for l in open(P+'main.asm.txt').read().split('\n') if 'taillight_' not in l]; end=max(i for i,l in enumerate(a) if l.strip()=='}'); fu=max(i for i,l in enumerate(a) if l.startswith('  use ')); U=[];J=[]
PR={'EPDM':'injection_mold','Steel':'form','Spring':'form','Glass':'form','Tungsten':'form'}; DEN={'EPDM':1150,'EPDM foam':300,'CuZn37 brass':8440,'Glass':2500,'Tungsten':19300,'PA66':1140,'PA66 GF30':1370}
for r in csv.DictReader(open('work/lights/taillight-draft-4/parts.csv')):
    n=r['name']; c='work/lights/taillight-draft-4/car/'+n+'_left'; st=c+'.step'; ok=os.path.exists(st) and os.path.getsize(st)<260000 and not n.startswith(('taillight_reflector','taillight_wire','taillight_gasket'))
    if ok: shutil.copy(st,I+n+'.step')
    else:
        m=trimesh.load(c+'.stl'); q=T(M(m).simplify(.005 if 'lens' in n else .012)); assert q.is_watertight and abs(q.volume/m.volume-1)<.01,(n,q.volume/m.volume); q.export(I+n+'.stl')
    mt=r['material']; d=DEN.get(mt); mk='form' if mt.split()[0] in('Steel','Spring','Glass','Tungsten','CuZn37') else 'extrude' if 'wire' in n else 'injection_mold'
    open(P+n+'.part.txt','w').write(f'''partdown 3
part "{r['title'].replace('"','')}" {{
  material "{mt}"{f" (density: {d} kg/m3)" if d else ""}
  color "{r['color']}"
  made by {mk}
  // {'rough: shape from photos, bent to the car body' if 'lens' in n or n.startswith('taillight_gasket') else 'rough: place and shape from photos of the lamp from inside the car, not measured on a loose lamp'}
  body = import("{n}.{'step' if ok else 'stl'}")
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}}
''')
    for s in ('left','right'):
        q=f'{n}_{s}'; U.append(f'  use {q} = part("{n}.part"{", mirror: yz" if s=="right" else ""})'); J+=[f'  frame {q}_place = place(origin: [0 mm, -2650 mm, -572 mm], z: [0, 0, 1], x: [1, 0, 0])',f'  joint {q}_rest = fixed({q}_place, {q}.seat, same_way: true)']
a=a[:fu+1]+U+a[fu+1:end]+J+a[end:]; open(P+'main.asm.txt','w').write('\n'.join(a))
t=json.load(open(P+'try_it.tab.txt')); s=t['scenes'][1]; o=s['electronics']['outputs']; N=[]
for x in o:
    m=re.match(r'taillight_(\w+?)_bulb_left',x['change'])
    if not m: N.append(x); continue
    k=m[1]
    if k=='tail_outer': continue
    k=k.replace('tail_inner','tail'); x['change']='taillight_turn_bulb_glass_left' if k=='turn' else f'taillight_bulb_{k}_glass_left'; N.append(x)
s['electronics']['outputs']=N; json.dump(t,open(P+'try_it.tab.txt','w'),indent=1)
json.dump({"title":"Redraw taillight back","reason":"Photos from inside the car show one tail bulb, a black cover, a six wire connector and two studs. The old back had holes and studs the steel does not have."},open(P+'change.json','w'))
json.dump({'files':sorted(glob.glob(I+'*'))},open('work/w/imp4.json','w')); print(len(U),sum(os.path.getsize(f) for f in glob.glob(I+'*'))/1e6)
