"plain taillight lenses, without the fine pattern, as flat-faced STEP files (the curved-surface version of tail_step.py fails on draft 3's fuller outer third)"
import re; src=open('work/w/tail_step.py').read(); exec(src[:src.index("if want('taillight_lens_red')")])
Z=lambda g:g.simplify(.05)
A={'taillight_lens_red':[slab(TL,Z(red),0.,3.,5.,5.),ywall(Z(ringp),RIM,5.,5.)],
'taillight_lens_clear_turn':[slab(TL,Z(TW),0.,3.1,5.,5.),slab(TL,Z(TW.buffer(1.6)),3.06,4.2,5.,5.)],
'taillight_lens_clear_reverse':[slab(TL,Z(SB),3.06,4.2,5.,5.)]+[slab(TL,Z(g),0.,3.3,5.,5.) for g in STR]}
for n,L in A.items():
    k=add(*L)
    for e in (.01,.02,.03,.05,.08):
        m=T(k.simplify(e))
        if len(m.faces)<6000: break
    m=max(m.split(only_watertight=False),key=lambda q:q.volume); r=trimesh.load(f'{OUTDIR}/{n}.stl'); facet_step(m,n); print(n,e,len(m.faces),m.volume/r.volume,abs(m.bounds-r.bounds).max().round(2),flush=True)
