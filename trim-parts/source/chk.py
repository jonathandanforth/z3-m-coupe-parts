import parts2 as q,parts as p,cadquery as cq
D={n:getattr(q,n)() for n in('tray_deck','tray_wing','tray_basin')}
for n,b in D.items():
    v=b.val(); print(n,v.isValid(),len(b.solids().vals()),'shells',len(v.Shells()),round(v.Volume()/1000,1)); cq.exporters.export(b,f'out/{n}.step'); cq.exporters.export(b,f'out/{n}.stl',tolerance=.12,angularTolerance=.35)
k=list(D)
for i in range(3):
    for j in range(i): print(k[i],k[j],'overlap mm3',round(D[k[i]].intersect(D[k[j]]).val().Volume() if D[k[i]].intersect(D[k[j]]).vals() else 0,3))
f=p.vent_flap(); v=p.vent()
for y in(58,9.5): x=v.intersect(f.translate((2.9*p.TILE,y*p.TILE,-25.1*p.TILE))); print('flap',sum(s.Volume() for s in x.solids().vals()))
