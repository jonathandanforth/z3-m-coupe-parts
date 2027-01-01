"small lamps: where two parts share space, the first one gives way"
from lib import *
import glob
R={'high_brake':'board>bulb_contacts bulb_glass>bulb_filament cable>cable_plug cable>cable_seal cap>cable_seal cap>clip lens_red>clip seal>clip lens_red>screw',
'plate_light':'bulb_glass>bulb_contacts cable>cable_plug lens>clip lamp_housing>socket socket>socket_pins','side_repeater':'bulb_glass>bulb_contacts cable>cable_plug housing>clip gasket>housing gasket>lens housing>reflector housing>socket socket>socket_pins','side_marker':'bulb_glass>bulb_contacts cable>cable_plug housing>clip reflector>clip housing>reflector housing>socket socket>socket_pins'}
for p,s in R.items():
    K={}
    g=lambda n:K.setdefault(n,M(trimesh.load(f'{OUTDIR}/{p}_{n}.stl'))); ch=set()
    for q in s.split():
        a,b=q.split('>'); 
        if a==b or not os.path.exists(f'{OUTDIR}/{p}_{b}.stl'): print('?',p,q); continue
        K[a]=g(a)-g(b); ch.add(a)
    for a in ch:
        for e in (.004,.01,.02,.0005):
            ps=sorted(T(K[a].simplify(e)).split(only_watertight=False),key=lambda q:-abs(q.volume)); f=f'{OUTDIR}/{p}_{a}.stl'; k=trimesh.util.concatenate([x for x in ps if abs(x.volume)>.8]) ; k.export(f); r=trimesh.load(f)
            if r.is_watertight: break
        print(p,a,'pieces',[round(x.volume,1) for x in ps][:5],'tight',r.is_watertight)
