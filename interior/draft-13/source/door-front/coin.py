"""Coin holder rebuilt from its own drawing (coinbox13.py), 2 percent smaller and 9.6 mm further out, into the deeper pocket"""
import sys; sys.path[1:1]=['work/w/build']
import numpy as np, doorfield as F, coinbox13 as C; from build123d import *; from surfmesh import fmesh
v=(F.tocar([669,0,560])-F.tocar([668,0,560]))[0]*9.6; D='work/w/c13/new/'
L=C.lid_(); S=C.spring(); S=S if isinstance(S,list) else list(S.solids()); B=C.one(C.box_()-([L]+S))
o=import_step('work/w/c13/out136/door_coin_box.step').bounding_box(); w=(C.CAR*scale(B,C.K_)).bounding_box(); print('same place as filed',[round(a-b,2) for a,b in zip([*o.min,*o.max],[*w.min,*w.max])])
for n,P in(('door_coin_box',[B]),('door_coin_box_lid',[L]),('door_coin_box_spring',S)):
    for k in(.978,.9782,.9775,.979,.977):
        q=[t for p in P for t in(C.CAR*scale(p,C.K_*k)).moved(Location(tuple(map(float,v)))).solids()]; c=q[0] if len(q)==1 else Compound(children=q); c.label=n; export_step(c,D+n+'.step'); b=import_step(D+n+'.step'); ok=all(t.is_valid for t in b.solids())
        if ok: break
    f=fmesh(b,.04,.2); f.export(D+n+'.stl'); print(n,k,ok,len(b.solids()),f.is_watertight,round(b.volume,1),round(f.volume,1),f.bounds.round(1).tolist(),flush=True)
