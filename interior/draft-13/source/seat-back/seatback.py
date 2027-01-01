"""Draft 13.8: the backrest's lower end. It had been cut off for an older place of the slanted wall behind the seat, before the seats moved 38 mm forward. Now it runs down behind the cushion and closes with a rounded edge, higher at the back than in front, clear of the wall's carpet.
Backrest, its seams and the rear panel come from seats.py; only the lower end below 90 mm is new. python seatback.py"""
import sys; sys.path.insert(0,'work/w/build')
import numpy as np
V0,RR,SL,LF,WM,GA=-76.,20.,.72,150.,.95,26.            # lower end in front, edge radius, rise toward the back, length over which the rise fades
def lower(G,vs,nrm):
    G=G.copy(); vs=np.asarray(vs,float); q=np.clip((V0+RR-vs)/RR,0,1); d=RR*(1-np.sqrt(1-q**2))
    w=np.clip((22-vs)/52,0,1); w=(WM*w*w*(3-2*w))[:,None]; e=G[...,2]-(8.7+.427*G[...,1]); g=np.clip((e+GA+10)/GA,0,1)
    G[...,2]-=e*w*g                                                                      # below the cushion's top the front face stands upright against the cushion's end, bolsters and insert alike
    G[...,0]*=(1-d/205)[:,None]; m=-52.; G[...,2]=m+(G[...,2]-m)*(1-d/46)[:,None]         # rounded edge: every ring drawn in by the same amount all round
    f=np.clip(1-(vs-V0)/LF,0,1); f=f*f*(3-2*f); e=(-(96+.2056*vs)/(1.1754-.2056*SL*f))[:,None]-G[...,2]; G[...,2]+=np.where(e>-6,np.where(e>6,e,(e+6)**2/24),0)          # 6 mm of air to the carpet on the slanted wall
    G[...,1]+=SL*np.clip(-G[...,2],0,None)*f[:,None]
    return G
VC=lambda v:np.where(np.asarray(v)<-36,-36+(np.asarray(v)+36)*27.9/(-36-V0),v)            # the measured sections end at -64; the last ones are drawn out a little
def rows(fine): return np.unique(np.round(np.r_[V0+RR*(1-np.cos(np.linspace(0,np.pi/2,9 if fine else 7))),np.arange(V0+RR,-16,4. if fine else 8.)],2))
t=open('work/w/build/seats.py').read(); t=t[:t.index("add('seat_cushion_stitching'")].replace("cv=S.cush_vs(); ","cv=S.cush_vs(); ")+t[t.index("# ---- rear panel"):t.index("# ---- outer side cover")]
a="bv=S.back_vs(); G,h=grid(S.back_grid,bv,S.car); g2,h2=grid(S.back_grid,S.back_vs(False),S.car,46);"; assert a in t
t=t.replace(a,"""bv=np.r_[rows(True),S.back_vs()[1:]]; b2=np.r_[rows(False),S.back_vs(False)[1:]]; G,h=S.back_grid(VC(bv),60); G[...,1]+=(bv-VC(bv))[:,None]; G=S.car(lower(G,bv,S.normals)); g2,h2=S.back_grid(VC(b2),46); g2[...,1]+=(b2-VC(b2))[:,None]; g2=S.car(lower(g2,b2,S.normals));""")
t=t.replace("the owner's two cargo photos","two photos of the cargo area").replace("two photos of the cargo area","two photos of the cargo area")
import seatshape as _S; _tg=_S.tgrid
def tgrid(n):                            # finer mesh on the plain back of the backrest
    t,h=_tg(n)
    if n!=60: return t,h
    a=t[:h+1]; a=np.r_[np.linspace(0,4,34)[:-1],a[a>=3.999]]; return np.r_[a,22-a[-2:0:-1]],len(a)-1
_S.tgrid=tgrid
exec(compile(t,'seats138','exec'))
from surfmesh import fmesh; D='work/w/c13/new/'
for r in REG:
    if r['name'] not in('seat_backrest','seat_backrest_stitching'): continue
    s=Pos(0,-38,0)*r['sol']; s.label=r['name']; export_step(s,D+r['name']+'.step'); b=import_step(D+r['name']+'.step'); m=r['mesh'].copy(); m.merge_vertices(); m.apply_translation((0,-38,0)); m.export(D+r['name']+'.stl')
    print(r['name'],all(q.is_valid for q in b.solids()),len(b.solids()),m.is_watertight,len(m.faces),round(b.volume/1e3,1),round(m.volume/1e3,1),m.bounds.round(1).tolist(),flush=True)
