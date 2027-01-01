"""Footwell side trim, draft 13.4: its lower rear end runs 22 mm further back to the sill trim, whose place two photos through the open doors correct. The end section is carried on in one smooth bend."""
import sys; sys.path.insert(0,'work/w/build')
from build123d import *; from surfmesh import fmesh; import numpy as np
val=lambda s:s.is_valid if isinstance(s.is_valid,bool) else s.is_valid(); D='work/w/c13/new/'; A='work/w/c13/all/'; n,sg=(('kick_panel',1),('kick_panel_right',-1))[int(sys.argv[1])]
DX,DY,DZ=-3.,22.,3.; V=lambda s:fmesh(s,.06,.25).volume
k=import_step(A+n+'.step').solids()[0]; bb=k.bounding_box(); y1=bb.max.Y; y0=948.; k=k-Pos(sg*665,y0+50,330)*Box(200,100,420); k=max(k.solids(),key=V)
f=max([q for q in k.faces() if abs(q.center().Y-y0)<.01 and abs(q.normal_at().Y)>.99],key=lambda q:q.area); DY=y1+22-y0; w=f.outer_wire(); s5=lambda t:t*t*(3-2*t); print(n,'cut at',y0,'old end',round(y1,2),'section',round(f.area,1),len(w.edges()),'edges')
W=[Pos(sg*DX*s5(t),DY*t,DZ*s5(t))*w for t in np.linspace(0,1,7)]; e=Solid.loft(W,False); print('extension',val(e),round(V(e)),e.bounding_box())
r=k+e; S=r.solids(); print('joined',len(S),val(r),[round(V(s)) for s in S]); s=max(S,key=V)
try:
    q=s.clean(); s=q if val(q) and abs(V(q)-V(s))<30 else s
except Exception as x: print(x)
export_step(s,D+n+'.step'); x=import_step(D+n+'.step'); print('file',val(x),len(x.faces()),x.bounding_box())
