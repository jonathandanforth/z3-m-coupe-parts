"""a flat-faced STEP for every lamp part whose own STEP is missing or older than its mesh, thinned to a sensible face count, every separate body kept"""
from lib import *
import glob,sys,time
from concurrent.futures import ProcessPoolExecutor
def one(n):
    m=trimesh.load(f'{OUTDIR}/{n}.stl'); B=[b for b in m.split(only_watertight=False) if abs(b.volume)>.3]; lim=max(400,(3000 if n.startswith(('side','plate','high')) else 9000)//len(B)); tmp=[]
    for i,b in enumerate(B):
        k=M(b)
        for e in (0,.003,.006,.01,.015,.025,.04,.06,.09,.13):
            q=T(k.simplify(e)) if e else b
            if len(q.faces)<=lim: break
        q=max(q.split(only_watertight=False),key=lambda p:abs(p.volume)); t=f'_tmp_{n}_{i}'; facet_step(q,t); tmp.append(t)
    if len(tmp)==1: os.replace(f'{OUTDIR}/{tmp[0]}.step',f'{OUTDIR}/{n}.step')
    else:
        S=[s for t in tmp for s in cq.importers.importStep(f'{OUTDIR}/{t}.step').vals()]; cq.exporters.export(cq.Workplane(obj=cq.Compound.makeCompound(S)),f'{OUTDIR}/{n}.step'); [os.remove(f'{OUTDIR}/{t}.step') for t in tmp]
    s=cq.importers.importStep(f'{OUTDIR}/{n}.step').val(); return n,len(B),e,round(s.Volume()/abs(m.volume),3),s.isValid()
if __name__=='__main__':
    L=[]
    for f in glob.glob(OUTDIR+'/*.stl'):
        s=f[:-4]+'.step'
        if not os.path.exists(s) or os.path.getmtime(f)-os.path.getmtime(s)>4: L.append((os.path.getsize(f),os.path.basename(f)[:-4]))
    SK='headlight_housing headlight_housing_rear headlight_cover headlight_cover_roof headlight_cover_floor headlight_cover_seal headlight_reflector headlight_beam_lens_low headlight_beam_lens_low_right headlight_beam_lens_high headlight_turn_lens taillight_lens_red taillight_lens_clear_turn taillight_lens_clear_reverse high_brake_lens_red'.split(); L=[n for _,n in sorted(L,reverse=True) if n not in SK]; print(len(L),flush=True)
    with ProcessPoolExecutor(4) as p:
        for r in p.map(one,L): print(*r,flush=True) if not r[4] or abs(r[3]-1)>.01 or r[2]>.03 else None
